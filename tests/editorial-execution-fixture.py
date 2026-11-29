"""Build a disposable site repository for the editorial-execution CI check."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

CENTRAL = Path(__file__).resolve().parent.parent
HTML = "<!doctype html><title>Fixture</title>\n"
SOURCE = "brand_reviewed_output.py"
RENDERER = """from pathlib import Path
from brand_reviewed_output import TITLE

page = Path('marques/product/index.html')
page.parent.mkdir(parents=True, exist_ok=True)
page.write_text(f'<!doctype html><title>{TITLE}</title>\\n', encoding='utf-8')
"""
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
        source = root / SOURCE
        (root / "render.py").write_text(RENDERER, encoding="utf-8")
        source.write_text("TITLE = 'Before'\n", encoding="utf-8")
        subprocess.run([sys.executable, "render.py"], cwd=root, check=True)
        git(root, "add", SOURCE, "render.py", PAGE)
        git(root, "commit", "-qm", "test: create published page fixture")
        base = git(root, "rev-parse", "HEAD")

        source.write_text("TITLE = 'Fixture'\n", encoding="utf-8")
        config = {
            section: {
                "active": section == "brand" and mode != "inactive",
                "paths": [f"{folder}/*.html"],
                "source_paths": [SOURCE] if section == "brand" else [],
                "render_command": "true" if mode == "no-render" else "python3 render.py",
            }
            for section, folder in (
                ("guide", "guides"), ("usage", "usages"), ("comparison", "comparatifs"),
                ("brand", "marques"), ("deal", "bons-plans"), ("trust", "confiance"),
            )
        }
        (root / "editorial-execution.json").write_text(json.dumps(config), encoding="utf-8")
        files = [SOURCE, "editorial-execution.json"]
        if mode != "missing-trace":
            trace_path = root / ".content/runs/brand/product.json"
            trace_path.parent.mkdir(parents=True)
            trace_path.write_text(json.dumps(trace(mode)), encoding="utf-8")
            files.append(str(trace_path.relative_to(root)))
        if mode == "outside":
            (root / "outside.html").write_text(HTML, encoding="utf-8")
        git(root, "add", *files)
        git(root, "commit", "-qm", "test: edit content module without generated HTML")
        if mode == "post-merge":
            page.write_text(HTML.replace("Fixture", "Tampered"), encoding="utf-8")
        command = [sys.executable, str(CENTRAL / "scripts/check-execution.py"),
                   "--root", str(root), "--base", base]
        if mode == "post-merge":
            command.extend(["--post-merge"])
        if summary:
            command.extend(["--summary", summary])
        return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    sys.exit(run(*sys.argv[1:]))
