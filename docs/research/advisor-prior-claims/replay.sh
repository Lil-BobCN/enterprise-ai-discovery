#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GIT_DIR="$(git rev-parse --absolute-git-dir)"
rev=7e44b6240d9519f58a9a75ae95f1e888d072aa18
git archive "$rev" | tar -xf - -C "$tmp"
(
cd "$tmp/docs/research/before-owner-action"
python3 -B verify.py --source
python3 -B display/check.py
python3 -B index.py --check
shasum -a 256 -c SHA256SUMS > "$tmp/sums"
)
python3 -B test.py "$tmp"
python3 -B read.py "$tmp"
shasum -a 256 -c SHA256SUMS
