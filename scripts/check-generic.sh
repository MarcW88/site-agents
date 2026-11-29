#!/usr/bin/env bash
set -eu

cd "$(dirname -- "$0")/.."
python3 - <<'PY'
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
humanizer = Path(".agents/skills/humanizer")
failed = False

for path in sorted(Path(".agents").rglob("*")):
    if not path.is_file() or path.name == "THIRD_PARTY_NOTICES.md":
        continue

    dutch_count = 0
    for number, line in enumerate(path.read_bytes().decode("utf-8", errors="replace").splitlines(), 1):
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
