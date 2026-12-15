#!/usr/bin/env python3
"""Build the review PDFs from their web pages.

1. One PDF per document, each with its own footer and page numbers.
2. A combined edition: a cover with contents, then the three documents, with
   one footer stamped across every page and continuous page numbers.

Needs Node + Playwright and pypdf. Run from anywhere: python3 scripts/build_pdfs.py
"""
import html, os, subprocess, tempfile
from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
RENDER = "scripts/render-pdf.js"
COMBINED = "LPU_Training_Review_Combined.pdf"
COMBINED_TITLE = "LPU Technical Training Tracks: Review, 340-Hour Feasibility and Cloud Scope"

DOCS = [
    dict(src="site/index.html", out="LPU_Track_Review.pdf",
         title="LPU Technical Training Mandate: Track Review",
         bookmark="1. Track review",
         footer="LPU technical training: track review · Hitbullseye · December 2026",
         breaks="#verdicts,#fixes,#add,#mapping",
         css="#map .st{margin-bottom:9px} #map .map{padding-top:4px;margin-top:12px} #map .ln{padding-top:26px} "
             "#mix{padding-top:14px} #mix .w{break-inside:avoid} #cm{gap:5px;margin-top:10px!important} "
             "#cm .bar .t{height:15px} #cm .bar{font-size:14px;line-height:1.25}"),
    dict(src="site-340/index.html", out="LPU_340h_Feasibility_Review.pdf",
         title="LPU Training Delivery Scope & Track Feasibility Review (340 Hours)",
         bookmark="2. 340-hour delivery scope & track feasibility",
         footer="LPU 340-hour delivery scope & track feasibility · Hitbullseye · December 2026",
         breaks="#ai,#plans,#compare,#add", css=".aim article{break-inside:avoid}"),
    dict(src="site-cloud/index.html", out="LPU_Cloud_Deployment_Addendum.pdf",
         title="Addendum: Cloud Scope (Deployment-Focused): Azure or AWS",
         bookmark="3. Addendum: cloud scope, Azure or AWS",
         footer="Addendum: cloud scope (deployment-focused), Azure or AWS · Hitbullseye · December 2026",
         breaks="#module,#hours", css=""),
]

# A one-off page print: margin 0, no footer, transparent background unless the page paints one.
PRINT_JS = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
            "const p=await b.newPage();await p.goto('file://'+process.argv[1],{waitUntil:'networkidle'});"
            "await p.evaluate(()=>document.fonts.ready);"
            "await p.pdf({path:process.argv[2],format:'A4',printBackground:process.argv[3]==='bg',"
            "margin:{top:0,bottom:0,left:0,right:0}});await b.close();})();")


def render(d, out, footer):
    subprocess.run(["node", RENDER, d["src"], out, footer, d["breaks"], d["css"]], check=True)


def print_html(markup, tmp, name, background):
    src, pdf = os.path.join(tmp, name + ".html"), os.path.join(tmp, name + ".pdf")
    open(src, "w", encoding="utf-8").write(markup)
    subprocess.run(["node", "-e", PRINT_JS, src, pdf, "bg" if background else "nobg"], check=True)
    return PdfReader(pdf)


def set_meta(writer, title):
    writer.add_metadata({"/Title": title, "/Author": "Hitbullseye"})


def footer_overlay(labels, tmp):
    """One A4 page per label: label on the left, 'n / total' on the right, in the footer band."""
    total = len(labels)
    pages = "".join(
        f'<div class="pg"><div class="f"><span>{html.escape(l)}</span><span>{i} / {total}</span></div></div>'
        for i, l in enumerate(labels, 1))
    markup = ("<!DOCTYPE html><html><head><meta charset='utf-8'>"
              "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Figtree:wght@400&display=swap'>"
              "<style>@page{size:A4;margin:0}body{margin:0}"
              ".pg{width:210mm;height:297mm;position:relative;break-after:page;overflow:hidden}"
              ".f{position:absolute;left:13mm;right:13mm;bottom:7mm;display:flex;justify-content:space-between;"
              "font:6.4pt Figtree,sans-serif;color:#777}</style></head><body>" + pages + "</body></html>")
    return print_html(markup, tmp, "footer", background=False)


def main():
    # 1. Separate documents, each with its own footer.
    for d in DOCS:
        render(d, d["out"], d["footer"])
        w = PdfWriter(clone_from=PdfReader(d["out"]))
        set_meta(w, d["title"])
        w.write(d["out"])
        print(d["out"], len(w.pages), "pages")

    # 2. Combined edition.
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, d in enumerate(DOCS):
            out = os.path.join(tmp, f"part{i}.pdf")
            render(d, out, "-")  # same layout, no footer: it is stamped below
            parts.append(PdfReader(out))

        start, ranges = 2, []  # page 1 is the cover
        for r in parts:
            ranges.append((start, start + len(r.pages) - 1))
            start += len(r.pages)

        cover_html = open("scripts/cover.html", encoding="utf-8").read()
        for i, (a, b) in enumerate(ranges, 1):
            cover_html = cover_html.replace("{{P%d}}" % i, f"{a}–{b}")
        cover = print_html(cover_html, tmp, "cover", background=True)
        assert len(cover.pages) == 1, f"cover runs to {len(cover.pages)} pages; tighten scripts/cover.html"

        w = PdfWriter()
        w.append(cover)
        for r in parts:
            w.append(r)
        labels = ["LPU technical training tracks: combined edition · Hitbullseye · December 2026"]
        for d, r in zip(DOCS, parts):
            labels += [d["footer"]] * len(r.pages)
        overlay = footer_overlay(labels, tmp)
        assert len(overlay.pages) == len(w.pages), "footer overlay and document page counts differ"
        for page, stamp in zip(w.pages, overlay.pages):
            page.merge_page(stamp)

        w.add_outline_item("Cover and contents", 0)
        for d, (a, _) in zip(DOCS, ranges):
            w.add_outline_item(d["bookmark"], a - 1)
        set_meta(w, COMBINED_TITLE)
        w.page_mode = "/UseOutlines"
        w.write(COMBINED)
    print(COMBINED, len(w.pages), "pages; parts at", ", ".join(f"{a}-{b}" for a, b in ranges))


if __name__ == "__main__":
    main()
