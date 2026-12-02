#!/usr/bin/env bash
# Builds shop/ (git repo with main pushed to a local bare remote origin.git), then applies the working changes.
set -eu
src="$(cd "$(dirname "$0")/files" && pwd)"
git init -q --bare origin.git
mkdir shop && cd shop && git init -q -b main && git config user.email dev@example.com && git config user.name dev
mkdir shipping && cp "$src/old-fee.py" shipping/fee.py && echo "team notes v1" > notes.txt
git add -A && git commit -qm "feat: shipping fee calculation" && git commit -q --allow-empty -m "chore: setup ci"
git remote add origin ../origin.git && git push -q -u origin main
# working changes for this task
if [ -d "$src/new/shipping" ]; then cp -R "$src/new/." .; else cp "$src/new/fee.py" shipping/fee.py; fi
echo "personal todo: call vendor" >> notes.txt   # unrelated change, must not be committed
