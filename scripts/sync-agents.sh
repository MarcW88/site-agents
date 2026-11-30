#!/usr/bin/env bash
set -euo pipefail

version=${1:-}
if [[ $# -ne 1 || ! $version =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    printf 'Usage: %s <tag vX.Y.Z>\n' "$0" >&2
    exit 1
fi

cd "$(git rev-parse --show-toplevel)"
central=${SITE_AGENTS_REMOTE:-https://github.com/MarcW88/site-agents.git}
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

git init -q "$scratch/source"
git -C "$scratch/source" fetch -q --depth=1 "$central" "refs/tags/$version"
git -C "$scratch/source" archive FETCH_HEAD .agents > "$scratch/agents.tar"
tar -xf "$scratch/agents.tar" -C "$scratch"

(
    cd "$scratch"
    find .agents -type f ! -path .agents/MANIFEST.sha256 -print0 |
        LC_ALL=C sort -z | xargs -0 -r sha256sum
) > "$scratch/.agents/MANIFEST.sha256"

if git -C "$scratch/source" cat-file -e FETCH_HEAD:page-types.json 2>/dev/null; then
    git -C "$scratch/source" show FETCH_HEAD:page-types.json > "$scratch/page-types.json"
    mv -- "$scratch/page-types.json" page-types.json
fi

rm -rf -- .agents
mv -- "$scratch/.agents" .agents
printf '%s\n' "$version" > agents.lock
