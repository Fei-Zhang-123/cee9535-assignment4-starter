#!/usr/bin/env bash
# The one command: from the committed inputs in data/raw/ to figures/ and results/. Offline.
# Fetching is separate and optional for a reader: python src/fetch_data.py
set -euo pipefail
cd "$(dirname "$0")"
python src/analysis.py
