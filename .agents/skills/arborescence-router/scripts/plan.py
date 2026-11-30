"""Generate the routing plan from routes and editorial intent evidence."""

from collections import Counter
from fnmatch import fnmatchcase
import json
from pathlib import Path, PurePosixPath
import sys
from urllib.parse import urlsplit


def route_path(url):
    path = urlsplit(url).path
    if not path.startswith("/") or ".." in PurePosixPath(path).parts:
        raise ValueError(f"URL non normalisée : {url}")
    if path.endswith(".html"):
        return path.lstrip("/")
    return str(PurePosixPath(path.lstrip("/")) / "index.html")


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def plan(entries, config, types):
    intents = Counter(entry["intent"] for entry in entries if entry["intent"])
    lines = ["| URL | Type | Workflow d’analyse | Workflow de contenu | Mode | Statut |",
             "| --- | --- | --- | --- | --- | --- |"]
    for entry in entries:
        url = entry["url"]
        path = route_path(url)
        covered = [
            kind for kind in types
            if any(fnmatchcase(path, pattern) for pattern in config.get(kind, {}).get("paths", []))
        ]
        candidates = set(covered or entry.get("candidates", []))
        if candidates - types.keys():
            raise ValueError(f"Type inconnu pour {url}")
        exists = entry.get("exists", Path(path).is_file())
        mode = "AUDIT puis contenu" if exists else "création"
        if len(candidates) != 1 or not entry["intent"] or intents[entry["intent"]] > 1:
            kind, analysis, content, status = "—", "—", "—", "À TRANCHER"
        else:
            kind = next(iter(candidates))
            analysis = types[kind]["analysis"] or "—"
            content = types[kind]["content"]
            status = "FAIT" if entry.get("done") is True else "À FAIRE"
        row = (url, kind, analysis, content, mode, status)
        lines.append("| " + " | ".join(value.replace("|", "&#124;") for value in row) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    text = plan(json.load(sys.stdin), load("editorial-execution.json"), load("page-types.json"))
    output = Path(".content") / "plan/arborescence.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(text, end="")
