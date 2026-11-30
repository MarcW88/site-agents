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

python3 - "$scratch" "$scripts" <<'PY'
from fnmatch import fnmatchcase
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

expected_root = Path(sys.argv[1]) / ".agents"
actual_root = Path(".agents")
errors = []
expected_types = expected_root.parent / "page-types.json"
actual_types = Path("page-types.json")
if expected_types.is_file() and (
    not actual_types.is_file() or actual_types.read_bytes() != expected_types.read_bytes()
):
    errors.append("page-types.json ne correspond pas à la version déclarée.")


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
def read_sections(path):
    return dict(re.findall(
        r"^##[ \t]+([^\n]+)\n(.*?)(?=^#{1,2}[ \t]|\Z)",
        path.read_text(encoding="utf-8"),
        flags=re.MULTILINE | re.DOTALL,
    ))


def normalized_lines(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    return [re.sub(r"\s+", "", line) for line in text.splitlines() if line.strip()]


central_scripts = Path(sys.argv[2])
template = read_sections(central_scripts.parent / "templates/site-profile.md")
if not profile.is_file():
    errors.append("site-profile.md est absent.")
else:
    sections = read_sections(profile)
    for heading in required:
        lines = normalized_lines(sections.get(heading, ""))
        if not lines:
            errors.append(f"Section absente ou vide dans site-profile.md : {heading}")
        elif lines == ["NEEDS_OWNER_INPUT"]:
            print(f"AVERTISSEMENT : site-profile.md / {heading} : NEEDS_OWNER_INPUT", file=sys.stderr)
        elif set(lines) & set(normalized_lines(template[heading])):
            errors.append(f"Texte du modèle dans site-profile.md : {heading}")

pattern = re.compile(r"\.agents/skills/[a-zA-Z0-9_.-]+/SKILL\.md")
skill_name = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`")
allowlist = {
    line.strip()
    for line in (central_scripts / "skill-ref-allowlist.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.lstrip().startswith("#")
}
agent_instructions = Path("AGENTS.md")
workflow_skills = sorted(actual_root.glob("skills/*-workflow/SKILL.md"))
workflows = Path(".github/workflows")
for path in (
    agent_instructions,
    *workflow_skills,
    *sorted(workflows.glob("*.yml")),
    *sorted(workflows.glob("*.yaml")),
):
    if path.is_file():
        content = path.read_text(encoding="utf-8")
        for reference in sorted(set(pattern.findall(content))):
            if not Path(reference).is_file():
                errors.append(f"Skill introuvable dans {path} : {reference}")
        if path == agent_instructions or path in workflow_skills:
            for name in sorted(set(skill_name.findall(content)) - allowlist):
                if not (actual_root / "skills" / name).is_dir():
                    errors.append(f"Skill introuvable dans {path} : {name}")

execution = Path("editorial-execution.json")


def validate_site_path(section, field, value, kind):
    path = Path(value)
    if path.is_absolute() or not path.resolve().is_relative_to(Path.cwd()):
        errors.append(f"{section}: {field} doit pointer vers le site : {value}")
    elif not getattr(path, kind)():
        errors.append(f"{section}: {field} introuvable : {value}")


def validate_execution(config):
    if not isinstance(config, dict):
        raise ValueError("objet JSON attendu")
    for section, settings in config.items():
        if not isinstance(settings, dict) or settings.get("active") is not True:
            continue
        if settings.get("source_of_truth") not in ("html", "generator"):
            errors.append(f"{section}: source_of_truth doit être html ou generator")
        for field, kind in (("config", "is_file"), ("data_dir", "is_dir")):
            value = settings.get(field)
            if field not in settings or (value is not None and (
                not isinstance(value, str) or not value.strip()
            )):
                errors.append(f"{section}: {field} doit être un chemin ou null")
            elif isinstance(value, str):
                validate_site_path(section, field, value, kind)
        for field in ("validate_command", "render_command"):
            command = settings.get(field)
            if field == "validate_command" and field in settings and command is None:
                continue
            if not isinstance(command, str) or not command.strip():
                errors.append(f"{section}: {field} doit être une commande")
                continue
            lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
            lexer.whitespace_split = True
            script = next((token for token in lexer if token.endswith(".py")), None)
            if script:
                validate_site_path(section, field, script, "is_file")


def patterns(settings, field):
    values = settings.get(field, [])
    if not isinstance(values, list) or not all(isinstance(item, str) for item in values):
        raise ValueError(f"{field} doit contenir une liste de motifs.")
    return values


def validate_path_overlap(config):
    sections = [section for section in config.values() if isinstance(section, dict)]
    page_paths = [pattern for section in sections for pattern in patterns(section, "paths")]
    source_paths = patterns(config, "shared_source_paths") + [
        pattern for section in sections for pattern in patterns(section, "source_paths")
    ]
    if not page_paths or not source_paths:
        return
    inventory = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--others"])
    for path in sorted(set(inventory.decode().split("\0")) - {""}):
        if (any(fnmatchcase(path, pattern) for pattern in page_paths)
                and any(fnmatchcase(path, pattern) for pattern in source_paths)
                and Path(path).is_file()):
            errors.append(f"fichier déclaré à la fois comme page et comme source : {path}")



try:
    config = json.loads(execution.read_text(encoding="utf-8"))
    validate_execution(config)
    validate_path_overlap(config)
except (OSError, ValueError) as error:
    errors.append(f"{execution}: {error}")


if errors:
    for error in errors:
        print(error, file=sys.stderr)
    sys.exit(1)
PY
