#!/usr/bin/env bash
# Builds quote-project/ as a git repo: tag v1 = baseline, HEAD = changed requirements.
set -eu
src="$(dirname "$0")/files"
mkdir -p quote-project && cd quote-project
git init -q && git config user.email qa@example.com && git config user.name qa
cp "$src/requirements-v1.md" requirements.md && git add -A && git commit -qm "Baseline requirements v1" && git tag v1
cp "$src/requirements-v2.md" requirements.md && git commit -qam "Tighten auto-approval after finance review; drop reminders; add PDF email"
