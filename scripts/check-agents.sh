#!/usr/bin/env bash
set -euo pipefail

scripts=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$(git rev-parse --show-toplevel)"
if [[ ! -f agents.lock ]]; then
    printf 'agents.lock est absent.\n' >&2
    exit 1
fi

version=$(cat agents.lock)
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
git init -q "$scratch"
(cd "$scratch" && bash "$scripts/sync-agents.sh" "$version")

python3 - "$scratch" <<'PY'
import re
import sys
from pathlib import Path

expected_root = Path(sys.argv[1]) / ".agents"
actual_root = Path(".agents")
errors = []


def entries(root):
    if root.is_symlink():
        errors.append(f"Lien symbolique interdit : {root}")
        return {}

    files = {}
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_symlink():
            errors.append(f"Lien symbolique interdit : {relative}")
        elif path.is_file():
            files[relative] = path
    return files


expected = entries(expected_root)
actual = entries(actual_root)
for path in sorted(expected.keys() - actual.keys()):
    errors.append(f"Fichier manquant : .agents/{path}")
for path in sorted(actual.keys() - expected.keys()):
    errors.append(f"Fichier ajouté : .agents/{path}")
for path in sorted(expected.keys() & actual.keys()):
    expected_file = expected[path]
    actual_file = actual[path]
    if (
        actual_file.read_bytes() != expected_file.read_bytes()
        or (actual_file.stat().st_mode & 0o111) != (expected_file.stat().st_mode & 0o111)
    ):
        errors.append(f"Fichier modifié : .agents/{path}")

profile = Path("site-profile.md")
required = (
    "Domaine", "Thématique", "Rubriques actives", "Exemples de référence",
    "Marques", "Sources prioritaires", "Frontières éditoriales",
    "Alternatives hors thématique",
)
if not profile.is_file():
    errors.append("site-profile.md est absent.")
else:
    sections = dict(re.findall(
        r"^##[ \t]+([^\n]+)\n(.*?)(?=^#{1,2}[ \t]|\Z)",
        profile.read_text(encoding="utf-8"),
        flags=re.MULTILINE | re.DOTALL,
    ))
    for heading in required:
        body = re.sub(r"<!--.*?-->", "", sections.get(heading, ""), flags=re.DOTALL)
        if not body.strip():
            errors.append(f"Section absente ou vide dans site-profile.md : {heading}")

pattern = re.compile(r"\.agents/skills/[a-zA-Z0-9_.-]+/SKILL\.md")
workflows = Path(".github/workflows")
for path in (
    Path("AGENTS.md"),
    *sorted(workflows.glob("*.yml")),
    *sorted(workflows.glob("*.yaml")),
):
    if path.is_file():
        for reference in sorted(set(pattern.findall(path.read_text(encoding="utf-8")))):
            if not Path(reference).is_file():
                errors.append(f"Skill introuvable dans {path} : {reference}")

if errors:
    for error in errors:
        print(error, file=sys.stderr)
    sys.exit(1)
PY
