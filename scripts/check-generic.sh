#!/usr/bin/env bash
set -eu

cd "$(dirname -- "$0")/.."
python3 - <<'PY'
import os
import re
import sys
from pathlib import Path

domain = re.compile(r"[a-z0-9-]+\.(?:fr|nl|be|com|eu|de)\b", re.IGNORECASE)
terms = re.compile(
    r"bloc-notes|e ink|remarkable|boox|supernote|liseuse|kindle|stylet|"
    r"rangement|atelier|percolat|mokapot|koffie|café|bialetti|italiaanse",
    re.IGNORECASE,
)
dutch = re.compile(r"\b(?:het|een|niet|wordt|zonder|pagina|voor)\b", re.IGNORECASE)
provenance = re.compile(r"^\s*(?:upstream|adapted_via):")
skill_root = Path(".agents/skills").resolve()
site_dependency = re.compile(
    r"(?<![\w./-])(?:\.content/(?!plan/arborescence\.md\b)[\w-]+/|(?:[\w.-]+/)*"
    r"(?:[\w.-]+\.py|[\w.-]+-workflow\.config\.yaml)\b)"
)


def bundled_reference(path, reference):
    resolved = path.resolve()
    if not resolved.is_relative_to(skill_root):
        return False
    skill = skill_root / resolved.relative_to(skill_root).parts[0]
    for parent in (skill, path.parent, Path.cwd()):
        candidate = (parent / reference).resolve()
        if candidate.is_relative_to(skill) and candidate.exists():
            return True
    return False


humanizer = Path(".agents/skills/humanizer")
failed = False

html_allowed = {".agents", "templates", "tests"}

for directory, subdirs, files in os.walk("."):
    subdirs[:] = sorted(name for name in subdirs if name != ".git")
    parent = Path(directory)
    if parent.name == ".content" and "runs" in subdirs:
        print(f"{parent / 'runs'}: dossier de traces éditoriales interdit")
        failed = True
    if parent.parts and parent.parts[0] in html_allowed:
        continue
    for name in sorted(files):
        if Path(name).suffix.lower() == ".html":
            print(f"{parent / name}: fichier HTML hors des dossiers autorisés")
            failed = True

for path in sorted(Path(".agents").rglob("*")):
    if not path.is_file() or path.name == "THIRD_PARTY_NOTICES.md":
        continue

    dutch_count = 0
    for number, line in enumerate(path.read_bytes().decode("utf-8", errors="replace").splitlines(), 1):
        if path.name in {"SKILL.md", "README.md"} or (
            path.suffix == ".md" and "references" in path.parts
        ):
            for match in site_dependency.finditer(line):
                reference = match.group()
                if not bundled_reference(path, reference):
                    print(f"{path}:{number}: dépendance au site : {reference}")
                    failed = True
        if provenance.match(line):
            continue
        if terms.search(line) or any(
            match.group().lower() != "github.com" for match in domain.finditer(line)
        ):
            print(f"{path}:{number}:{line}")
            failed = True
        dutch_count += len(dutch.findall(line))

    if path.suffix == ".md" and humanizer not in path.parents and dutch_count > 10:
        print(f"{path}: {dutch_count} occurrences de mots néerlandais")
        failed = True

sys.exit(int(failed))
PY
