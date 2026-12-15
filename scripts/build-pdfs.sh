#!/usr/bin/env bash
# Rebuild the three review PDFs from their web pages (needs Node + Playwright).
set -euo pipefail
cd "$(dirname "$0")/.."
R=scripts/render-pdf.js

node $R site/index.html LPU_Track_Review.pdf \
  "LPU technical training: track review · Hitbullseye · December 2026" \
  "#verdicts,#fixes,#add,#mapping" \
  "#map .st{margin-bottom:9px} #map .map{padding-top:4px;margin-top:12px} #map .ln{padding-top:26px} #mix{padding-top:14px} #mix .w{break-inside:avoid} #cm{gap:5px;margin-top:10px!important} #cm .bar .t{height:15px} #cm .bar{font-size:14px;line-height:1.25}"

node $R site-340/index.html LPU_340h_Feasibility_Review.pdf \
  "LPU 340-hour delivery scope & track feasibility · Hitbullseye · December 2026" \
  "#plans,#compare,#add"

node $R site-cloud/index.html LPU_Cloud_Deployment_Addendum.pdf \
  "Addendum: cloud scope (deployment-focused), Azure or AWS · Hitbullseye · December 2026" \
  "#module,#hours"

python3 - <<'PY'
from pypdf import PdfReader, PdfWriter
for f, t in [("LPU_Track_Review.pdf", "LPU Technical Training Mandate: Track Review"),
             ("LPU_340h_Feasibility_Review.pdf", "LPU Training Delivery Scope & Track Feasibility Review (340 Hours)"),
             ("LPU_Cloud_Deployment_Addendum.pdf", "Addendum: Cloud Scope (Deployment-Focused): Azure or AWS")]:
    w = PdfWriter(clone_from=PdfReader(f))
    w.add_metadata({"/Title": t, "/Author": "Hitbullseye"})
    w.write(f)
    print(f, len(w.pages), "pages")
PY

# Combined edition: cover + all three documents in one PDF
python3 scripts/combine-pdfs.py
