#!/usr/bin/env python3
"""Combine the three review PDFs into one file, behind a cover page with contents and bookmarks.

Run after scripts/build-pdfs.sh. Needs Node + Playwright and pypdf.
"""
import os, subprocess, tempfile
from pypdf import PdfReader, PdfWriter

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
OUT = "LPU_Training_Review_Combined.pdf"
PARTS = [
    ("LPU_Track_Review.pdf", "1. Track review"),
    ("LPU_340h_Feasibility_Review.pdf", "2. 340-hour delivery scope & track feasibility"),
    ("LPU_Cloud_Deployment_Addendum.pdf", "3. Addendum: cloud scope, Azure or AWS"),
]

readers = [PdfReader(f) for f, _ in PARTS]
start, ranges = 2, []  # page 1 is the cover
for r in readers:
    ranges.append((start, start + len(r.pages) - 1))
    start += len(r.pages)

html = open("scripts/cover.html", encoding="utf-8").read()
for i, (a, b) in enumerate(ranges, 1):
    html = html.replace("{{P%d}}" % i, f"{a}–{b}")

with tempfile.TemporaryDirectory() as tmp:
    src, pdf = os.path.join(tmp, "cover.html"), os.path.join(tmp, "cover.pdf")
    open(src, "w", encoding="utf-8").write(html)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage();await p.goto('file://'+process.argv[1],{waitUntil:'networkidle'});"
          "await p.evaluate(()=>document.fonts.ready);"
          "await p.pdf({path:process.argv[2],format:'A4',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});"
          "await b.close();})();")
    subprocess.run(["node", "-e", js, src, pdf], check=True)
    cover = PdfReader(pdf)
    assert len(cover.pages) == 1, f"cover runs to {len(cover.pages)} pages; tighten scripts/cover.html"

    w = PdfWriter()
    w.append(cover)
    w.add_outline_item("Cover and contents", 0)
    for r, (_, title), (a, _) in zip(readers, PARTS, ranges):
        w.append(r)
        w.add_outline_item(title, a - 1)
    w.add_metadata({"/Title": "LPU Technical Training Tracks: Review, 340-Hour Feasibility and Cloud Scope",
                    "/Author": "Hitbullseye"})
    w.page_mode = "/UseOutlines"
    w.write(OUT)
print(OUT, len(w.pages), "pages; parts at", ", ".join(f"{a}-{b}" for a, b in ranges))
