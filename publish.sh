#!/usr/bin/env bash
# Publish Commons entries to datahub.io/commons/<name>.
# Usage: ./publish.sh [--create-publication] [--dry-run] <name>...
set -euo pipefail
REPO=datasets/commons-datasets
DRY=0; CREATE=0; NAMES=()
for a in "$@"; do case $a in --dry-run) DRY=1;; --create-publication) CREATE=1;; *) NAMES+=("$a");; esac; done
run() { if [ $DRY = 1 ]; then echo "would run: $*"; else "$@"; fi; }

cd "$(dirname "$0")"
for n in "${NAMES[@]}"; do
  [ -f "$n/datapackage.json" ] && [ -f "$n/README.md" ] || { echo "missing files in $n"; exit 1; }
  python3 -c "import json,sys; d=json.load(open('$n/datapackage.json')); assert d['name']=='$n' and d['resources'] and d['licenses']" || { echo "bad datapackage.json in $n"; exit 1; }
  code=$(curl -s -o /dev/null -w '%{http_code}' "https://datahub.io/commons/$n")
  [ "$code" = 404 ] || { echo "datahub.io/commons/$n returns $code: refusing to overwrite"; exit 1; }
  echo "ok: $n (datahub.io/commons/$n is free)"
done
[ "$(gh repo view $REPO --json visibility -q .visibility)" = PUBLIC ] || run gh repo edit $REPO --visibility public --accept-visibility-change-consequences
[ $CREATE = 1 ] && run dh publication create commons -n "DataHub Commons"
for n in "${NAMES[@]}"; do
  t=$(python3 -c "import json; print(json.load(open('$n/datapackage.json'))['title'])")
  run dh publish --github $REPO --subdir "$n" -p commons -n "$n" -t "$t"
done
