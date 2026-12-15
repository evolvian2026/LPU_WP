#!/usr/bin/env python3
"""Project recommendations: 20 projects per track, with problem statement, implementation
guidelines and step-by-step instructions.

The projects live in scripts/projects/T1.txt ... T11.txt, one block per project:

    @ Title
    m: <where in the course> | <level> | <effort> | <team>
    p: problem statement
    s: tech stack
    g: implementation guideline        (one line each, 3 or more)
    - step                             (one line each, 6 or more, in order)
    d: deliverables
    x: stretch goals
    a: AI rule (optional; otherwise set by phase)

A line starting with "n:" before the first project is the track's note.
Writes LPU_Track_Project_Recommendations.md and site-projects/index.html; build the PDF with
python3 scripts/build_pdfs.py projects
"""
import html, os, re
import make_course_plans as cp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "scripts", "projects")
MD_OUT = os.path.join(ROOT, "LPU_Track_Project_Recommendations.md")
HTML_OUT = os.path.join(ROOT, "site-projects", "index.html")
PER_TRACK = 20

AI_RULE = {
    "Phase 1": "AI: explain only, no generated code",
    "Phase 2": "AI: assisted, keep an AI log",
    "Capstone": "AI: assisted, AI log and review",
}
LEVEL_C = {"Foundation": "#0A7A3E", "Intermediate": "#0A5CFF", "Advanced": "#6A35E8", "Capstone": "#D42A1E"}
GROUP_TITLE = {
    "Phase 1": "Phase 1 projects: foundation (individual)",
    "Phase 2": "Phase 2 projects: specialisation, cloud and AI-assisted engineering",
    "Capstone": "Capstone-grade projects (teams of 3 to 4)",
}

INTRO = ("This catalogue gives Hitbullseye trainers and LPU faculty 20 ready-to-run projects for each of the 11 finalised tracks: 220 in all. "
         "Each project has a problem statement, implementation guidelines, the tech stack, step-by-step instructions, deliverables and stretch goals. "
         "The projects follow the course plans: Phase 1 projects use the Phase 1 modules, Phase 2 projects add the specialisation, the track's default cloud "
         "and AI-assisted engineering, and the capstone-grade projects are the capstone options from the course plans with one addition per track.")

USE = [
    ("Order", "Projects are numbered in teaching order. Phase 1 projects come first (individual work), then Phase 2, then capstone-grade "
              "projects for teams of 3 to 4. In T5 and T6 the Phase 2 and capstone projects are split by lane."),
    ("Minimum load", "Each student completes at least 4 Phase 1 projects, 3 Phase 2 projects and 1 capstone-grade project. The rest are "
                     "for faster learners, extra lab days, hackathons and portfolio building. Trainers choose; the catalogue is not a fixed sequence."),
    ("Effort", "The effort shown is the total for one student (or one team for capstones): lab hours in class plus self-practice. "
               "Phase 1 projects take 6 to 12 h, Phase 2 projects 12 to 20 h, capstone-grade projects 40 to 60 h per team."),
    ("Data", "Use public or synthetic data only. No real student, patient, customer or financial records. Where a project names "
             "a public dataset or API, any equivalent will do."),
    ("Cloud", "Phase 2 projects use the track's default cloud from the course plans. The table below gives the equivalent service on the "
              "other cloud for batches that chose it. Use free-tier or credit-backed student accounts, set a budget alert first, and delete resources after the review."),
]

STANDARDS = [
    "A Git repository from day one, with small, meaningful commits; for team projects, feature branches and reviewed pull requests.",
    "A README with the problem, how to run it, screenshots, design decisions and known limits.",
    "Automated tests for the core logic, and a CI run on every push for Phase 2 and capstone projects.",
    "No secrets in code: environment variables locally, the cloud's secret store when deployed.",
    "Input validation and clear error messages; no stack traces shown to users.",
    "For Phase 2 and capstone projects: a 3-minute demo video and a live or recorded deployment.",
    "A viva: the student explains any line of the code and any design choice. Code the student cannot explain earns no credit.",
]

AI_RULES = [
    ("Phase 1 projects", "AI may explain concepts, errors and documentation. It does not write the project's code. "
                         "This protects the fundamentals that the AI-off placement tests measure."),
    ("Phase 2 projects", "AI coding assistants (Claude Code, Codex, Google Antigravity or similar) are allowed. Keep an AI log: "
                         "the prompt, what was accepted, what was changed and why, and how it was tested."),
    ("Capstone projects", "As Phase 2, plus a short AI-usage section in the report and a review of every AI-written change by a teammate."),
]

CLOUD_MAP = [
    ("Virtual machines", "Azure Virtual Machines", "Amazon EC2"),
    ("Object storage", "Azure Blob Storage", "Amazon S3"),
    ("Managed SQL database", "Azure Database for PostgreSQL / MySQL, Azure SQL", "Amazon RDS"),
    ("Container registry", "Azure Container Registry (ACR)", "Amazon ECR"),
    ("Run containers", "Azure Container Apps", "Amazon ECS on Fargate"),
    ("Managed web app platform", "Azure App Service", "AWS Elastic Beanstalk"),
    ("Serverless functions", "Azure Functions", "AWS Lambda"),
    ("Identity and access", "Microsoft Entra ID, Azure RBAC, managed identities", "AWS IAM roles and policies"),
    ("Secrets", "Azure Key Vault", "AWS Secrets Manager / SSM Parameter Store"),
    ("Monitoring and logs", "Azure Monitor, Application Insights", "Amazon CloudWatch"),
    ("CI/CD sign-in", "GitHub Actions with OpenID Connect to Azure", "GitHub Actions with OpenID Connect to AWS"),
]

RUBRIC = [
    ("Working solution", 30, "Meets the problem statement; handles the edge cases named in the steps."),
    ("Code quality and design", 20, "Readable, structured, sensible names; design choices explained in the README."),
    ("Testing", 15, "Automated tests for the core logic; meaningful cases, not only the happy path."),
    ("Engineering practice", 15, "Git history, CI, documentation, secrets handled correctly, AI log where required."),
    ("Deployment and security", 10, "Runs where it should (local, container or cloud); least privilege, validated input."),
    ("Presentation and viva", 10, "Clear demo; the student can explain the code and the trade-offs."),
]


def parse(code):
    path = os.path.join(DATA, f"{code}.txt")
    note, projects, cur = "", [], None
    for n, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        tag, _, rest = line.partition(" ") if line[0] in "@-" else line.partition(":")
        rest = rest.strip()
        if line.startswith("@ "):
            cur = dict(title=line[2:].strip(), g=[], steps=[], a="")
            projects.append(cur)
        elif line.startswith("- "):
            cur["steps"].append(line[2:].strip())
        elif tag == "n" and cur is None:
            note = rest
        elif tag in ("m", "p", "s", "d", "x", "a"):
            assert cur is not None, f"{path}:{n}: field before the first project"
            cur[tag] = rest
        elif tag == "g":
            cur["g"].append(rest)
        else:
            raise SystemExit(f"{path}:{n}: unknown line: {line[:60]}")
    for i, p in enumerate(projects, 1):
        p["id"] = f"{code}-{i:02d}"
        where, level, effort, team = [x.strip() for x in p["m"].split("|")]
        p.update(where=where, level=level, effort=effort, team=team)
        p["group"] = next(g for g in GROUP_TITLE if where.startswith(g))
        p["ai"] = p["a"] or AI_RULE[p["group"]]
    return note, projects


def check(tracks):
    seen = set()
    for t, note, ps in tracks:
        assert len(ps) == PER_TRACK, f"{t['code']}: {len(ps)} projects"
        order = [p["group"] for p in ps]
        assert order == sorted(order, key=list(GROUP_TITLE).index), f"{t['code']}: projects not in phase order"
        for p in ps:
            for k in ("p", "s", "d", "x"):
                assert p.get(k), f"{p['id']}: missing {k}"
            assert len(p["g"]) >= 3, f"{p['id']}: {len(p['g'])} guidelines"
            assert len(p["steps"]) >= 6, f"{p['id']}: {len(p['steps'])} steps"
            assert p["level"] in LEVEL_C, f"{p['id']}: level {p['level']}"
            assert p["title"].lower() not in seen, f"{p['id']}: duplicate title"
            seen.add(p["title"].lower())


def load():
    tracks = [(t, *parse(t["code"])) for t in cp.T]
    check(tracks)
    return tracks


# ---------------------------------------------------------------- Markdown
def md(tracks):
    o = ["# Technical training tracks: project recommendations", "",
         "Hitbullseye × Lovely Professional University · 20 projects per track, 220 in all · December 2026", "", INTRO, "",
         "## How to use this catalogue", ""]
    o += [f"- **{a}.** {b}" for a, b in USE] + ["", "### Standards for every project", ""] + [f"- {s}" for s in STANDARDS]
    o += ["", "### Use of AI", ""] + [f"- **{a}.** {b}" for a, b in AI_RULES]
    o += ["", "### Cloud services: Azure and AWS equivalents", "", "| Need | Azure | AWS |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in CLOUD_MAP]
    o += ["", "### Evaluation rubric (100 marks)", "", "| Criterion | Marks | What earns them |", "|---|---:|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in RUBRIC] + [""]
    for t, note, ps in tracks:
        o += [f"## {t['code']} {t['name']}", "", f"Cloud: {t['cloud']}.", ""]
        if note:
            o += [f"> {note}", ""]
        o += ["| # | Project | Where | Level | Effort |", "|---|---|---|---|---|"]
        o += [f"| {p['id']} | {p['title']} | {p['where']} | {p['level']} | {p['effort']} |" for p in ps] + [""]
        for p in ps:
            o += [f"### {p['id']} {p['title']}", "",
                  f"*{p['where']} · {p['level']} · {p['effort']} · {p['team']} · {p['ai']}*", "",
                  f"**Problem statement.** {p['p']}", "", "**Implementation guidelines**", ""]
            o += [f"- {g}" for g in p["g"]]
            o += ["", f"**Tech stack.** {p['s']}", "", "**Step-by-step**", ""]
            o += [f"{i}. {s}" for i, s in enumerate(p["steps"], 1)]
            o += ["", f"**Deliverables.** {p['d']}", "", f"**Stretch goals.** {p['x']}", ""]
    return "\n".join(o)


# ---------------------------------------------------------------- HTML
E = html.escape
CSS = """
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:Figtree,Arial,sans-serif;color:#14161B;background:#fff;font-size:14px;line-height:1.45}
.w{max-width:960px;margin:0 auto;padding:0 28px}
header{padding:40px 0 12px}
.stripe{display:flex;width:240px;height:8px;margin-bottom:22px}.stripe i{flex:1}
.eb{font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#0A5CFF;margin:0 0 6px}
h1{font-size:36px;line-height:1.1;margin:0 0 10px;font-weight:800}
h2{font-size:26px;margin:0 0 10px;font-weight:800;line-height:1.15}
h3{font-size:17px;margin:18px 0 8px;font-weight:800}
p{margin:0 0 8px}.lede{font-size:16px;color:#4A5160}.mute{color:#4A5160}.small{font-size:12px;color:#6B7280}
section{padding:22px 0}
table{width:100%;border-collapse:collapse;margin:6px 0 10px}
th{font-size:11px;text-transform:uppercase;letter-spacing:.7px;color:#6B7280;text-align:left;padding:6px 8px;border-bottom:2px solid #14161B}
td{padding:6px 8px;border-bottom:1px solid #E6E4DC;vertical-align:top;font-size:13px}
td.n{font-weight:700;white-space:nowrap}td.k{font-weight:700;width:22%}
ul,ol{margin:4px 0 0;padding-left:18px}li{margin:2px 0;font-size:13px}
.toc{columns:2;gap:28px;margin:8px 0 0;padding:0;list-style:none}
.toc li{padding:4px 0;border-bottom:1px solid #EFEDE6;font-size:13.5px;break-inside:avoid}.toc b{display:inline-block;width:40px}
.thead{border-left:8px solid;padding:4px 0 4px 14px;margin-bottom:10px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.chip{font-size:11.5px;border:1px solid #DCDAD2;border-radius:20px;padding:1px 9px;color:#4A5160;white-space:nowrap}
.lv{display:inline-block;font-size:11px;font-weight:800;color:#fff;border-radius:4px;padding:1px 7px}
.note{border-left:3px solid #B87D00;padding:4px 10px;background:#FFF8E6;font-size:13px;margin:8px 0}
.grp td{background:#F6F5F0;font-weight:800;font-size:12px;text-transform:uppercase;letter-spacing:.6px;color:#4A5160}
.gh{font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:1px;color:#4A5160;border-bottom:2px solid #14161B;padding:4px 0;margin:18px 0 0}
.proj{border:1px solid #E2E0D8;border-radius:10px;padding:12px 16px 10px;margin:12px 0}
.ph{display:flex;align-items:baseline;gap:10px}.ph h3{margin:0;font-size:17px}
.id{font-weight:800;font-size:12.5px;color:#fff;border-radius:5px;padding:2px 8px;white-space:nowrap}
.proj .chips{margin:6px 0 8px}
.prob{font-size:13.5px}
.cols{display:grid;grid-template-columns:1fr 1.15fr;gap:20px}
h4{font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:#6B7280;margin:8px 0 2px}
.cols p{font-size:13px;margin:0 0 4px}
.box{background:#F6F5F0;border-radius:10px;padding:12px 14px}
.idx td{padding:4px 8px;font-size:12.5px}.idx td.wh{color:#4A5160;font-size:12px}
"""


def card(p, color):
    chips = "".join(f"<span class='chip'>{E(x)}</span>" for x in (p["where"], p["effort"], p["team"], p["ai"]))
    lv = f"<span class='lv' style='background:{LEVEL_C[p['level']]}'>{E(p['level'])}</span>"
    gl = "".join(f"<li>{E(g)}</li>" for g in p["g"])
    st = "".join(f"<li>{E(s)}</li>" for s in p["steps"])
    return (f"<article class='proj'><div class='ph'><span class='id' style='background:{color}'>{p['id']}</span><h3>{E(p['title'])}</h3></div>"
            f"<div class='chips'>{lv}{chips}</div><p class='prob'><b>Problem statement.</b> {E(p['p'])}</p>"
            f"<div class='cols'><div><h4>Implementation guidelines</h4><ul>{gl}</ul><h4>Tech stack</h4><p>{E(p['s'])}</p>"
            f"<h4>Deliverables</h4><p>{E(p['d'])}</p><h4>Stretch goals</h4><p>{E(p['x'])}</p></div>"
            f"<div><h4>Step-by-step</h4><ol>{st}</ol></div></div></article>")


def page(tracks):
    toc = "".join(f"<li><b>{t['code']}</b>{E(t['name'])}</li>" for t, _, _ in tracks)
    use = "".join(f"<tr><td class='k'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in USE)
    ai = "".join(f"<tr><td class='k'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in AI_RULES)
    cm = "".join(f"<tr><td class='k'>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in CLOUD_MAP)
    rb = "".join(f"<tr><td class='k'>{E(a)}</td><td style='text-align:right;font-weight:800'>{b}</td><td>{E(c)}</td></tr>" for a, b, c in RUBRIC)
    h = [f"<header><div class='w'><div class='stripe'><i style='background:#D42A1E'></i><i style='background:#0A5CFF'></i>"
         f"<i style='background:#B87D00'></i><i style='background:#6A35E8'></i></div>"
         f"<p class='eb'>Hitbullseye × Lovely Professional University</p><h1>Technical training tracks: project recommendations</h1>"
         f"<p class='lede'>20 projects per track, 220 in all, with problem statements, implementation guidelines and step-by-step instructions · December 2026</p></div></header>",
         f"<section id='intro'><div class='w'><h2>How to use this catalogue</h2><p>{E(INTRO)}</p><table>{use}</table>"
         f"<h3>Tracks</h3><ul class='toc'>{toc}</ul></div></section>",
         f"<section id='rules'><div class='w'><h2>Common rules for every project</h2><div class='box'><h3 style='margin-top:0'>Standards</h3><ul>"
         + "".join(f"<li>{E(s)}</li>" for s in STANDARDS) + "</ul></div>"
         f"<h3>Use of AI</h3><table>{ai}</table>"
         f"<h3>Cloud services: Azure and AWS equivalents</h3><table><tr><th>Need</th><th>Azure</th><th>AWS</th></tr>{cm}</table>"
         f"<h3>Evaluation rubric (100 marks)</h3><table><tr><th>Criterion</th><th style='text-align:right'>Marks</th><th>What earns them</th></tr>{rb}</table>"
         "</div></section>"]
    for t, note, ps in tracks:
        tl, tc = cp.TIER[t["tier"]]
        rows, last = "", None
        for p in ps:
            if p["group"] != last:
                rows += f"<tr class='grp'><td colspan='5'>{E(GROUP_TITLE[p['group']])}</td></tr>"
                last = p["group"]
            rows += (f"<tr><td class='n'>{p['id']}</td><td><b>{E(p['title'])}</b></td><td class='wh'>{E(p['where'])}</td>"
                     f"<td><span class='lv' style='background:{LEVEL_C[p['level']]}'>{E(p['level'])}</span></td><td style='white-space:nowrap'>{E(p['effort'])}</td></tr>")
        notehtml = f"<p class='note'>{E(note)}</p>" if note else ""
        body, last = "", None
        for p in ps:
            if p["group"] != last:
                body += f"<p class='gh'>{E(GROUP_TITLE[p['group']])}</p>"
                last = p["group"]
            body += card(p, tc)
        h.append(f"<section id='{t['code'].lower()}'><div class='w'><div class='thead' style='border-color:{tc}'><p class='eb' style='color:{tc}'>{E(tl)}</p>"
                 f"<h2>{t['code']} {E(t['name'])}</h2><div class='chips'><span class='chip'>Cloud: {E(t['cloud'])}</span>"
                 f"<span class='chip'>Target roles: {E(t['roles'])}</span></div></div>{notehtml}"
                 f"<h3>Project index</h3><table class='idx'><tr><th>#</th><th>Project</th><th>Where in the course</th><th>Level</th><th>Effort</th></tr>{rows}</table>"
                 f"<div class='cards'>{body}</div></div></section>")
    return ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>LPU technical training tracks: project recommendations</title>"
            "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap'>"
            f"<style>{CSS}</style></head><body>{''.join(h)}</body></html>")


if __name__ == "__main__":
    tr = load()
    open(MD_OUT, "w", encoding="utf-8").write(md(tr))
    os.makedirs(os.path.dirname(HTML_OUT), exist_ok=True)
    open(HTML_OUT, "w", encoding="utf-8").write(page(tr))
    n = sum(len(ps) for _, _, ps in tr)
    words = len(re.findall(r"\w+", md(tr)))
    print(f"checks passed; {n} projects, ~{words} words;", MD_OUT, HTML_OUT)
