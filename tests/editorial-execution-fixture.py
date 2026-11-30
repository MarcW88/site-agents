"""Build a disposable site repository for the editorial-execution CI check."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

CENTRAL = Path(__file__).resolve().parent.parent
HTML = "<!doctype html><title>Fixture</title><p>Guide concret.</p>\n"
SOURCE = "brand_reviewed_output.py"
RENDERER = """from pathlib import Path
from brand_reviewed_output import TITLE

page = Path('marques/product/index.html')
page.parent.mkdir(parents=True, exist_ok=True)
page.write_text(f'<!doctype html><title>{TITLE}</title><p>Guide concret.</p>\\n', encoding='utf-8')
"""
PAGE = "marques/product/index.html"
CLASSIFICATION_HTML = (
    '<!doctype html><html><head><title>Fixture</title>'
    '<meta name="robots" content="index,follow"></head>'
    '<body><p>Phrase d’origine.</p>'
    '<!-- INLINE_AFFILIATE:fixture:SUBJECT:START -->'
    '<p>Voir le prix.</p><!-- INLINE_AFFILIATE:fixture:SUBJECT:END -->'
    '</body></html>\n'
)
VALIDATOR_CASES = {"validator-touched", "validator-untouched", "validator-all"}
CLASSIFICATION_EDITS = {
    "technical": ("</head>", '<link rel="stylesheet" href="/fixture.css"></head>'),
    "affiliate-block": ("Voir le prix.", "Consulter le marchand."),
    "text-change": ("Phrase d’origine.", "Phrase modifiée."),
    "robots-change": ("index,follow", "noindex,follow"),
}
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
        for name in STEPS if mode != "missing-step" or name != "anti-ai-slop"
    ]
    for step in steps:
        checklist = CENTRAL / ".agents/skills" / step["name"] / "checklist.json"
        if checklist.is_file():
            step["findings"] = {key: {"status": "ABSENT"} for key in json.loads(checklist.read_text())}
    findings = next(step["findings"] for step in steps if step["name"] == "humanizer")
    findings["pattern-01"] = {"status": "CORRIGÉ", "avant": "Introduction générique.",
                              "après": "Guide concret."}
    findings["pattern-02"] = {"status": "CONSERVÉ", "raison": "Terme défini dans le contexte."}
    if mode == "findings-missing":
        del findings["pattern-01"]
    if mode == "findings-after-absent":
        findings["pattern-01"]["après"] = "Détail introuvable."
    if mode == "findings-before-present":
        findings["pattern-01"]["avant"] = "Guide concret"
    if mode == "findings-no-reason":
        del findings["pattern-02"]["raison"]
    steps[-1].update(
        result="PASS — READY_FOR_HUMAN_VALIDATION",
        rendered_html=PAGE,
        rendered_sha256=hashlib.sha256(HTML.encode()).hexdigest(),
    )
    return {"workflow": "brand-content-workflow", "type": "PRODUCT", "steps": steps}


def run(mode, summary=None, execution="pr"):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        git(root, "init", "-q")
        git(root, "config", "user.name", "CI Fixture")
        git(root, "config", "user.email", "fixture@example.invalid")
        page = root / PAGE
        html_source = mode in {"html-source", "html-source-overlap"}
        source_path = "fragments/product.html" if html_source else SOURCE
        source = root / source_path
        source.parent.mkdir(parents=True, exist_ok=True)
        renderer = RENDERER
        if html_source:
            renderer = renderer.replace("from brand_reviewed_output import TITLE", "")
            renderer = renderer[:renderer.index("page.write_text")] + (
                "page.write_text(Path('fragments/product.html').read_text())\n"
            )
        (root / "render.py").write_text(renderer, encoding="utf-8")
        before = HTML.replace("Fixture", "Before") if html_source else "TITLE = 'Before'\n"
        source.write_text(before, encoding="utf-8")
        subprocess.run([sys.executable, "render.py"], cwd=root, check=True)
        if mode in CLASSIFICATION_EDITS:
            page.write_text(CLASSIFICATION_HTML, encoding="utf-8")
        git(root, "add", source_path, "render.py", PAGE)
        git(root, "commit", "-qm", "test: create published page fixture")
        base = git(root, "rev-parse", "HEAD")

        untouched = mode in {"validator-untouched", "validator-all"}
        if not untouched:
            source.write_text(HTML if html_source else "TITLE = 'Fixture'\n", encoding="utf-8")
        shared = mode in {"shared-source", "shared-render-once"}
        active_sections = {"brand", "guide", "trust"} if shared else {"brand"}
        config = {
            section: {
                "active": section in active_sections and mode != "inactive",
                "paths": [f"{folder}/*.html"],
                "source_paths": [source_path] if section == "brand" else [],
                "render_command": "true" if mode == "no-render" or mode in CLASSIFICATION_EDITS else "python3 render.py",
            }
            for section, folder in (
                ("guide", "guides"), ("usage", "usages"), ("comparison", "comparatifs"),
                ("brand", "marques"), ("deal", "bons-plans"), ("trust", "confiance"),
            )
        }
        if mode == "html-source-overlap":
            config["brand"]["paths"].append("fragments/*.html")
            config["shared_source_paths"] = [source_path]
        if shared:
            config["shared_source_paths"] = [SOURCE]
            config["guide"]["source_paths"] = [SOURCE]  # Shared classification takes precedence.
        if mode == "shared-render-once":
            for section in active_sections:
                config[section]["render_command"] = "echo fixture-render-invocation && python3 render.py"
        if mode in VALIDATOR_CASES:
            config["brand"]["validate_command"] = (
                "python3 -c 'import sys; print(*range(25), sep=chr(10), flush=True); "
                "print(\"fixture validator failure\", file=sys.stderr, flush=True); sys.exit(1)'"
            )
        (root / "editorial-execution.json").write_text(json.dumps(config), encoding="utf-8")
        files = [source_path, "editorial-execution.json"]
        if mode != "missing-trace" and mode not in CLASSIFICATION_EDITS:
            trace_path = root / ".content/runs/brand/product.json"
            trace_path.parent.mkdir(parents=True)
            trace_path.write_text(json.dumps(trace(mode)), encoding="utf-8")
            files.append(str(trace_path.relative_to(root)))
        if mode == "outside":
            (root / "outside.html").write_text(HTML, encoding="utf-8")
        if mode in CLASSIFICATION_EDITS:
            before, after = CLASSIFICATION_EDITS[mode]
            page.write_text(CLASSIFICATION_HTML.replace(before, after), encoding="utf-8")
            files = [str(page.relative_to(root)), "editorial-execution.json"]
        git(root, "add", *files)
        git(root, "commit", "-qm", "test: change editorial fixture")
        if mode == "post-merge":
            page.write_text(HTML.replace("Fixture", "Tampered"), encoding="utf-8")
        command = [sys.executable, str(CENTRAL / "scripts/check-execution.py"),
                   "--root", str(root), "--base", base]
        if mode == "post-merge" or execution == "post-merge":
            command.extend(["--post-merge"])
        if mode == "validator-all":
            command.append("--all-validators")
        if summary:
            command.extend(["--summary", summary])
        return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    sys.exit(run(*sys.argv[1:]))
