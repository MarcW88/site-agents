"""Plan an editorial tree from URLs, site configuration and HTML."""
import argparse
from collections import defaultdict
from fnmatch import fnmatchcase
from html.parser import HTMLParser
from itertools import combinations
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import unicodedata
from urllib.parse import quote, unquote, urlsplit


def normalize(value):
    plain = unicodedata.normalize("NFKD", value.casefold())
    return " ".join(re.findall(r"[a-z0-9]+", "".join(
        char for char in plain if not unicodedata.combining(char)
    )))


def route_path(url):
    path = unquote(urlsplit(url).path)
    if not path.startswith("/") or ".." in PurePosixPath(path).parts or "\\" in path:
        raise ValueError(f"URL non normalisée : {url}")
    if path.lower().endswith(".html"):
        return path.lstrip("/")
    return str(PurePosixPath(path.lstrip("/")) / "index.html")


def route_url(path):
    if path.endswith("index.html") and (path == "index.html" or path.endswith("/index.html")):
        path = path[:-len("index.html")]
    return "/" + quote(path, safe="/")


class PageTitle(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tag = None
        self.labels = defaultdict(list)

    def handle_starttag(self, tag, attrs):
        if tag in {"title", "h1"}:
            self.tag = tag

    def handle_endtag(self, tag):
        if tag == self.tag:
            self.tag = None

    def handle_data(self, data):
        if self.tag:
            self.labels[self.tag].append(data)

    def title(self):
        for tag in ("h1", "title"):
            value = " ".join(self.labels[tag]).strip()
            if value:
                return re.split(r"\s+[|–—]\s+", value, maxsplit=1)[0]
        return ""


def get_title(path):
    if not Path(path).is_file():
        return ""
    parser = PageTitle()
    parser.feed(Path(path).read_text(encoding="utf-8", errors="replace"))
    return parser.title()


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def matches(path, patterns):
    return any(fnmatchcase(path, pattern) for pattern in patterns)


def profile_rules(profile, types):
    section = re.search(r"^## Typage[ \t]*$\n(.*?)(?=^#{1,2} |\Z)", profile, re.M | re.S)
    if not section:
        return []
    rules = []
    for line in section[1].splitlines():
        rule = re.fullmatch(r"\s*-\s+`?(\w+)`?\s*:\s*`?([^`]+?)`?\s*", line)
        if rule and rule[1] in types:
            rules.append((rule[1], normalize(rule[2])))
    return rules


def is_hub_title(title):
    label = normalize(title)
    return bool(re.match(
        r"^(?:catalogue|equipements|tous les|toutes les|ensemble des|"
        r"toutes nos|tous nos|toutes les categories|accueil)\b",
        label,
    ))


def default_type(title):
    label = normalize(title)
    if not label:
        return None
    if re.search(r"^(?:a propos|contact|mentions|politique|methode|methodologie|affiliation|qui sommes nous)\b", label):
        return "trust"
    if re.search(r"\b(?:promotions?|offres?|reductions?|remises?|soldes|bon plan|bons plans)\b", label):
        return "deal"
    if re.search(r"^(?:pour|en cas de|quand|dans quel cas|situation|usage|besoin)\b|\bpour\b", label):
        return "usage"
    if re.search(r"^(?:comment|guide|tutoriel|procedure|etapes|mode d emploi)\b", label):
        return "guide"
    if re.search(r"^(?:marque|gamme|modele|fiche|avis sur)\b", label) or re.search(
        r"\b(?=[A-Za-z0-9-]*[A-Za-z])(?=[A-Za-z0-9-]*\d)[A-Z][A-Za-z0-9-]+\b", title
    ):
        return "brand"
    first = label.split()[0]
    if re.search(r"(?:er|ir|re)$", first) and not re.search(r"\b(?:comparatif|comparaison|famille|categorie)\b", label):
        return "guide"
    if re.search(r"\b(?:comparatif|comparaison|categories?|familles?|types?|meilleurs?)\b", label):
        return "comparison"
    if first in {"les", "des"} or first.endswith(("s", "x")):
        return "comparison"
    return None


def duplicate_reasons(routes, hubs):
    reasons = defaultdict(list)
    by_parent = defaultdict(list)
    by_title = defaultdict(list)
    for path, entry in routes.items():
        if path in hubs:
            continue
        route = PurePosixPath(unquote(route_url(path)).rstrip("/"))
        slug = normalize(route.stem)
        by_parent[route.parent].append((path, slug))
        label = normalize(re.split(r"\s*[:|–—]\s*", entry["title"], maxsplit=1)[0])
        if label:
            by_title[label].append(path)

    def record(left, right, reason):
        reasons[left].append(f"{reason} avec {route_url(right)}")
        reasons[right].append(f"{reason} avec {route_url(left)}")

    for group in by_parent.values():
        for (left, first), (right, second) in combinations(group, 2):
            if first and second and (
                f" {first} " in f" {second} " or f" {second} " in f" {first} "
            ):
                record(left, right, "slug apparenté")
    for group in by_title.values():
        for left, right in combinations(group, 2):
            record(left, right, "même nom principal")
    return reasons


def published_html(config, types):
    sources = [
        *config.get("shared_source_paths", []),
        *(pattern for kind in types for pattern in config.get(kind, {}).get("source_paths", [])),
    ]
    files = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")
    return {
        path for path in files if Path(path).suffix.lower() == ".html"
        and Path(path).is_file() and not matches(path, sources)
        and not any(part.startswith(".") for part in PurePosixPath(path).parts)
    }


def hub_mode(config, types, descendants):
    sections = [config.get(kind, {}) for kind in types if any(
        matches(path, config.get(kind, {}).get("paths", [])) for path in descendants
    )] or [config.get(kind, {}) for kind in types if config.get(kind, {}).get("active")]
    truth = config.get("source_of_truth") or (
        "html" if sections and all(section.get("source_of_truth") == "html" for section in sections)
        else None
    )
    if truth == "html":
        return "édition HTML manuelle"
    return "render_command du site"


def plan(entries, config, types, inventory, profile):
    routes = {}
    for entry in entries:
        if isinstance(entry, str):
            entry = {"url": entry}
        path = route_path(entry["url"])
        if path in routes:
            raise ValueError(f"URL répétée : {entry['url']}")
        fallback = PurePosixPath(unquote(route_url(path)).rstrip("/")).stem.replace("-", " ")
        title = entry.get("title") or get_title(path) or fallback
        routes[path] = {**entry, "title": title}
    hub_children = defaultdict(list)
    route_paths = {unquote(route_url(path)).rstrip("/"): path for path in routes}
    for path in routes:
        route = unquote(route_url(path)).rstrip("/")
        for parent in PurePosixPath(route).parents:
            if str(parent).rstrip("/") in route_paths:
                hub_children[route_paths[str(parent).rstrip("/")]].append(path)
    if "index.html" in routes:
        hub_children.setdefault("index.html", [])
    for path, entry in routes.items():
        if is_hub_title(entry["title"]):
            hub_children.setdefault(path, [])
    duplicates = duplicate_reasons(routes, hub_children)
    overrides = profile_rules(profile, types)
    rows = []
    ignored = config.get("ignored_paths", [])
    for path, entry in routes.items():
        url = route_url(path)
        mode = "AUDIT puis contenu" if path in inventory else "création"
        kind = analysis = content = reason = "—"
        if path in hub_children:
            kind = status = "HUB"
            mode = hub_mode(config, types, hub_children[path])
            if path not in ignored:
                config.setdefault("ignored_paths", ignored).append(path)
        elif path in duplicates:
            status = "DOUBLON"
            reason = " ; ".join(duplicates[path])
        else:
            covered = [kind for kind in types if matches(path, config.get(kind, {}).get("paths", []))]
            label = normalize(entry["title"])
            custom = {kind for kind, token in overrides if token and f" {token} " in f" {label} "}
            default = default_type(entry["title"])
            candidates = set(covered) or custom or ({default} if default else set())
            if len(candidates) == 1:
                kind = candidates.pop()
                analysis = types[kind]["analysis"] or "—"
                content = types[kind]["content"]
                status = "FAIT" if entry.get("done") is True else "À FAIRE"
            else:
                status = "À TRANCHER"
                reason = "Plusieurs types possibles : " + ", ".join(sorted(candidates)) if candidates else (
                    "Aucun motif de rubrique ni indice de typage dans le titre"
                )
        rows.append((url, kind, analysis, content, mode, status, reason))
    rows.extend((route_url(path), "—", "—", "—", "—", "HORS LISTE", "—")
                for path in sorted(inventory - routes.keys()))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Affiche le plan sans écrire")
    args = parser.parse_args()
    args_git = ["git", "remote", "get-url", "origin"]
    remote = subprocess.run(args_git, capture_output=True, text=True, check=False)
    if remote.returncode == 0:
        print(remote.stdout.strip(), file=sys.stderr)
    config_path = Path("editorial-execution.json")
    if remote.returncode or not Path("agents.lock").is_file() or not config_path.is_file():
        sys.exit("BLOQUÉ — pas un dépôt de site")
    config = load(config_path)
    types = load("page-types.json")
    profile_path = Path("site-profile.md")
    profile = profile_path.read_text(encoding="utf-8") if profile_path.is_file() else ""
    before = json.dumps(config, ensure_ascii=False)
    rows = plan(json.load(sys.stdin), config, types, published_html(config, types), profile)
    lines = ["| URL | Type | Workflow d’analyse | Workflow de contenu | Mode | Statut | Raison |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for row in rows:
        lines.append("| " + " | ".join(value.replace("|", "&#124;") for value in row) + " |")
    table = "\n".join(lines) + "\n"
    if not args.preview:
        output = Path(".content/plan/arborescence.md")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(table, encoding="utf-8")
        if json.dumps(config, ensure_ascii=False) != before:
            config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(table, end="")


if __name__ == "__main__":
    main()
