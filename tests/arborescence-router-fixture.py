"""Verify the routing plan against a synthetic site and print the worked example."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
router = root / ".agents/skills/arborescence-router/scripts/plan.py"
entries = [
    {"url": "/guides/mesure/", "intent": "mesure"},
    {"url": "/guides/entretien/", "intent": "entretien"},
    {"url": "/choix/modeles/", "intent": "choix", "candidates": ["comparison"]},
    {"url": "/guides/installer/", "intent": "installation"},
    {"url": "/guides/montage/", "intent": "installation"},
    {"url": "/a-qualifier/", "intent": "doute", "candidates": ["guide", "usage"]},
]
expected = """| URL | Type | Workflow d’analyse | Workflow de contenu | Mode | Statut |
| --- | --- | --- | --- | --- | --- |
| /guides/mesure/ | guide | guide-analysis-workflow | guide-content-workflow | AUDIT puis contenu | À FAIRE |
| /guides/entretien/ | guide | guide-analysis-workflow | guide-content-workflow | création | À FAIRE |
| /choix/modeles/ | comparison | comparison-analysis-workflow | comparison-content-workflow | création | À FAIRE |
| /guides/installer/ | — | — | — | création | À TRANCHER |
| /guides/montage/ | — | — | — | création | À TRANCHER |
| /a-qualifier/ | — | — | — | création | À TRANCHER |
"""
with tempfile.TemporaryDirectory() as work:
    site = Path(work)
    (site / "page-types.json").write_bytes((root / "page-types.json").read_bytes())
    (site / "editorial-execution.json").write_text(json.dumps({"guide": {"paths": ["guides/*/index.html"]}}))
    (site / "guides/mesure").mkdir(parents=True)
    (site / "guides/mesure/index.html").touch()
    answer = subprocess.check_output([sys.executable, str(router)], cwd=site,
                                     input=json.dumps(entries), text=True)
    assert answer == expected, answer
    assert (site / ".content/plan/arborescence.md").read_text() == expected
    print(answer, end="")
