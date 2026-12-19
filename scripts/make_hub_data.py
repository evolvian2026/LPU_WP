#!/usr/bin/env python3
"""Build the data files of the LPU Training Hub (hub/data/*.json) from the same sources as the PDFs.

  hub/data/catalog.json        tracks, shared modules, delivery and assessment rules, documents
  hub/data/tracks/T1.json ...  course plan, week-by-week pacing and the hour-by-hour daily plan
  hub/data/projects.json       both project sets (240 + 240)
  .github/ISSUE_TEMPLATE/*.yml the coordination desk's request forms (GitHub issue forms)

Dates are not stored: the app computes them from hub/config.json (start dates, working days,
holidays), the same rule the Excel lecture plan uses, so a holiday added there reflows every track.

Usage: python3 scripts/make_hub_data.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_course_plans as cp  # noqa: E402
import make_lecture_plan_xlsx as lx  # noqa: E402
import make_projects as mp  # noqa: E402
import make_rubrics as rb  # noqa: E402
import make_schedules as ms  # noqa: E402

OUT = os.path.join(cp.ROOT, "hub", "data")

DOCS = [
    ("LPU_Tracks_Proposed_vs_Finalised_TPO.pdf", "Proposed vs finalised tracks (TPO brief)", "tpo",
     "What LPU proposed, what was finalised and why, with recruiter evidence. Start here if you are new to the programme."),
    ("LPU_Leadership_Summary_Deck.pdf", "Leadership summary deck", "tpo", "The programme on a few slides for LPU leadership."),
    ("LPU_Track_Course_Plans.pdf", "Course plans, all 12 tracks", "content",
     "Every module broken into topics with hours, labs, assessments, outcomes and capstone options."),
    ("LPU_Track_Weekly_Schedules.pdf", "Week-by-week schedules", "content", "Teaching weeks of six 5-hour days (Phase 1: weeks 1–6, Phase 2: weeks 7–10), with milestones."),
    ("LPU_Daily_Lecture_Plans.xlsx", "Daily lecture plans (Excel)", "content",
     "Hour-by-hour plan per track with dates; change a start date or add a holiday in the Settings sheet and every date moves."),
    ("LPU_Track_Evaluation_Rubrics.pdf", "Evaluation rubrics and performance buckets", "content",
     "Phase 1 and Phase 2 rubrics for every track, and the rules that place each student in the Higher or Lower bucket after each phase."),
    ("LPU_Evaluation_Score_Sheets.xlsx", "Evaluation score sheets (Excel)", "content",
     "Enter each student's levels and attendance; the sheet works out the composite, the bucket, any review and the improvement-plan criteria."),
    ("LPU_Track_Project_Recommendations.pdf", "Projects, set 1 (foundation to capstone)", "projects",
     "20 projects per track with problem statements, guidelines and step-by-step instructions."),
    ("LPU_Track_Project_Recommendations_Set2.pdf", "Projects, set 2 (industry, intermediate to advanced)", "projects",
     "20 more projects per track, each with an industry and a measurable business value."),
    ("LPU_Training_Review_Combined.pdf", "Track review, feasibility and cloud addendum (combined)", "review",
     "The analysis behind the track structure: recruiter demand, 290-hour feasibility, Azure and AWS scope."),
    ("LPU_Track_Review.pdf", "Track review", "review", "Evaluation of the proposed tracks against placement and recruiter demand."),
    ("LPU_290h_Feasibility_Review.pdf", "290-hour feasibility review", "review", "Whether each track fits LPU's revised 170 + 120 hours at 5 hours a day, and what changed."),
    ("LPU_Cloud_Deployment_Addendum.pdf", "Cloud deployment addendum", "review", "Deployment-focused cloud scope on Azure or AWS."),
]


# ---------------------------------------------------------------- coordination desk: GitHub issue forms
# The hub reads issues back by the "type: ..." label and by the field labels below (the "### Label" headings
# GitHub writes into the issue body), so keep the labels in step with hub/app.js (REQ_TYPES, field names).
PRIVACY = ("This repository and its issues are public. Do not write student names, roll numbers, phone numbers, "
           "email addresses, passwords or access keys. Give batch names and counts only.")
REQ = [
    ("session-report", "Session report", "One report per batch per teaching day: delivered, changed or missed, and attendance numbers.",
     "[Session report] ", ["track", "lane", "batch", "date", "phase", "seq",
      ("dropdown", "status", "Delivery status", ["Delivered as planned", "Delivered with changes", "Partly delivered", "Not delivered"], True),
      ("input", "hours", "Hours delivered", "for example 5", True),
      ("input", "present", "Students present", "number only", True),
      ("input", "enrolled", "Students enrolled", "number only", True),
      ("textarea", "deviation", "Changes from the plan", "Topics skipped, added or moved, and how they will be recovered.", False),
      ("textarea", "issues", "Issues or support needed", "Room, lab, tools, student engagement…", False)]),
    ("schedule-change", "Schedule change", "Reschedule, cancel, add an extra session or change a slot.",
     "[Schedule change] ", ["track", "lane", "batch",
      ("dropdown", "change", "Change requested", ["Reschedule a session", "Cancel a session", "Extra or make-up session", "Change of time slot",
                                                 "Holiday or exam day (no class)", "Change of room"], True),
      ("input", "date", "Date affected", "YYYY-MM-DD; several dates separated by commas", True),
      ("input", "newdate", "Proposed new date", "YYYY-MM-DD, or n/a", False),
      ("textarea", "reason", "Reason and impact", "Why, and what moves as a result (milestones, assessments, drives).", True)]),
    ("trainer", "Trainer leave or substitution", "Planned or unplanned trainer absence, substitution or onboarding.",
     "[Trainer] ", ["track", "batch",
      ("dropdown", "kind", "Request", ["Planned leave", "Unplanned absence", "Substitute trainer needed", "New trainer onboarding", "Trainer feedback"], True),
      ("input", "date", "Dates", "YYYY-MM-DD; a range as YYYY-MM-DD to YYYY-MM-DD", True),
      ("input", "substitute", "Substitute proposed", "Name or 'needed'", False),
      ("textarea", "details", "Details", "Sessions affected and the handover plan.", True)]),
    ("lab-infra", "Labs, accounts and infrastructure", "Cloud accounts, developer instances, cyber range, AI tool seats, software, rooms.",
     "[Lab/infra] ", ["track", "batch",
      ("dropdown", "need", "What is needed", ["Cloud accounts (Azure / AWS)", "Salesforce / ServiceNow developer instances", "Cyber range / lab VMs",
                                             "AI tool accounts (Claude Code, Codex, Antigravity)", "Software or licences", "Lab room, projector or network",
                                             "Other"], True),
      ("input", "date", "Needed by", "YYYY-MM-DD", True),
      ("input", "count", "How many", "number of seats or accounts", False),
      ("textarea", "details", "Details", "Never post passwords, keys or invite links here; operations will share them privately.", True)]),
    ("escalation", "Escalation", "Attendance, performance, conduct, content, trainer quality or facilities: anything that needs a decision.",
     "[Escalation] ", ["track", "batch",
      ("dropdown", "category", "Category", ["Attendance", "Student performance", "Conduct", "Content or plan", "Trainer quality", "Facilities", "Other"], True),
      ("dropdown", "severity", "Severity", ["Low: inform", "Medium: needs action this week", "High: risk to delivery or a drive"], True),
      ("textarea", "details", "What happened and what is needed", "Facts, dates, the decision you need and by when. No student names or roll numbers.", True)]),
    ("placement", "Placement and drives (TPO)", "Drive dates, company tests, eligibility, and training alignment before a drive.",
     "[Placement] ", ["track",
      ("input", "company", "Company or drive", "Company name and role", True),
      ("input", "date", "Drive or test date", "YYYY-MM-DD", True),
      ("dropdown", "ask", "Request to the training team",
       ["For information only", "Mock test in the company pattern", "Adjust schedule around the drive", "Shortlist readiness review", "Other"], True),
      ("input", "students", "Students expected", "number only", False),
      ("textarea", "details", "Details", "Test pattern, eligibility, rounds, and any clash with training sessions.", False)]),
    ("announcement", "Announcement", "A notice for the notice board. Close the issue to archive it.",
     "", ["track",
      ("dropdown", "audience", "Audience", ["Everyone", "Trainers", "Operations", "TPO and LPU coordinators", "Students (via coordinators)"], True),
      ("input", "date", "Effective date", "YYYY-MM-DD", False),
      ("textarea", "message", "Message", "Markdown is supported.", True)]),
    ("query", "Question", "Anything else: content, process, tools.",
     "[Question] ", ["track", ("textarea", "details", "Question", "", True)]),
    ("evaluation", "Phase evaluation summary", "Bucket counts for one batch after the phase gate, the day-12 re-check in Phase 2 or the end of Phase 2. Counts only.",
     "[Evaluation] ", ["track", "lane", "batch",
      ("dropdown", "round", "Evaluation round", ["Phase 1 (phase gate)", "Day-12 re-check (Phase 2)", "Phase 2 (before the drives)"], True),
      ("input", "date", "Date", "YYYY-MM-DD: the day the results were final", True),
      ("input", "evaluated", "Students evaluated", "number only", True),
      ("input", "higher", "Higher bucket (A)", "number only", True),
      ("input", "lower", "Lower bucket (B)", "number only, including any review pending", True),
      ("input", "pending", "Review pending", "number only", False),
      ("input", "incomplete", "Incomplete", "number only: students missing a level or attendance", False),
      ("textarea", "weak", "Criteria most often at 1 or 2", "For example: Phase-gate coding test; Spring Boot API practical. Criteria only, never student names.", False),
      ("textarea", "support", "Support needed", "Clinics, extra labs, trainer time, re-test dates.", False)]),
]


def field(f, tracks):
    common = {
        "track": ("dropdown", "track", "Track", ["All tracks"] + [f"{t['code']} · {t['name']}" for t in tracks], True),
        "lane": ("dropdown", "lane", "Lane", ["Not applicable", "T5 Analyst lane", "T5 Engineer lane", "T6 Salesforce developer lane",
                                              "T6 ServiceNow lane"], False),
        "batch": ("input", "batch", "Batch", "Batch name or section code, for example T1-B2", True),
        "date": ("input", "date", "Date", "YYYY-MM-DD", True),
        "phase": ("dropdown", "phase", "Phase", ["Phase 1", "Phase 2"], True),
        "seq": ("input", "seq", "Day number", "Phase 1 day 1–34, or Phase 2 day 1–24 (shown on the hub's daily plan)", False),
    }
    kind, fid, label, extra, req = common[f] if isinstance(f, str) else f
    attrs = {"label": label}
    if kind == "dropdown":
        attrs["options"] = extra
    elif extra:
        attrs["placeholder" if kind == "input" else "description"] = extra
    return {"type": kind, "id": fid, "attributes": attrs, "validations": {"required": req}}


def forms(tracks):
    import yaml
    d = os.path.join(cp.ROOT, ".github", "ISSUE_TEMPLATE")
    os.makedirs(d, exist_ok=True)
    for i, (key, name, about, prefix, fields) in enumerate(REQ, 1):
        body = [{"type": "markdown", "attributes": {"value": f"**{about}**\n\n> {PRIVACY}"}}] + [field(f, tracks) for f in fields]
        form = {"name": name, "description": about, "title": prefix, "labels": [f"type: {key}"], "body": body}
        with open(os.path.join(d, f"{i}-{key}.yml"), "w", encoding="utf-8") as fh:
            yaml.safe_dump(form, fh, sort_keys=False, allow_unicode=True, width=200)
    with open(os.path.join(d, "config.yml"), "w", encoding="utf-8") as fh:
        yaml.safe_dump({"blank_issues_enabled": False, "contact_links": [
            {"name": "LPU Training Hub", "url": "https://evolvian2026.github.io/LPU_WP/",
             "about": "Tracks, plans, schedules, projects and the coordination desk."}]}, fh, sort_keys=False)


def compact_item(x):
    return [x["topic"], x["h"], x["kind"], x["module"], 1 if x.get("cont") else 0, x.get("ms") or ""]


def modules(mods):
    return [dict(name=m["name"], hours=m["hours"], kind=m["kind"], units=[[u, h] for u, h in m["units"]], lab=m["lab"],
                 shared=m["shared"]) for m in mods]


def track_summary(t):
    keep = ("code", "name", "tier", "share", "cloud", "roles", "recruiters", "entry", "cert", "tools", "ai3", "capstones",
            "assess", "outcomes", "note")
    s = {k: t[k] for k in keep if k in t}
    s["lanes"] = list(cp.lanes_of(t).keys()) if "lanes" in t else []
    return s


def main():
    os.makedirs(os.path.join(OUT, "tracks"), exist_ok=True)
    sched = {t["code"]: (p1, p2) for t, p1, p2 in ms.schedules()}

    catalog = dict(
        kinds={k: dict(label=v[0], color=v[1]) for k, v in cp.KIND.items()},
        tiers={str(k): dict(label=v[0], color=v[1]) for k, v in cp.TIER.items()},
        shared={k: dict(title=m["title"], hours=m["hours"], ref=m["ref"], note=m["note"],
                        groups=[dict(name=g[0], hours=g[1], units=[[u, h] for u, h in g[2]], practice=g[3]) for g in m["groups"]])
                for k, m in cp.SHARED.items()},
        intro=cp.INTRO, delivery=cp.DELIVERY, assess=cp.ASSESS,
        slots=dict(p1=lx.P1_SLOTS, p2=lx.P2_SLOTS),
        blocks=lx.BLOCK,
        tracks=[track_summary(t) for t in cp.T],
        docs=[dict(file=f, title=ti, group=g, about=a) for f, ti, g, a in DOCS],
    )
    catalog["evaluation"] = dict(
        intro=rb.INTRO, buckets=[[n, c, a] for n, c, a in rb.BUCKETS], scale=[list(x) for x in rb.SCALE],
        levels=[[k, n] for k, n in rb.LEVELS],
        groups=dict(p1=[[lb, w] for _, lb, w in rb.P1_GROUPS], p2=[[lb, w] for _, lb, w in rb.P2_GROUPS]),
        rules=dict(p1=rb.RULES1, p2=rb.RULES2), review=rb.REVIEW_TXT, after=[[h, items] for h, items in rb.AFTER],
        fair=[list(x) for x in rb.FAIR],
        settings=dict(cut=rb.CUT, review=rb.REVIEW, keymin=rb.KEY_MIN, att=rb.ATT_MIN, cap=rb.CAP_MIN, margin=rb.CAP_MARGIN))
    rubrics = {tr["t"]["code"]: tr for tr in rb.load()}
    KEYS = {"Phase-gate coding test (AI-off)", "Company-pattern online test (AI-off)"}

    def rubric_json(tr):
        ls = rb.lanes(tr)
        ph = {}
        for phase in ("p1", "p2"):
            ph[phase] = [dict(label=lb, w=w, rows=[dict(n=r["name"], w=r["w"], ev=r["ev"], lv=[r["lv"][k] for k, _ in rb.LEVELS],
                                                     lane=r["lane"] or "", shared=r.get("shared", False), key=r["name"] in KEYS)
                                                for r in rows]) for lb, w, rows in rb.rubric(tr, phase)]
        return dict(lanes=ls if len(ls) > 1 else [], capstone=tr["info"]["c"],
                    next=dict(p1=[tr["info"]["a1"], tr["info"]["b1"]], p2=[tr["info"]["a2"], tr["info"]["b2"]]), **ph)

    for t in cp.T:
        p1w, p2w = sched[t["code"]]
        rows = lx.build_rows(t)
        daily = [[r["phase"][-1], r["lane"], r["seq"], r["slot"], r["topic"], r["kind"], r["module"], r["part"],
                  lx.activity(r), r["ms"] or ""] for r in rows]
        data = dict(
            code=t["code"],
            plan=dict(p1=modules(t["p1"]), p2={ln: modules(m) for ln, m in cp.lanes_of(t).items()}),
            weekly=dict(p1=[dict(d=list(wk["days"]), x=[compact_item(x) for x in wk["items"]]) for wk in p1w],
                        p2={ln: [dict(d=list(wk["days"]), x=[compact_item(x) for x in wk["items"]]) for wk in w] for ln, w in p2w.items()}),
            daily=daily,
            rubric=rubric_json(rubrics[t["code"]]),
        )
        with open(os.path.join(OUT, "tracks", f"{t['code']}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    seen, sets = set(), []
    for key in ("1", "2"):
        cfg = mp.SETS[key]
        tracks = mp.load(cfg, seen)
        sets.append(dict(
            id=key, title=cfg["title"], intro=cfg["intro"], standards=cfg["standards"],
            rubric=[list(r) for r in cfg["rubric"]],
            tracks={t["code"]: dict(note=note, projects=[
                {k: p.get(k, "") for k in ("id", "title", "where", "level", "effort", "team", "ai", "i", "p", "v", "s", "g", "steps", "d", "x")}
                for p in ps]) for t, note, ps in tracks}))
    projects = dict(sets=sets, ai_rules=mp.AI_RULES, cloud_map=[list(r) for r in mp.CLOUD_MAP])

    forms(cp.T)
    catalog["requests"] = [dict(key=k, name=n, about=a, file=f"{i}-{k}.yml", prefix=pre) for i, (k, n, a, pre, _) in enumerate(REQ, 1)]
    with open(os.path.join(OUT, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(OUT, "projects.json"), "w", encoding="utf-8") as f:
        json.dump(projects, f, ensure_ascii=False, separators=(",", ":"))
    total = sum(os.path.getsize(os.path.join(dp, fn)) for dp, _, fns in os.walk(OUT) for fn in fns)
    print(f"hub data: {len(cp.T)} tracks, {sum(len(tr['projects']) for s in sets for tr in s['tracks'].values())} projects, "
          f"{total // 1024} KB in {OUT}")


if __name__ == "__main__":
    main()
