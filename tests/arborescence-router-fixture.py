"""Exercise the CLI against independent synthetic trees and real site checkouts."""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
router = root / ".agents/skills/arborescence-router/scripts/plan.py"


def run(site, entries, *args):
    return subprocess.check_output(
        [sys.executable, str(router), *args], cwd=site,
        input=json.dumps(entries), text=True,
    )


def parse(table):
    return {row[0]: row[1:] for line in table.splitlines()[2:]
            if (row := [cell.strip() for cell in line.strip("|").split("|")])}


def git(site, *args):
    return subprocess.check_output(["git", "-C", str(site), *args], text=True)


def check_synthetic(theme, base, labels, truth):
    with tempfile.TemporaryDirectory() as work:
        site = Path(work)
        git(site, "init", "-q")
        git(site, "remote", "add", "origin", "synthetic")
        (site / "page-types.json").write_bytes((root / "page-types.json").read_bytes())
        (site / "agents.lock").touch()
        config = site / "editorial-execution.json"
        config.write_text(json.dumps({
            "guide": {"active": True, "source_of_truth": truth, "paths": []},
        }))
        (site / "site-profile.md").write_text("## Typage\n\n- trust: convention propre\n")
        types = ["comparison", "guide", "usage", "brand", "deal", "trust"]
        entries = ["/", f"/{base}/"]
        hubs_by_title = {
            f"/{base}/ensemble/": "Équipements et accessoires",
            f"/{base}/panorama/": "Tous les produits",
            f"/{base}/inventaire/": "Catalogue",
        }
        entries.extend({"url": url, "title": title} for url, title in hubs_by_title.items())
        entries.extend({"url": f"/{base}/{kind}/", "title": label}
                       for kind, label in zip(types, labels))
        entries.extend([
            {"url": f"/{base}/a/", "title": "Choix initial"},
            {"url": f"/{base}/a-ou-b/", "title": "Choix combiné"},
            {"url": f"/{base}/b/", "title": "Choix secondaire"},
            {"url": f"/{base}/alias/", "title": "Nom principal : notes"},
            {"url": f"/{base}/autre/", "title": "Nom principal : détails"},
            {"url": f"/{base}/indecis/", "title": "Indéterminé"},
            {"url": f"/{base}/exception/", "title": "Convention propre"},
            f"/{base}/existante/",
        ])
        for name in ("ancienne", "existante"):
            page = site / base / name / "index.html"
            page.parent.mkdir(parents=True)
            page.write_text(f"<h1>Comment vérifier {name}</h1>")
        git(site, "add", ".")
        table = run(site, entries)
        rows = parse(table)
        for kind in types:
            assert rows[f"/{base}/{kind}/"][0] == kind, table
        assert rows[f"/{base}/alias/"][-2:] == ["DOUBLON", f"même nom principal avec /{base}/autre/"], table
        for path in ("/", f"/{base}/", *hubs_by_title):
            assert rows[path][0] == "HUB", table
            assert rows[path][3] == ("édition HTML manuelle" if truth == "html" else "render_command du site")
        assert rows[f"/{base}/ancienne/"][-2] == "HORS LISTE", table
        assert rows[f"/{base}/existante/"][3:5] == ["AUDIT puis contenu", "À FAIRE"], table
        assert rows[f"/{base}/exception/"][0] == "trust", table
        assert rows[f"/{base}/indecis/"][-2] == "À TRANCHER", table
        for slug in ("a", "a-ou-b", "b"):
            assert rows[f"/{base}/{slug}/"][-2] == "DOUBLON", table
        assert all(row[-1] != "—" for row in rows.values()
                   if row[-2] in {"DOUBLON", "À TRANCHER"}), table
        assert json.loads(config.read_text())["ignored_paths"] == [
            "index.html", f"{base}/index.html",
            *(f"{url.strip('/')}/index.html" for url in hubs_by_title),
        ]
        assert (site / ".content/plan/arborescence.md").read_text() == table
        print(f"## {theme}\n\n{table}")


def check_real(site):
    paths = git(site, "ls-files", "-z", "--", "*.html").split("\0")
    urls = {"/" + quote(path.removesuffix("index.html") if path == "index.html"
                      or path.endswith("/index.html") else path, safe="/")
            for path in paths if path and not any(part.startswith(".") for part in Path(path).parts)}
    sitemap = site / "sitemap.xml"
    if sitemap.is_file():
        urls.update(urlsplit(loc.text).path for loc in ElementTree.parse(sitemap).findall(".//{*}loc"))
    rows = parse(run(site, sorted(urls), "--preview"))
    flagged = {url: row for url, row in rows.items()
               if row[-2] == "À TRANCHER" and (url in urls and row[3] == "AUDIT puis contenu"
                   or any(url != child and child.startswith(url.rstrip("/") + "/") for child in urls))}
    assert not flagged, flagged
    print(f"{site.name} — {len(rows)} URL, {dict(Counter(row[-2] for row in rows.values()))}")


if len(sys.argv) > 1:
    for argument in sys.argv[1:]:
        check_real(Path(argument).resolve())
else:
    check_synthetic("Jardinage", "cultiver", [
        "Famille de sécateurs", "Comment tailler une haie", "Pour les petits jardins",
        "Modèle Hortus X20", "Promotion sur les pots", "Méthode de test",
    ], "generator")
    check_synthetic("Cuisine", "preparer", [
        "Catégorie de poêles", "Comment cuire du riz", "Pour les repas en famille",
        "Gamme Culinaria", "Offre sur les casseroles", "Mentions légales",
    ], "html")
    check_synthetic("Informatique", "equipement", [
        "Types de claviers", "Configurer un écran", "Pour le télétravail",
        "Nova Q50", "Réduction sur les écrans", "À propos",
    ], "generator")
