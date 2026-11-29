#!/usr/bin/env bash
set -eu

cd "$(dirname -- "$0")/.."
if grep -riEn --exclude=THIRD_PARTY_NOTICES.md 'bloc-notes|e ink|remarkable|boox|supernote|liseuse|kindle|rangement|atelier' .agents/; then
    exit 1
else
    status=$?
    if [ "$status" -ne 1 ]; then
        exit "$status"
    fi
fi
