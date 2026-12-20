#!/bin/sh
set -eu
cd "$(dirname "$0")"
for rev in 8079cb41a2ffe14d1359d28804f9b564479e2549 584ead96373769224aa9996d9a3c194d1ca4c75f 3e0a50c988e72e7c4d3ffe6f8d139c9b09ef9710 7e44b6240d9519f58a9a75ae95f1e888d072aa18 600b61f71a8393fdca11c48dec93f53e9e3024d1 72f330818c96747b3c467883c44c32e0bf73009f
do
  git cat-file -e "$rev^{commit}" || git fetch --no-tags origin "$rev"
done
python3 -B bounds.py
python3 -B verify.py
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
export GIT_DIR="$(git rev-parse --absolute-git-dir)"
git archive 3e0a50c988e72e7c4d3ffe6f8d139c9b09ef9710 docs/research/advisor-ledger-divergence > "$temp/a.tar"
git archive 7e44b6240d9519f58a9a75ae95f1e888d072aa18 docs/research/before-owner-action docs/advisor-review skills trial > "$temp/b.tar"
cd "$temp"
tar -xf a.tar
tar -xf b.tar
python3 -B docs/research/advisor-ledger-divergence/audit.py
cd docs/research/before-owner-action
python3 -B verify.py --source
python3 -B display/check.py
python3 -B index.py --check
shasum -a 256 -c SHA256SUMS > "$temp/checks"
echo '原件与派生记录核对完成'
