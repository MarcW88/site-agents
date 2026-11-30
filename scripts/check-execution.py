#!/usr/bin/env python3
"""Render changed editorial sources and validate traces for affected HTML pages.

The site config maps each section to active (boolean), paths (rendered HTML
globs), source_paths (source globs) and render_command (a shell command).
Ignored HTML outside these sections can be listed under ignored_paths.
shared_source_paths triggers rendering of all active sections without
requiring output changes in each one. Identical commands run once.
HTML inputs declared in source paths are excluded from rendered pages.
Run --post-merge before committing or pushing regenerated output to verify
the worktree without rendering it a second time.
Run --all-validators to check committed HTML without rendering or checking traces.
A page at section/slug/index.html or section/slug.html uses
.content/runs/<section>/slug.json. The trace records workflow, type, optional boolean
context flags from the workflow specification, and ordered steps. Each step
contains name, status, checked, corrected and evidence. PUBLISH_REVIEW also
records result. The final gate also records rendered_html and the SHA-256
of that HTML as rendered_sha256.
"""

import argparse
from fnmatch import fnmatchcase
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

CENTRAL = Path(__file__).resolve().parent.parent
PASS = "PASS — READY_FOR_HUMAN_VALIDATION"
PAGE_TYPES = json.loads((CENTRAL / "page-types.json").read_text(encoding="utf-8"))
SECTIONS = tuple(PAGE_TYPES)


def read_json(path):
    with path.open(encoding="utf-8") as source:
        value = json.load(source)
    if not isinstance(value, dict):
        raise ValueError(f"{path} doit contenir un objet JSON.")
    return value


def required_text(mapping, field):
    value = mapping.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Champ absent ou vide : {field}")
    return value


def git_output(root, *args):
    return subprocess.check_output(["git", *args], cwd=root).decode().split("\0")[:-1]


def changed_html(root, base, source_paths):
    pairs = git_output(root, "diff", "--no-renames", "--name-status", "-z",
                       "--diff-filter=AMT", base, "--", "*.html")
    changes = dict(zip(pairs[1::2], pairs[::2]))
    for path in git_output(root, "ls-files", "--others", "-z", "--", "*.html"):
        changes[path] = "A"
    return {path: status for path, status in changes.items() if not matches(path, source_paths)}


def paths_for(value, key):
    paths = value.get(key)
    if not isinstance(paths, list) or any(
        not isinstance(path, str) or not path or path.startswith("/")
        or ".." in PurePosixPath(path).parts for path in paths
    ):
        raise ValueError(f"{key} doit contenir des motifs de chemins relatifs au dépôt.")
    return paths


def matches(path, patterns):
    return any(fnmatchcase(path, pattern) for pattern in patterns)


def get_routes(config, section):
    value = config.get(section)
    if not isinstance(value, dict) or type(value.get("active")) is not bool:
        raise ValueError("Configuration manquante : active (true/false) et paths.")
    routes = paths_for(value, "paths")
    if not routes:
        raise ValueError("Rubrique sans chemins déclarés.")
    sources = paths_for(value, "source_paths")
    command = required_text(value, "render_command")
    return value["active"], routes, sources, command


GENERATED_BLOCK = re.compile(
    r"<!--\s*(?P<marker>(?:PRODUCT_MODULE|INLINE_AFFILIATE):[^<>\n]+):START\s*-->"
    r".*?<!--\s*(?P=marker):END\s*-->",
    re.DOTALL,
)
HIDDEN_TEXT_TAGS = {"script", "style", "template", "noscript"}
TEXT_BOUNDARY_TAGS = {
    "article", "aside", "blockquote", "br", "dd", "div", "dl", "dt",
    "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5",
    "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre",
    "section", "table", "td", "th", "tr", "ul",
}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class EditorialHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_head = False
        self.in_body = False
        self.has_body = False
        self.in_title = False
        self.hidden = []
        self.title = []
        self.body = []
        self.implicit_body = []
        self.metadata = {"description": [], "robots": [], "canonical": []}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if self.hidden or tag in HIDDEN_TEXT_TAGS or "hidden" in attributes:
            if tag not in VOID_TAGS:
                self.hidden.append(tag)
            return
        if tag in TEXT_BOUNDARY_TAGS:
            self.handle_data(" ")
        if tag == "head":
            self.in_head = True
        elif tag == "body":
            self.in_body = self.has_body = True
        elif not self.in_body:
            if tag == "title":
                self.in_title = True
            elif tag == "meta":
                name = (attributes.get("name") or "").lower()
                if name in ("description", "robots"):
                    self.metadata[name].append((attributes.get("content") or "").strip())
            elif tag == "link" and "canonical" in (attributes.get("rel") or "").lower().split():
                self.metadata["canonical"].append((attributes.get("href") or "").strip())

    def handle_endtag(self, tag):
        if self.hidden:
            if tag in self.hidden:
                while self.hidden.pop() != tag:
                    pass
            return
        if tag in TEXT_BOUNDARY_TAGS:
            self.handle_data(" ")
        if tag == "head":
            self.in_head = False
        elif tag == "body":
            self.in_body = False
        elif tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.hidden:
            return
        if self.in_title:
            self.title.append(data)
        elif self.in_body:
            self.body.append(data)
        elif not self.in_head:
            self.implicit_body.append(data)

    def signature(self):
        body = self.body if self.has_body else self.implicit_body
        return (" ".join("".join(body).split()), " ".join("".join(self.title).split()),
                tuple(sorted(self.metadata["description"])),
                tuple(sorted(self.metadata["robots"])),
                tuple(sorted(self.metadata["canonical"])))


def editorial_signature(html):
    parser = EditorialHTML()
    parser.feed(GENERATED_BLOCK.sub("", html))
    parser.close()
    return parser.signature()


def is_editorial_change(root, base, page, status):
    rendered = (root / page).resolve()
    if not rendered.is_relative_to(root) or not rendered.is_file():
        raise ValueError(f"HTML rendu introuvable : {page}")
    if status == "A":
        return True
    before = subprocess.check_output(["git", "show", f"{base}:{page}"], cwd=root).decode("utf-8")
    return editorial_signature(before) != editorial_signature(rendered.read_text(encoding="utf-8"))


FINDING_SKILLS = ("humanizer", "anti-ai-slop", "general-writing", "natural-writing", "fact-check")


def validate_findings(name, entry, visible_text):
    checklist = read_json(CENTRAL / ".agents" / "skills" / name / "checklist.json")
    findings = entry.get("findings")
    if not isinstance(findings, dict):
        raise ValueError(f"{name} : objet findings absent.")
    for identifier in checklist:
        finding = findings.get(identifier)
        label = f"{name} / {identifier}"
        if not isinstance(finding, dict):
            raise ValueError(f"{label} : point de contrôle manquant.")
        status = finding.get("status")
        if status == "ABSENT":
            continue
        if status == "CONSERVÉ":
            if not isinstance(finding.get("raison"), str) or not finding["raison"].strip():
                raise ValueError(f"{label} : raison manquante pour CONSERVÉ.")
            continue
        if status != "CORRIGÉ":
            raise ValueError(f"{label} : statut de constat invalide.")
        avant = " ".join(required_text(finding, "avant").split())
        apres = " ".join(required_text(finding, "après").split())
        if apres not in visible_text:
            raise ValueError(f"{label} : extrait après absent du texte visible.")
        if avant in visible_text:
            raise ValueError(f"{label} : extrait avant encore présent dans le texte visible.")
    if extra := findings.keys() - checklist.keys():
        raise ValueError(f"{name} : points non déclarés : {', '.join(sorted(extra))}.")


def validate_trace(root, page, status, section):
    relative = PurePosixPath(page)
    slug = relative.parent.name if relative.name == "index.html" else relative.stem
    trace_file = root / ".content" / "runs" / section / f"{slug}.json"
    trace = read_json(trace_file)
    workflow = PAGE_TYPES[section]["content"]
    if trace.get("workflow") != workflow:
        raise ValueError(f"Workflow attendu : {workflow}")
    page_type = required_text(trace, "type")
    context = trace.get("context", {})
    if not isinstance(context, dict) or any(type(flag) is not bool for flag in context.values()):
        raise ValueError("context doit contenir des indicateurs booléens.")
    context = {**context, "existing": status != "A"}
    if page_type == "REVIEW" and section == "brand":
        context["experiential"] = True

    spec = read_json(CENTRAL / PAGE_TYPES[section]["required_steps"])
    steps = trace.get("steps")
    if not isinstance(steps, list):
        raise ValueError("Liste steps absente.")
    entries = {}
    for index, entry in enumerate(steps):
        if not isinstance(entry, dict):
            raise ValueError("Chaque étape doit être un objet.")
        name = required_text(entry, "name")
        if name in entries:
            raise ValueError(f"Étape dupliquée : {name}")
        if entry.get("status") != "OK":
            raise ValueError(f"Étape sans statut OK : {name}")
        for field in ("checked", "corrected", "evidence"):
            try:
                required_text(entry, field)
            except ValueError as error:
                raise ValueError(f"{name} : {error}") from error
        entries[name] = (index, entry)

    position = -1
    for rule in spec["steps"]:
        name = rule["name"]
        condition = rule.get("when")
        if condition and not context.get(condition) and name not in entries:
            continue
        if name not in entries:
            raise ValueError(f"Étape obligatoire absente : {name}")
        index, _ = entries[name]
        if index <= position:
            raise ValueError(f"Étape hors ordre : {name}")
        position = index

    gate = "machine-validation" if section == "trust" else "PUBLISH_REVIEW"
    _, review = entries[gate]
    if gate == "PUBLISH_REVIEW" and review.get("result") != PASS:
        raise ValueError(f"PUBLISH_REVIEW doit se terminer par {PASS}.")
    if review.get("rendered_html") != page:
        raise ValueError(f"{gate} doit porter sur le HTML rendu : {page}")
    html = (root / page).resolve()
    if not html.is_relative_to(root) or not html.is_file():
        raise ValueError(f"HTML rendu introuvable : {page}")
    rendered = html.read_bytes()
    digest = hashlib.sha256(rendered).hexdigest()
    if review.get("rendered_sha256") != digest:
        raise ValueError(f"{gate} ne couvre pas la version actuelle de {page}.")
    parser = EditorialHTML()
    parser.feed(rendered.decode("utf-8"))
    parser.close()
    visible_text = parser.signature()[0]
    for name in FINDING_SKILLS:
        if name in entries:
            validate_findings(name, entries[name][1], visible_text)



def validate(root, base, head, config_path, post_merge, all_validators):
    config = read_json(config_path)
    ignored = paths_for({"ignored_paths": config.get("ignored_paths", [])}, "ignored_paths")
    shared_paths = paths_for(
        {"shared_source_paths": config.get("shared_source_paths", [])}, "shared_source_paths"
    )
    routes = {}
    errors = {section: [] for section in SECTIONS}
    source_changes = () if all_validators else git_output(
        root, "diff", "--no-renames", "--name-only", "-z", base, head, "--"
    )
    shared_changed = any(matches(path, shared_paths) for path in source_changes)
    section_changes = [path for path in source_changes if not matches(path, shared_paths)]
    affected = set()
    touched = set()
    render_results = {}
    for section in SECTIONS:
        try:
            routes[section] = get_routes(config, section)
        except ValueError as error:
            errors[section].append(str(error))
    source_paths = [*shared_paths, *(path for _, _, sources, _ in routes.values() for path in sources)]
    before_render = () if all_validators else changed_html(root, base, source_paths)
    for section, (active, paths, sources, command) in routes.items():
        if any(matches(path, sources) for path in section_changes):
            touched.add(section)
            if not active:
                errors[section].append("Source modifiée dans une rubrique non activée.")
        if (active and shared_changed) or section in touched or any(
            matches(page, paths) and not matches(page, ignored) for page in before_render
        ):
            affected.add(section)
            if active and not post_merge:
                if command not in render_results:
                    print(f"{section}: rendu des sources modifiées.", flush=True)
                    result = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", command],
                                            cwd=root, check=False)
                    render_results[command] = result.returncode
                if render_results[command]:
                    errors[section].append(
                        f"render_command a échoué (code {render_results[command]})."
                    )
    if not all_validators and not post_merge:
        print(f"Commandes de rendu exécutées : {len(render_results)}")

    rendered = {section: [] for section in SECTIONS}
    outside = []
    technical = []
    html_changes = {} if all_validators else changed_html(root, base, source_paths)
    for page, status in html_changes.items():
        if matches(page, ignored):
            continue
        matching = [
            section for section, (_, patterns, _, _) in routes.items()
            if matches(page, patterns)
        ]
        if not matching:
            outside.append(page)
        for section in matching:
            rendered[section].append(page)
            try:
                if len(matching) != 1:
                    raise ValueError("Le chemin correspond à plusieurs rubriques.")
                if not routes[section][0]:
                    raise ValueError("Page modifiée dans une rubrique non activée.")
                if is_editorial_change(root, base, page, status):
                    validate_trace(root, page, status, section)
                else:
                    technical.append(page)
            except (OSError, ValueError, subprocess.CalledProcessError) as error:
                errors[section].append(f"{page} : {error}")

    validator_failures = {}
    if not post_merge:
        for section, (active, _, _, _) in routes.items():
            if not active or not (all_validators or section in affected or rendered[section]):
                continue
            command = config[section].get("validate_command")
            if command is None:
                continue
            if not isinstance(command, str) or not command.strip():
                errors[section].append("validate_command doit contenir une commande ou null.")
                continue
            print(f"{section}: validate_command", flush=True)
            result = subprocess.run(
                ["bash", "-e", "-o", "pipefail", "-c", command],
                cwd=root, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                encoding="utf-8", errors="replace",
            )
            if result.returncode:
                errors[section].append(f"validate_command a échoué (code {result.returncode}).")
                validator_failures[section] = "\n".join(result.stdout.splitlines()[-20:])

    summary = ["| Rubrique ou page | État |", "| --- | --- |"]
    success = not outside
    for section in SECTIONS:
        active = section in routes and routes[section][0]
        missing_render = section in touched and not rendered[section]
        if missing_render:
            errors[section].append("source modifiée, aucune page rendue")
        state = "VALIDÉ" if active else "NON ACTIVÉ"
        if errors[section]:
            success = False
            if active or section not in routes or missing_render:
                state = "EN ÉCHEC"
            for error in errors[section]:
                print(f"{section}: {error}", file=sys.stderr)
        summary.append(f"| {section} | {state} |")
    for pages, state in ((technical, "TECHNIQUE"), (outside, "HORS RUBRIQUE")):
        for page in sorted(pages):
            summary.append(f"| `{page.replace('|', '&#124;')}` | {state} |")
    print("\n".join(summary))
    for section, tail in validator_failures.items():
        print(f"{section}: dernières lignes du validateur\n{tail}", file=sys.stderr)
        summary.extend(["", f"### {section} — sortie du validateur", "", f"<pre>{escape(tail)}</pre>"])
    return success, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--config", type=Path, default=Path("editorial-execution.json"))
    parser.add_argument("--base")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--summary", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--post-merge", action="store_true")
    mode.add_argument("--all-validators", action="store_true")
    args = parser.parse_args()
    if not args.all_validators and not args.base:
        parser.error("--base est requis hors du mode --all-validators.")
    if any(rev and not re.fullmatch(r"[a-f0-9]{40}|HEAD", rev) for rev in (args.base, args.head)):
        parser.error("--base et --head exigent un SHA Git complet ou HEAD.")
    root = args.root.resolve()
    try:
        success, summary = validate(root, args.base, args.head, root / args.config, args.post_merge, args.all_validators)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        summary = ["| Rubrique | État |", "| --- | --- |"] + [
            f"| {section} | EN ÉCHEC |" for section in SECTIONS
        ]
        print("\n".join(summary))
        success = False
    if args.summary:
        with args.summary.open("a", encoding="utf-8") as output:
            output.write("\n".join(summary) + "\n")
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
