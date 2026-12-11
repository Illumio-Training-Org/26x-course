#!/bin/bash
# Builds track_scripts/setup-changes from src/. Run after editing src/.
cd "$(dirname "$0")" || exit 1
grep -q '^APPEOF$' src/change-control.py && { echo "src/change-control.py must not contain a line 'APPEOF'"; exit 1; }
cat src/setup-head.sh src/change-control.py src/setup-tail.sh > track_scripts/setup-changes
chmod +x track_scripts/setup-changes
bash -n track_scripts/setup-changes && echo "built track_scripts/setup-changes"
