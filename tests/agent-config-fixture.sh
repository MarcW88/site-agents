#!/usr/bin/env bash
set -euo pipefail

mode=${1:-complete}
central=$(cd "$(dirname -- "$0")/.." && pwd)
fixture=$(mktemp -d)
trap 'rm -rf "$fixture"' EXIT

if [[ "$mode" == skill-dependency ]]; then
    mkdir -p "$fixture/scripts" "$fixture/.agents/skills/fixture"
    cp "$central/scripts/check-generic.sh" "$fixture/scripts/"
    printf '%s\n' 'Run validate_brands.py.' > "$fixture/.agents/skills/fixture/SKILL.md"
    bash "$fixture/scripts/check-generic.sh"
    exit
fi

export SITE_AGENTS_REMOTE="$central"
git -C "$central" update-ref refs/tags/v0.0.0 HEAD
git init -q "$fixture"
cd "$fixture"
sed -n '1p; /^## /{p;s/^.*/\nDonnée éditoriale de test.\n/p;}' \
    "$central/templates/site-profile.md" > site-profile.md
mkdir -p editorial
touch editorial/config.json editorial/validate.py editorial/render.py
MODE="$mode" python3 - <<'PY'
import json
import os
from pathlib import Path

settings = {
    "active": True,
    "source_of_truth": "html",
    "config": "editorial/config.json",
    "data_dir": "editorial",
    "validate_command": 'python3 "editorial/validate.py"',
    "render_command": "python3 editorial/render.py",
}
mode = os.environ["MODE"]
if mode in {"overlap-source", "overlap-shared"}:
    Path("published").mkdir()
    Path("published/page.html").touch()
    settings["paths"] = ["published/*.html"]
    if mode == "overlap-source":
        settings["source_paths"] = ["published/page.*"]
elif mode == "missing-source":
    del settings["source_of_truth"]
elif mode == "missing-validator":
    settings["validate_command"] = "python3 editorial/absent.py"
elif mode != "complete":
    raise SystemExit(f"Unexpected fixture: {mode}")
config = {"guide": settings}
if mode == "overlap-shared":
    config["shared_source_paths"] = ["published/page.*"]
Path("editorial-execution.json").write_text(json.dumps(config))
PY
bash "$central/scripts/sync-agents.sh" v0.0.0
bash "$central/scripts/check-agents.sh"
