"""Generate the evaluation rubrics and performance buckets for the 12 tracks, Phase 1 and Phase 2.

Writes LPU_Track_Evaluation_Rubrics.md and site-rubrics/index.html from:
  - the shared criteria and rules below (Part A, and the shared rows in every track's rubric), and
  - one file per track in scripts/rubrics/T*.txt with the track's own criteria.

Track file format:
  key: value        lang, gate, dep, iv, c (strong capstone), a1/b1 (after Phase 1: Higher / Lower bucket),
                    a2/b2 (after Phase 2)
  @ p1 mt 14 | Name | Evidence          a criterion: phase (p1, p2 or p2[Lane name]), component, weight
  4: ... / 3: ... / 2: ... / 1: ...      its four level descriptors

Components: p1 mt (module tests, 30), p1 mp (mini-projects, 15), p2 pr (module practicals, 25), p2 tr (track round, 5).
The script stops if a weight total is off, a lane is unknown, a descriptor is missing or a name repeats.

The weights follow the assessment framework in the course plans (scripts/make_course_plans.py, ASSESS).

Usage: python3 scripts/make_rubrics.py
Then build the PDF with python3 scripts/build_pdfs.py rubrics.
"""
import html, os, re

import make_course_plans as cp

ROOT = cp.ROOT
MD_OUT = os.path.join(ROOT, "LPU_Track_Evaluation_Rubrics.md")
HTML_OUT = os.path.join(ROOT, "site-rubrics", "index.html")
SRC = os.path.join(ROOT, "scripts", "rubrics")

LEVELS = [(4, "Strong"), (3, "Competent"), (2, "Developing"), (1, "Not yet")]
CUT = 70          # composite score for the Higher bucket
REVIEW = 65       # bottom of the review band
CAP_MIN = 28      # capstone points (of 40) for the Higher bucket in Phase 2
KEY_MIN = 3       # level needed on the key AI-off test (gate coding test in Phase 1, company-pattern test in Phase 2)
ATT_MIN = 0.75    # attendance needed
CAP_MARGIN = 2    # capstone points below the bar that still count as "one level short" (review band)

# ---------------------------------------------------------------- shared criteria
# (component, weight, name, evidence, {level: descriptor}); {lang} {gate} {ai3} {dep} {iv} come from the track file.
TEST_BANDS = "Level from the mark: 80% or more is 4, 65–79% is 3, 50–64% is 2, below 50% is 1."
P1_SHARED = {
    "dsa": ("dsa", 20, "DSA contests (AI-off)",
            "Weekly AI-off contests through Phase 1, in {lang}. Level from the share of contest problems solved, best 80% of contests counted: "
            "80% or more is 4, 65–79% is 3, 50–64% is 2, below 50% is 1.",
            {4: "Solves easy and most medium problems in time; picks the right pattern (hashing, two pointers, binary search, BFS/DFS) without hints.",
             3: "Solves easy problems reliably and about half the mediums; occasional edge-case or time-limit misses.",
             2: "Solves most easy problems; stalls on mediums; frequent wrong answers on edge cases.",
             1: "Solves few problems in contest conditions; struggles to turn an idea into working code."}),
    "ail": ("mp", 5, "AI Literacy: responsible use",
            "AI Literacy labs and the AI-use note submitted with each mini-project.",
            {4: "Uses AI to explain, test and review code, not to replace thinking; checks every suggestion; keeps private data and secrets out of prompts; notes are specific.",
             3: "Uses AI sensibly and checks most output; small lapses in checking or in the notes.",
             2: "Accepts AI output with little checking; notes thin; needs reminders on data and integrity rules.",
             1: "Relies on AI output they cannot explain; notes missing."}),
    "gcode": ("gate", 10, "Phase-gate coding test (AI-off)",
              "Proctored, 90 minutes, three problems in {lang}. " + TEST_BANDS,
              {4: "All problems correct with efficient solutions and clean, readable code.",
               3: "Two problems fully correct with reasonable complexity; the third partly done.",
               2: "One problem fully correct; others partial.",
               1: "No problem fully correct."}),
    "gsql": ("gate", 10, "Phase-gate SQL test (AI-off)",
             "Proctored, 60 minutes, on a shared practice database. " + TEST_BANDS,
             {4: "Correct joins, subqueries, window functions and CTEs on unfamiliar questions; explains index choices.",
              3: "Correct joins and aggregation; small errors in window functions or edge cases.",
              2: "Simple queries and joins correct; errors in grouping and subqueries.",
              1: "Basic SELECT only."}),
    "gtrack": ("gate", 10, "Phase-gate track test",
               "Proctored, 60–90 minutes, covering {gate}. " + TEST_BANDS,
               {4: "Applies the whole Phase 1 syllabus to unfamiliar problems, accurately and in time.",
                3: "Secure on most topics; a few gaps under time pressure.",
                2: "Recalls topics but applies them unevenly.",
                1: "Major gaps across modules."}),
}
P2_SHARED = {
    "aip": ("ai", 10, "AI module practical",
            "Timed task on an unfamiliar repository (AI module, part 2), including the track's agent work: {ai3}",
            {4: "Writes a clear spec, reviews the agent's plan and every diff, uses tests as the guardrail, keeps commits small, exposes no secrets and finishes in time.",
             3: "Completes the task with an agent and tests; review catches most issues; small lapses in scope or commit hygiene.",
             2: "Partly completes; accepts diffs with little review; tests weak or missing.",
             1: "Cannot steer the agent to a working change, or ships unreviewed changes that break the tests."}),
    "cap1": ("cap", 8, "Capstone: problem and design",
             "Design review in week 1 of the capstone; scored per student from the team's work and the student's own answers.",
             {4: "Clear users, scope and success measure; a reviewed design (data model, interfaces, components) with trade-offs written down.",
              3: "Sensible scope and design; reasoning thin in places.",
              2: "Scope vague or too large; design emerged while coding.",
              1: "No usable design; scope changed late."}),
    "cap2": ("cap", 12, "Capstone: working product and code quality",
             "Repository history and the final build; the student's own commits and pull requests are read, not only the team's result.",
             {4: "Every core feature works end to end; clean, consistent code; the student's own contribution is substantial and visible in the history.",
              3: "Core features work with minor defects; mostly clean code; a fair share of the work.",
              2: "Some core features incomplete; code hard to follow; contribution small or uneven.",
              1: "Does not run end to end, or the student contributed little."}),
    "cap3": ("cap", 6, "Capstone: testing, security and reliability",
             "Test suite, CI runs and the testing and security review.",
             {4: "Automated tests cover the main paths and run in CI; inputs validated; secrets managed; errors handled and logged.",
              3: "Tests on the key paths; basic security in place.",
              2: "Few tests; obvious gaps such as hard-coded secrets or no input validation.",
              1: "No tests and clear security problems."}),
    "cap4": ("cap", 6, "Capstone: delivery and operation",
             "The track's delivery standard: {dep}.",
             {4: "Delivered to the track's standard and shown working live, with monitoring and a rollback or recovery step.",
              3: "Delivered to the standard with minor manual steps.",
              2: "Runs only locally or needs manual fixes to work.",
              1: "Not delivered."}),
    "cap5": ("cap", 4, "Capstone: documentation and AI review notes",
             "README, architecture note, run instructions and review notes on AI-written changes.",
             {4: "Someone new could run, understand and extend the project; AI review notes are specific and honest.",
              3: "Clear documentation with small gaps; AI notes present.",
              2: "Documentation thin; AI notes generic.",
              1: "Little or no documentation."}),
    "cap6": ("cap", 4, "Capstone: demo, questions and teamwork",
             "Final demo to a trainer and a guest from industry, with questions to each student.",
             {4: "Clear demo; answers 'why' questions about their own part with confidence; credits the team; handled conflicts well.",
              3: "Good demo; most questions answered.",
              2: "Demo uneven; struggles with questions about their own part.",
              1: "Cannot explain their own part."}),
    "cpt": ("int", 10, "Company-pattern online test (AI-off)",
            "Proctored test in the anchor recruiters' pattern for the track (aptitude is outside the 290 hours). " + TEST_BANDS,
            {4: "Would clear the higher-band cut-off, with time to spare on the coding section.",
             3: "Would clear the standard cut-off.",
             2: "Near the cut-off; loses marks on medium coding problems or accuracy.",
             1: "Well below the cut-off."}),
    "mock": ("int", 10, "Technical mock interviews",
             "Two mock interviews of at least 30 minutes, by a trainer and an industry panellist: {iv}. The two scores are averaged.",
             {4: "Precise on fundamentals; codes live while explaining; discusses their own project's design and trade-offs; communicates clearly.",
              3: "Sound on most questions; needs hints on depth; explains their project adequately.",
              2: "Patchy fundamentals; struggles to explain their own project.",
              1: "Cannot answer core questions or code live."}),
}

P1_GROUPS = [("dsa", "DSA contests", 20), ("mt", "Module tests", 30), ("mp", "Mini-projects", 20), ("gate", "Phase-gate assessment", 30)]
P2_GROUPS = [("pr", "Module practicals", 25), ("ai", "AI module practical", 10), ("cap", "Capstone", 40), ("int", "Interview readiness", 25)]

# ---------------------------------------------------------------- Part A text
INTRO = ("After each phase, every student is scored on one rubric for their track and placed in one of two performance buckets: "
         "a Higher bucket for strong students and a Lower bucket for students who need improvement. The rubric follows the assessment "
         "framework in the course plans, so the weights are the same ones trainers already work to. The bucket decides what each student "
         "gets next, never whether they continue: every student goes on to Phase 2, and every student is supported towards the drives.")
BUCKETS = [
    ("Higher bucket (A) · strong", "#00804A",
     "On track for placement at the track's higher bands. Gets stretch work: industry projects (set 2), earlier certification attempts, "
     "and, after Phase 2, priority for the higher-band and product-company drives."),
    ("Lower bucket (B) · needs improvement", "#B87D00",
     "Not yet at the standard on one or more criteria. Gets a written improvement plan aimed at the criteria scored 1 or 2, extra practice and "
     "clinics, and a re-check that can move the student to the Higher bucket."),
]
SCALE = [("4", "Strong", "Meets the criterion fully and goes beyond it, independently. What a recruiter's higher band expects."),
         ("3", "Competent", "Meets the criterion with minor gaps. What a recruiter's standard band expects."),
         ("2", "Developing", "Partly meets the criterion; needs help or more practice on clear points."),
         ("1", "Not yet", "Attempted, but well short of the criterion."),
         ("0", "Not submitted", "Absent without a make-up, not submitted, or an integrity breach (AI used in an AI-off assessment, or work the student cannot explain).")]
RULES1 = [f"Composite score of {CUT} or more out of 100.",
          "Phase-gate coding test at level 3 or above (campus drives open with an AI-off coding round).",
          "No criterion at level 0.",
          "Attendance of 75% or more in Phase 1."]
RULES2 = [f"Composite score of {CUT} or more out of 100.",
          f"Capstone of {CAP_MIN} or more out of its 40 points (the six capstone rows added together).",
          "Company-pattern online test at level 3 or above.",
          "No criterion at level 0, and attendance of 75% or more in Phase 2."]
REVIEW_TXT = (f"A student with a composite from {REVIEW} to just below {CUT} who meets the other conditions, or a student at {CUT} or more who misses "
              "exactly one other condition by one level (for the capstone bar, within 2 points of it), is in the review band. The track lead looks at the student's last two weeks of work and "
              "holds a 20-minute viva, then records the decision and the reason. Without that review the student stays in the Lower bucket.")
AFTER = [
    ("After Phase 1 · Higher bucket", [
        "Phase 2 on the standard plan, with industry projects (set 2) from the first week and the track's stretch work (below).",
        "Eligible to sit the Tier 3 entry assessment (T10, T11, T12) if not already in Tier 3.",
        "May lead a peer lab group for Lower-bucket students for one hour a week, which counts as interview evidence."]),
    ("After Phase 1 · Lower bucket", [
        "Phase 2 on the same plan, the same hours and the same final standard: the bucket changes support, not the syllabus.",
        "A written improvement plan within 5 working days: each criterion scored 1 or 2, the target level, and the practice to get there (the track's focus is below).",
        "A one-hour clinic three times a week in the first two weeks of Phase 2 (days 1–12), outside the 290 hours (LPU schedules the slot), plus set 1 projects to rebuild foundations.",
        "A re-check on day 12 of Phase 2 (the end of its second week): the criteria scored 1 or 2 are re-assessed, the composite is recalculated with the new levels, and a student who now meets every rule moves to the Higher bucket.",
        "In T5 and T6, the trainer may advise a move to the better-fit lane; in Tier 3, a move to a Tier 1 or 2 track if the gap is large and the student agrees."]),
    ("After Phase 2 · Higher bucket", [
        "Placement-ready: the list goes to the TPO for the higher-band and product-company drives first (for example GenC Next / Pro, Digital, Prime, DSE / SP, and product companies).",
        "The Tier-Upgrade Sprint (about 40 hours before the drives) aims at the next band up."]),
    ("After Phase 2 · Lower bucket", [
        "A bridge plan in the Tier-Upgrade Sprint window, aimed at the criteria scored 1 or 2.",
        "A second company-pattern test and a second mock interview at the end of the sprint; a student who now meets every rule moves to the Higher bucket.",
        "The bucket never bars a student from a drive: the TPO decides eligibility. It guides which drives to prioritise and what support to give."]),
]
FAIR = [
    ("Who scores", "Trainers score tests, practicals and mini-projects. The capstone and mock interviews are scored by two assessors (the trainer and an industry "
     "guest or a second trainer) and averaged; if they differ by more than one level, the track lead reviews."),
    ("Calibration", "Before each phase-end, assessors of a track score three sample submissions together and agree the levels, so a 3 means the same in every batch."),
    ("AI rules", "DSA contests, the phase-gate tests and the company-pattern test are AI-off and proctored, as campus tests are. Projects and the capstone use AI "
     "openly, with notes. Using AI in an AI-off assessment, or submitting work the student cannot explain, scores 0 on that criterion and is referred under LPU's academic-integrity rules."),
    ("Make-ups", "One make-up sitting within 10 working days for an absence with a documented reason; otherwise the criterion scores 0."),
    ("Timing", "Phase 1: results and improvement plans within 5 working days of the phase gate, before Phase 2 batches start. Phase 2: results within "
     "5 working days of the last mock interview, before the Tier-Upgrade Sprint."),
    ("Same cut-off everywhere", f"The cut-off ({CUT}) and the conditions are the same in every batch and track, so a bucket means the same thing everywhere. "
     "If fewer than one student in five, or more than four in five, land in the Higher bucket in a batch, the track lead checks the papers and the marking "
     "before results are released; the cut-off does not move."),
    ("Records and privacy", "Scores and buckets are kept in LPU's own systems. They are never posted on the public training hub or its request desk, "
     "which show batch-level counts only. Each student sees their own scores, levels and plan."),
]

# ---------------------------------------------------------------- read the track files
def load():
    tracks = []
    for t in cp.T:
        path = os.path.join(SRC, f"{t['code']}.txt")
        info, rows, cur = {}, [], None
        for n, line in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            m = re.match(r"@ (p1|p2)(?:\[(.+?)\])? (\w+) (\d+) \| (.+?) \| (.+)$", line)
            if m:
                ph, lane, comp, w, name, ev = m.groups()
                cur = dict(phase=ph, lane=lane, comp=comp, w=int(w), name=name, ev=ev, lv={})
                rows.append(cur)
                continue
            m = re.match(r"([1-4]): (.+)$", line)
            if m and cur:
                cur["lv"][int(m.group(1))] = m.group(2)
                continue
            m = re.match(r"(\w+): (.+)$", line)
            assert m and m.group(1) in {"lang", "gate", "dep", "iv", "c", "a1", "b1", "a2", "b2"}, f"{path}:{n}: cannot read: {line}"
            info[m.group(1)] = m.group(2)
        tracks.append(dict(t=t, info=info, rows=rows))
    return tracks


def shared_row(spec, info, t):
    comp, w, name, ev, lv = spec
    fill = dict(lang=info["lang"], gate=info["gate"], dep=info["dep"], iv=info["iv"], ai3=t["ai3"])
    return dict(comp=comp, w=w, name=name, ev=ev.format(**fill), lv=dict(lv), shared=True, lane=None)


def rubric(tr, phase):
    """Rows of one phase's rubric, in group order: [(group label, weight, [rows])]."""
    t, info = tr["t"], tr["info"]
    own = [dict(r, shared=False) for r in tr["rows"] if r["phase"] == phase]
    if phase == "p1":
        shared = [shared_row(P1_SHARED[k], info, t) for k in ["dsa", "ail", "gcode", "gsql", "gtrack"]]
        groups = P1_GROUPS
    else:
        shared = [shared_row(P2_SHARED[k], info, t) for k in ["aip", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "cpt", "mock"]]
        groups = P2_GROUPS
    out = []
    for key, label, w in groups:
        rs = [r for r in own if r["comp"] == key] + [r for r in shared if r["comp"] == key]
        if key == "int":
            rs += [r for r in own if r["comp"] == "tr"]
        out.append((label, w, rs))
    return out


def lanes(tr):
    return [k for k in cp.lanes_of(tr["t"])]


def rows_for_lane(groups, lane):
    return [r for _, _, rs in groups for r in rs if r["lane"] in (None, lane)]


def check(tracks):
    names = set()
    for tr in tracks:
        code, ls = tr["t"]["code"], lanes(tr)
        for k in ["lang", "gate", "dep", "iv", "c", "a1", "b1", "a2", "b2"]:
            assert tr["info"].get(k), f"{code}: missing {k}"
        for r in tr["rows"]:
            assert sorted(r["lv"]) == [1, 2, 3, 4], f"{code} {r['name']}: needs levels 4, 3, 2 and 1"
            assert (r["phase"], r["comp"]) in {("p1", "mt"), ("p1", "mp"), ("p2", "pr"), ("p2", "tr")}, f"{code} {r['name']}: bad component"
            assert r["lane"] is None or r["lane"] in ls, f"{code} {r['name']}: unknown lane {r['lane']} (lanes: {ls})"
            assert r["phase"] == "p2" or r["lane"] is None, f"{code} {r['name']}: lanes are Phase 2 only"
            key = (code, r["phase"], r["lane"], r["name"])
            assert key not in names, f"{code}: repeated criterion {r['name']}"
            names.add(key)
        for phase, groups_def in [("p1", P1_GROUPS), ("p2", P2_GROUPS)]:
            g = rubric(tr, phase)
            for lane in (ls if phase == "p2" else [None]):
                rs = rows_for_lane(g, lane)
                assert sum(r["w"] for r in rs) == 100, f"{code} {phase} {lane}: weights add to {sum(r['w'] for r in rs)}"
                for (label, w, grs) in g:
                    s = sum(r["w"] for r in grs if r["lane"] in (None, lane))
                    assert s == w, f"{code} {phase} {lane} {label}: {s}, expected {w}"
    assert len(tracks) == len(cp.T) == 12


# ---------------------------------------------------------------- worked example (computed from T1)
def example(tracks):
    tr = next(x for x in tracks if x["t"]["code"] == "T1")
    rs = rows_for_lane(rubric(tr, "p1"), None)
    s1 = [3, 4, 3, 3, 3, 4, 3, 2, 3]
    s2 = [3, 3, 3, 4, 4, 3, 2, 3, 3]
    assert len(rs) == len(s1) == len(s2)
    def total(lv):
        return sum(r["w"] * l / 4 for r, l in zip(rs, lv))
    return rs, s1, s2, total(s1), total(s2)

# ---------------------------------------------------------------- Markdown
def fmt(x):
    return f"{x:g}"


def md(tracks):
    E = lambda s: s.replace("|", "/")
    o = ["# LPU Technical Training Tracks: Evaluation Rubrics and Performance Buckets", "",
         "**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)  ", "**Date:** December 2026  ",
         "**Scope:** Phase 1 and Phase 2 rubrics for the 12 finalised tracks, and the rules that place each student in a performance bucket.", "",
         "---", "", "## Part A: How the evaluation works", "", INTRO, "", "### A1. The two buckets", ""]
    o += [f"- **{a}.** {b}" for a, _, b in BUCKETS]
    o += ["", "### A2. Scoring scale", "", "| Level | Meaning | Description |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in SCALE]
    o += ["", "Each criterion has a weight. A criterion's points are its weight × level ÷ 4, and the composite is the sum of the points, out of 100. "
          "For timed tests the level comes from the mark, as each row states.", "",
          "### A3. What is assessed", "", "| Phase 1 | Weight | Phase 2 | Weight |", "|---|---|---|---|"]
    o += [f"| {a[1]} | {a[2]}% | {b[1]} | {b[2]}% |" for a, b in zip(P1_GROUPS, P2_GROUPS)]
    o += ["", "The same weights as the assessment framework in the course plans. Each track's rubric (Part B) splits them into criteria.", "",
          "### A4. Bucket rules", "", "**Higher bucket after Phase 1, all four:**", ""] + [f"{i}. {x}" for i, x in enumerate(RULES1, 1)]
    o += ["", "**Higher bucket after Phase 2, all four:**", ""] + [f"{i}. {x}" for i, x in enumerate(RULES2, 1)]
    o += ["", "Everyone else is in the Lower bucket.", "", f"**Review band.** {REVIEW_TXT}", ""]
    rs, s1, s2, t1, t2 = example(tracks)
    o += ["### A5. Worked example (T1, Phase 1)", "", "| Criterion | Weight | Student 1 level | Points | Student 2 level | Points |", "|---|---|---|---|---|---|"]
    o += [f"| {r['name']} | {r['w']} | {a} | {fmt(r['w'] * a / 4)} | {b} | {fmt(r['w'] * b / 4)} |" for r, a, b in zip(rs, s1, s2)]
    o += [f"| **Composite** | 100 | | **{fmt(t1)}** | | **{fmt(t2)}** |", "",
          f"Student 1 scores {fmt(t1)}, has a level 3 on the gate coding test and meets the other rules: **Higher bucket**. "
          f"Student 2 scores more ({fmt(t2)}) but has a level 2 on the gate coding test, so misses one condition by one level: **review band**, and stays in the "
          "Lower bucket unless the track lead's review moves them up. A high composite does not hide a weak AI-off coding result.", ""]
    o += ["### A6. After the evaluation", ""]
    for h, items in AFTER:
        o += [f"**{h}**", ""] + [f"- {x}" for x in items] + [""]
    o += ["### A7. Running it fairly", "", "| Item | Rule |", "|---|---|"] + [f"| **{a}** | {b} |" for a, b in FAIR]
    o += ["", "---", "", "## Part B: Track rubrics"]
    for tr in tracks:
        t, info = tr["t"], tr["info"]
        o += ["", f"### {t['code']} {t['name']}", "", f"*{cp.TIER[t['tier']][0]} · {t['share']}% of the cohort*", ""]
        for phase, title in [("p1", "Phase 1 rubric (170 h)"), ("p2", "Phase 2 rubric (120 h)")]:
            g = rubric(tr, phase)
            o += [f"#### {title}", "", "| Criterion and evidence | Weight | 4 Strong | 3 Competent | 2 Developing | 1 Not yet |", "|---|---|---|---|---|---|"]
            for label, w, rows in g:
                o.append(f"| **{label} · {w}%** | | | | | |")
                for r in rows:
                    lane = f" *({r['lane']})*" if r["lane"] else ""
                    o.append(f"| **{E(r['name'])}**{lane}: {E(r['ev'])} | {r['w']} | " + " | ".join(E(r["lv"][k]) for k, _ in LEVELS) + " |")
            if phase == "p2":
                if len(lanes(tr)) > 1:
                    o += ["", f"Each student is scored on the shared rows and on the rows for their own lane ({', '.join(lanes(tr))}); each lane adds up to 100."]
                o += ["", f"**What a level-4 capstone looks like in {t['code']}:** {info['c']}"]
            a, b = ("a1", "b1") if phase == "p1" else ("a2", "b2")
            o += ["", f"**Higher bucket, track stretch:** {info[a]}  ", f"**Lower bucket, improvement focus:** {info[b]}", ""]
        o += ["---"]
    return "\n".join(o) + "\n"

# ---------------------------------------------------------------- HTML
E = html.escape
CSS = cp.CSS + """
.rb{table-layout:fixed}
.rb th{font-size:10.5px}
.rb td{font-size:11.5px;line-height:1.35;padding:6px 6px}
.rb td.c b{display:block;font-size:12.5px}
.rb .ev{color:#4A5160;font-size:11px;margin-top:2px}
.rb td.w{font-weight:800;text-align:center;font-size:13px}
.rb tr.g td{background:#14161B;color:#fff;font-weight:800;font-size:11.5px;letter-spacing:.4px;padding:5px 8px}
.rb tr.sr td.c{background:#F6F5F0}
.lane{display:inline-block;font-size:10px;font-weight:700;border:1px solid #9DBBFF;color:#0A5CFF;border-radius:10px;padding:0 6px;margin-top:3px}
.lv4{color:#00804A}.lv3{color:#0A5CFF}.lv2{color:#B87D00}.lv1{color:#D42A1E}
.bk{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:10px 0}
.bk div{border-radius:10px;padding:12px 14px;border:2px solid}
.bk h3{margin:0 0 6px}
.rules{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.rules ol{margin:4px 0 0;padding-left:20px}.rules li{font-size:13px}
.after{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.after .box h3{font-size:15px}
.ex td{font-size:12.5px}.ex td.k,.ex th.k{text-align:right}
.next{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:8px 0 4px}
.next div{border-radius:8px;padding:8px 12px;font-size:12.5px;border-left:5px solid}
.capx{border-left:3px solid #00804A;background:#EEF8F2;padding:6px 10px;font-size:12.5px;margin:8px 0}
.lanenote{font-size:12px;color:#4A5160;margin:4px 0}
"""


def table_html(groups):
    head = "".join(f"<th class='lv{k}'>{k} · {E(n)}</th>" for k, n in LEVELS)
    body = ""
    for label, w, rows in groups:
        body += f"<tr class='g'><td colspan='6'>{E(label)} · {w}%</td></tr>"
        for r in rows:
            lane = f"<span class='lane'>{E(r['lane'])}</span>" if r["lane"] else ""
            body += (f"<tr class='{'sr' if r['shared'] else 'tr'}'><td class='c'><b>{E(r['name'])}</b>{lane}<div class='ev'>{E(r['ev'])}</div></td>"
                     f"<td class='w'>{r['w']}</td>" + "".join(f"<td>{E(r['lv'][k])}</td>" for k, _ in LEVELS) + "</tr>")
    return ("<table class='rb'><colgroup><col style='width:22%'><col style='width:7%'><col><col><col><col></colgroup>"
            f"<thead><tr><th>Criterion and evidence</th><th style='text-align:center'>Weight</th>{head}</tr></thead><tbody>{body}</tbody></table>")


def page(tracks):
    toc = "".join(f"<li><b>{t['t']['code']}</b>{E(t['t']['name'])}</li>" for t in tracks)
    h = [f"<header><div class='w'><div class='stripe'><i style='background:#D42A1E'></i><i style='background:#0A5CFF'></i>"
         f"<i style='background:#B87D00'></i><i style='background:#00804A'></i></div>"
         f"<p class='eb'>Hitbullseye × Lovely Professional University</p><h1>Technical training tracks: evaluation rubrics and performance buckets</h1>"
         f"<p class='lede'>Phase 1 and Phase 2 rubrics for the 12 finalised tracks, and the rules that place each student in a Higher or Lower bucket · December 2026</p></div></header>"]
    bk = "".join(f"<div style='border-color:{c}'><h3 style='color:{c}'>{E(a)}</h3><p>{E(b)}</p></div>" for a, c, b in BUCKETS)
    scale = "".join(f"<tr><td class='h lv{a if a != '0' else 1}'>{a}</td><td class='n'>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in SCALE)
    weights = "".join(f"<tr><td class='n'>{E(a[1])}</td><td class='h'>{a[2]}%</td><td class='n'>{E(b[1])}</td><td class='h'>{b[2]}%</td></tr>"
                      for a, b in zip(P1_GROUPS, P2_GROUPS))
    h.append(f"<section id='intro'><div class='w'><p class='eb'>Part A</p><h2>How the evaluation works</h2><p class='lede'>{E(INTRO)}</p>"
             f"<h3>A1. The two buckets</h3><div class='bk'>{bk}</div>"
             f"<h3>A2. Scoring scale</h3><table><tr><th>Level</th><th>Meaning</th><th>Description</th></tr>{scale}</table>"
             "<p class='small'>Each criterion has a weight. A criterion's points are its weight × level ÷ 4; the composite is the sum of the points, out of 100. "
             "For timed tests the level comes from the mark, as each row states.</p>"
             f"<h3>A3. What is assessed</h3><table><tr><th>Phase 1</th><th style='text-align:right'>Weight</th><th>Phase 2</th><th style='text-align:right'>Weight</th></tr>{weights}</table>"
             "<p class='small'>The same weights as the assessment framework in the course plans. Each track's rubric in Part B splits them into criteria.</p></div></section>")
    r1 = "".join(f"<li>{E(x)}</li>" for x in RULES1)
    r2 = "".join(f"<li>{E(x)}</li>" for x in RULES2)
    rs, s1, s2, t1, t2 = example(tracks)
    ex = "".join(f"<tr><td>{E(r['name'])}</td><td class='k'>{r['w']}</td><td class='k'>{a}</td><td class='k'>{fmt(r['w'] * a / 4)}</td>"
                 f"<td class='k'>{b}</td><td class='k'>{fmt(r['w'] * b / 4)}</td></tr>" for r, a, b in zip(rs, s1, s2))
    ex += f"<tr class='tot'><td>Composite</td><td class='k'>100</td><td></td><td class='k'>{fmt(t1)}</td><td></td><td class='k'>{fmt(t2)}</td></tr>"
    h.append(f"<section id='rules'><div class='w'><h3>A4. Bucket rules</h3><div class='rules'><div class='box'><h3>Higher bucket after Phase 1: all four</h3><ol>{r1}</ol></div>"
             f"<div class='box'><h3>Higher bucket after Phase 2: all four</h3><ol>{r2}</ol></div></div>"
             f"<p>Everyone else is in the Lower bucket.</p><p class='note'><b>Review band.</b> {E(REVIEW_TXT)}</p>"
             f"<h3>A5. Worked example (T1, Phase 1)</h3><table class='ex'><tr><th>Criterion</th><th class='k'>Weight</th><th class='k'>Student 1 level</th>"
             f"<th class='k'>Points</th><th class='k'>Student 2 level</th><th class='k'>Points</th></tr>{ex}</table>"
             f"<p>Student 1 scores {fmt(t1)}, has a level 3 on the gate coding test and meets the other rules: <b>Higher bucket</b>. Student 2 scores more ({fmt(t2)}) "
             "but has a level 2 on the gate coding test, so misses one condition by one level: <b>review band</b>, and stays in the Lower bucket unless the track "
             "lead's review moves them up. A high composite does not hide a weak AI-off coding result.</p>"
             f"<h3>Tracks in Part B</h3><ul class='toc'>{toc}</ul></div></section>")
    after = "".join(f"<div class='box'><h3 style='color:{'#00804A' if 'Higher' in hd else '#B87D00'}'>{E(hd)}</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in items)}</ul></div>"
                    for hd, items in AFTER)
    fair = "".join(f"<tr><td class='n'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in FAIR)
    h.append(f"<section id='after'><div class='w'><h3>A6. After the evaluation</h3><div class='after'>{after}</div>"
             f"<h3>A7. Running it fairly</h3><table>{fair}</table></div></section>")
    for tr in tracks:
        t, info = tr["t"], tr["info"]
        tl, tc = cp.TIER[t["tier"]]
        ls = lanes(tr)
        p1 = table_html(rubric(tr, "p1"))
        p2 = table_html(rubric(tr, "p2"))
        lane_note = (f"<p class='lanenote'>Each student is scored on the shared rows and on the rows for their own lane ({E(', '.join(ls))}); each lane adds up to 100.</p>"
                     if len(ls) > 1 else "")
        nxt = lambda a, b: (f"<div class='next'><div style='border-color:#00804A;background:#EEF8F2'><b>Higher bucket, track stretch:</b> {E(info[a])}</div>"
                            f"<div style='border-color:#B87D00;background:#FFF8E6'><b>Lower bucket, improvement focus:</b> {E(info[b])}</div></div>")
        h.append(f"<section id='{t['code'].lower()}'><div class='w'><div class='thead' style='border-color:{tc}'><p class='eb' style='color:{tc}'>Part B · {E(tl)}</p>"
                 f"<h2>{t['code']} {E(t['name'])}</h2><div class='chips'><span class='chip'>{t['share']}% of the cohort</span>"
                 f"<span class='chip'>Higher bucket: composite {CUT}+ and the phase conditions</span></div></div>"
                 f"<h3>Phase 1 rubric · 170 hours</h3>{p1}{nxt('a1', 'b1')}"
                 f"<h3 class='p2h'>Phase 2 rubric · 120 hours</h3>{lane_note}{p2}"
                 f"<p class='capx'><b>What a level-4 capstone looks like in {t['code']}:</b> {E(info['c'])}</p>{nxt('a2', 'b2')}</div></section>")
    return ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>LPU technical training tracks: evaluation rubrics and performance buckets</title>"
            "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap'>"
            f"<style>{CSS}</style></head><body>{''.join(h)}</body></html>")


if __name__ == "__main__":
    tracks = load()
    check(tracks)
    open(MD_OUT, "w", encoding="utf-8").write(md(tracks))
    os.makedirs(os.path.dirname(HTML_OUT), exist_ok=True)
    open(HTML_OUT, "w", encoding="utf-8").write(page(tracks))
    n = sum(len(tr["rows"]) for tr in tracks)
    print(f"checks passed; {n} track criteria + shared rows; {MD_OUT}, {HTML_OUT}")
