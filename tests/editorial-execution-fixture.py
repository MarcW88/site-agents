"""Build a disposable site repository for the editorial-execution CI check."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

CENTRAL = Path(__file__).resolve().parent.parent
HTML = "<!doctype html><title>Fixture</title>\n"
PAGE = "marques/product/index.html"
STEPS = (
    "audit", "intention", "evidence-register", "affiliate-value", "justified-plan",
    "writing", "fact-check", "humanizer", "general-writing", "anti-ai-slop",
    "internal-linking-audit", "seo", "editorial-qa", "render", "PUBLISH_REVIEW",
)


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def trace(mode):
    steps = [
        {"name": name, "status": "OK", "checked": f"Contrôle de test {name}",
         "corrected": "Aucune correction requise sur la page de test.",
         "evidence": f"Extrait de test pour {name}"}
        for name in STEPS if mode != "missing-ai-slop" or name != "anti-ai-slop"
    ]
    steps[-1].update(
        result="PASS — READY_FOR_HUMAN_VALIDATION",
        rendered_html=PAGE,
        rendered_sha256=hashlib.sha256(HTML.encode()).hexdigest(),
    )
    return {"workflow": "brand-content-workflow", "type": "PRODUCT", "steps": steps}


def run(mode, summary=None):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        git(root, "init", "-q")
        git(root, "config", "user.name", "CI Fixture")
        git(root, "config", "user.email", "fixture@example.invalid")
        page = root / PAGE
        page.parent.mkdir(parents=True)
        page.write_text("<!doctype html><title>Before</title>\n", encoding="utf-8")
        git(root, "add", ".")
        git(root, "commit", "-qm", "test: create published page fixture")
        base = git(root, "rev-parse", "HEAD")

        page.write_text(HTML, encoding="utf-8")
        config = {
            section: {"active": section == "brand" and mode != "inactive",
                      "paths": [f"{folder}/*.html"]}
            for section, folder in (
                ("guide", "guides"), ("usage", "usages"), ("comparison", "comparatifs"),
                ("brand", "marques"), ("deal", "bons-plans"), ("trust", "confiance"),
            )
        }
        (root / "editorial-execution.json").write_text(json.dumps(config), encoding="utf-8")
        trace_path = root / ".content/runs/product.json"
        trace_path.parent.mkdir(parents=True)
        trace_path.write_text(json.dumps(trace(mode)), encoding="utf-8")
        git(root, "add", ".")
        git(root, "commit", "-qm", "test: edit page and record editorial passes")
        command = [sys.executable, str(CENTRAL / "scripts/check-execution.py"),
                   "--root", str(root), "--base", base]
        if summary:
            command.extend(["--summary", summary])
        return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    sys.exit(run(*sys.argv[1:]))
