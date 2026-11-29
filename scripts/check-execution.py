#!/usr/bin/env python3
"""Validate editorial traces for changed rendered HTML pages.

The site config maps each section to active (boolean) and paths (repository-
relative glob patterns covering that section, including when inactive).
A page at section/slug/index.html or section/slug.html uses
.content/runs/slug.json. The trace records workflow, type, optional boolean
context flags from the workflow specification, and ordered steps. Each step
contains name, status, checked, corrected and evidence. PUBLISH_REVIEW also
records result, rendered_html and the SHA-256 of that HTML as rendered_sha256.
"""

import argparse
from fnmatch import fnmatchcase
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

CENTRAL = Path(__file__).resolve().parent.parent
PASS = "PASS — READY_FOR_HUMAN_VALIDATION"
SECTIONS = ("guide", "usage", "comparison", "brand", "deal", "trust")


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


def changed_pages(root, base, head):
    output = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-status", "-z",
         "--diff-filter=AMT", base, head, "--", "*.html"],
        cwd=root,
    ).decode().split("\0")
    return [(status, path) for status, path in zip(output[::2], output[1::2])]


def get_routes(config, section):
    value = config.get(section)
    if not isinstance(value, dict) or type(value.get("active")) is not bool:
        raise ValueError("Configuration manquante : active (true/false) et paths.")
    routes = value.get("paths")
    if not isinstance(routes, list) or any(
        not isinstance(route, str) or not route or route.startswith("/")
        or ".." in PurePosixPath(route).parts for route in routes
    ):
        raise ValueError("paths doit contenir des motifs de chemins relatifs au dépôt.")
    if not routes:
        raise ValueError("Rubrique sans chemins déclarés.")
    return value["active"], routes


def validate_trace(root, page, status, section):
    relative = PurePosixPath(page)
    slug = relative.parent.name if relative.name == "index.html" else relative.stem
    trace_file = root / ".content" / "runs" / f"{slug}.json"
    trace = read_json(trace_file)
    workflow = f"{section}-content-workflow"
    if trace.get("workflow") != workflow:
        raise ValueError(f"Workflow attendu : {workflow}")
    page_type = required_text(trace, "type")
    context = trace.get("context", {})
    if not isinstance(context, dict) or any(type(flag) is not bool for flag in context.values()):
        raise ValueError("context doit contenir des indicateurs booléens.")
    context = {**context, "existing": status != "A"}
    if page_type == "REVIEW" and section == "brand":
        context["experiential"] = True

    spec = read_json(CENTRAL / "required-steps" / f"{workflow}.yaml")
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

    if "PUBLISH_REVIEW" in entries:
        _, review = entries["PUBLISH_REVIEW"]
        if review.get("result") != PASS:
            raise ValueError(f"PUBLISH_REVIEW doit se terminer par {PASS}.")
        if review.get("rendered_html") != page:
            raise ValueError(f"PUBLISH_REVIEW doit porter sur le HTML rendu : {page}")
        html = (root / page).resolve()
        if not html.is_relative_to(root) or not html.is_file():
            raise ValueError(f"HTML rendu introuvable : {page}")
        digest = hashlib.sha256(html.read_bytes()).hexdigest()
        if review.get("rendered_sha256") != digest:
            raise ValueError(f"PUBLISH_REVIEW ne couvre pas la version actuelle de {page}.")


def validate(root, base, head, config_path):
    config = read_json(config_path)
    routes = {}
    errors = {section: [] for section in SECTIONS}
    for section in SECTIONS:
        try:
            routes[section] = get_routes(config, section)
        except ValueError as error:
            errors[section].append(str(error))

    for status, page in changed_pages(root, base, head):
        matching = [
            section for section, (_, patterns) in routes.items()
            if any(fnmatchcase(page, pattern) for pattern in patterns)
        ]
        for section in matching:
            try:
                if len(matching) != 1:
                    raise ValueError("Le chemin correspond à plusieurs rubriques.")
                if not routes[section][0]:
                    raise ValueError("Page modifiée dans une rubrique non activée.")
                validate_trace(root, page, status, section)
            except (OSError, ValueError) as error:
                errors[section].append(f"{page} : {error}")

    summary = ["| Rubrique | État |", "| --- | --- |"]
    success = True
    for section in SECTIONS:
        active = routes.get(section, (False, []))[0]
        state = "VALIDÉ" if active else "NON ACTIVÉ"
        if errors[section]:
            success = False
            if active or section not in routes:
                state = "EN ÉCHEC"
            for error in errors[section]:
                print(f"{section}: {error}", file=sys.stderr)
        summary.append(f"| {section} | {state} |")
    print("\n".join(summary))
    return success, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--config", type=Path, default=Path("editorial-execution.json"))
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--summary", type=Path)
    args = parser.parse_args()
    if any(not re.fullmatch(r"[a-f0-9]{40}|HEAD", rev) for rev in (args.base, args.head)):
        parser.error("--base et --head exigent un SHA Git complet ou HEAD.")
    root = args.root.resolve()
    try:
        success, summary = validate(root, args.base, args.head, root / args.config)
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
