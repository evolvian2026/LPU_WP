#!/usr/bin/env bash
# Rebuild the three review PDFs and the combined edition (needs Node + Playwright and pypdf).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build_pdfs.py
