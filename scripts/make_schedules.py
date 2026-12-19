"""Generate week-by-week schedules for the 12 tracks from the course-plan data.

Reads the tracks and shared modules from scripts/make_course_plans.py, lays every
topic hour into teaching days of 5 class hours, six days a week (Phase 1: 34 days, about
6 weeks; Phase 2: 24 days, 4 weeks), groups the days into weeks, and writes
LPU_Track_Weekly_Schedules.md and site-schedules/index.html. The Excel lecture plan and the hub
use the same days. Stops if any day is not exactly 5 hours or any topic hour is left unscheduled.

Usage: python3 scripts/make_schedules.py   (then python3 scripts/build_pdfs.py)
"""
import html, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_course_plans as cp  # noqa: E402

ROOT = cp.ROOT
MD_OUT = os.path.join(ROOT, "LPU_Track_Weekly_Schedules.md")
HTML_OUT = os.path.join(ROOT, "site-schedules", "index.html")
KC = {k: v[1] for k, v in cp.KIND.items()}
E = html.escape

# ---------------------------------------------------------------- daily quotas per strand
HPD, DPW = 5, 6            # class hours per day, teaching days per week (Monday to Saturday)
P1_DAYS, P2_DAYS = 34, 24  # 34 x 5 = 170 h, 24 x 5 = 120 h
P1_WEEKS = -(-P1_DAYS // DPW)  # 6 (the last week has 4 days)
P2_WEEKS = -(-P2_DAYS // DPW)  # 4
RECHECK_DAY = 12           # Phase 2 day of the Lower-bucket re-check (end of Phase 2 week 2)


def p1_quotas(code):
    """Hours per strand for each Phase 1 day, in teaching order (core, track, ai). AI Literacy: 1 h a day on days 5-19."""
    days = []
    for d in range(1, P1_DAYS + 1):
        ai = 1 if 5 <= d <= 19 else 0
        if code == "T7":     # coding strand 105 · AI 15 · Linux / Git / Docker 50
            core = 4 if d in (20, 25, 30) else 3
        elif code == "T10":  # language + DSA 120 · AI 15 · CS fundamentals + SQL 35
            core = 3 if ai or d == 34 else 4
        else:                # Placement Core 60 · AI 15 · track foundation 95
            core = 1 if d >= 20 and d % 2 == 0 else 2
        days.append({"core": core, "track": HPD - core - ai, "ai": ai})
    return days


def p2_quotas(code):
    """Hours per strand for each Phase 2 day, in teaching order (spc, ai, cap, int)."""
    if code == "T10":  # specialisation 75 · AI 15 · capstone 15 · mocks 15
        return ([{"spc": 5}] * 13 + [{"spc": 4, "ai": 1}] + [{"spc": 3, "ai": 2}] * 2 + [{"ai": 2, "cap": 3}] * 5 + [{"int": 5}] * 3)
    # standard: specialisation (incl. cloud) 65 · AI 15 · capstone 25 · interview 15
    return ([{"spc": 5}] * 10 + [{"spc": 4, "ai": 1}] * 3 + [{"spc": 3, "ai": 2}] + [{"ai": 2, "cap": 3}] * 5 + [{"cap": 3, "int": 2}] * 2
            + [{"cap": 2, "int": 3}] * 2 + [{"int": 5}])


MILESTONE = {"cloud": "90-minute cloud deployment practical", "ai1": "AI Literacy lab check", "ai2": "AI module practical"}
CAP_MS = {"Problem, scope and design review": "Capstone design review", "Design review": "Capstone design review",
          "Build sprint 1": "Sprint 1 review", "Build sprint 2": "Sprint 2 review",
          "Documentation, AI review notes and demo": "Capstone demo and panel review", "Documentation and demo": "Capstone demo and panel review"}


def items(units, kind, module, ms=None, per_unit_ms=None):
    """Turn topic units into schedulable items; the module's milestone sits on its last unit."""
    out = []
    for i, (u, h) in enumerate(units):
        m = None
        if per_unit_ms and u in per_unit_ms:
            m = per_unit_ms[u]
        if i == len(units) - 1 and ms:
            m = ms
        out.append(dict(topic=u, h=h, kind=kind, module=module, ms=m))
    return out


def core_items(track):
    """Standard Placement Core, in teaching order: Git, Linux and OOP first; SQL in the middle; OS and networks last."""
    g = {x[0]: x[2] for x in cp.SHARED["core"]["groups"]}
    dsa, sql, cs = g["DSA in the track's language"], g["SQL and DBMS"], g["CS fundamentals, Git and Linux"]
    cs = dict(cs)
    first = ["Git and GitHub: branches, pull requests", "Linux command line", "OOP concepts recap"]
    last = ["OS essentials: processes, threads, memory, scheduling", "Networks: TCP/IP, DNS, HTTP"]
    order = [(u, cs[u]) for u in first] + dsa[:4] + sql + dsa[4:] + [(u, cs[u]) for u in last]
    assert sum(h for _, h in order) == cp.SHARED["core"]["hours"] and len(order) == len(dsa) + len(sql) + len(cs)
    name = track["p1"][0]["name"]  # e.g. "Placement Core (DSA in Java)"
    ms = {dsa[3][0]: "Proctored DSA test 1 (AI-off)", sql[-1][0]: "SQL test", order[-1][0]: "Placement Core complete: DSA test 2 (AI-off)"}
    return [dict(topic=u, h=h, kind="core", module=name, ms=ms.get(u)) for u, h in order]


def mod_items(m, track):
    if m["shared"]:
        key = {"ai": "ai1" if "Literacy" in m["name"] else "ai2", "cld": "cloud", "cap": "cap", "int": "int"}[m["kind"]]
        units = list(m["units"])
        if key == "ai2":
            units = [("Agent work on the track's own codebase" if u.startswith("Agent work") else u, h) for u, h in units]
        if key == "cap":
            return items(units, "cap", "Capstone", per_unit_ms=CAP_MS)
        if key == "int":
            return items(units, "int", "Interview readiness", ms="Mock interview round and certification practice exam")
        return items(units, m["kind"], m["name"], ms=MILESTONE[key])
    if m["kind"] == "cap":
        return items(m["units"], "cap", "Capstone", per_unit_ms=CAP_MS)
    if m["kind"] == "int":
        return items(m["units"], "int", "Mock interviews", ms="Final mock interview loop")
    ms = MILESTONE["cloud"] if m["kind"] == "cld" and m is last_cloud(track, m) else f"{m['name']}: module test and lab review"
    return items(m["units"], m["kind"], m["name"], ms=ms)


def last_cloud(track, m):
    for mods in [track["p1"]] + list(cp.lanes_of(track).values()):
        if m in mods:
            c = [x for x in mods if x["kind"] == "cld"]
            return c[-1] if c else None
    return None


def fill(queues, quotas, strand_kinds):
    """Pour each strand's items into days by its quota, splitting topics across days where needed."""
    q = {k: [dict(x, left=x["h"], done=0) for x in v] for k, v in queues.items()}
    days = []
    for dq in quotas:
        assert sum(dq.values()) == HPD, dq
        day = []
        for strand in strand_kinds:
            need = dq.get(strand, 0)
            while need:
                assert q[strand], f"strand {strand} ran out"
                it = q[strand][0]
                take = min(need, it["left"])
                part = dict(topic=it["topic"], h=take, kind=it["kind"], module=it["module"], cont=it["done"] > 0,
                            more=it["left"] - take > 0, ms=None, strand=strand)
                it["left"] -= take
                it["done"] += take
                need -= take
                if it["left"] == 0:
                    part["ms"] = it["ms"]
                    q[strand].pop(0)
                day.append(part)
        days.append(day)
    for k, v in q.items():
        assert not v, f"strand {k} has {sum(x['left'] for x in v)} h unscheduled"
    return days


def weeks_of(days, strand_kinds):
    """Group days into teaching weeks of DPW days; a topic taught on several days of one week becomes one entry."""
    weeks = []
    for i in range(0, len(days), DPW):
        merged = {}
        for day in days[i:i + DPW]:
            for x in day:
                key = (x["strand"], x["module"], x["topic"])
                if key in merged and x["h"]:
                    m = merged[key]
                    m["h"] += x["h"]
                    m["more"], m["ms"] = x["more"], x["ms"] or m["ms"]
                else:
                    merged[key if x["h"] else (id(x),)] = dict(x)
        order = {k: n for n, k in enumerate(strand_kinds)}
        wk = sorted(merged.values(), key=lambda x: (0, order[x["strand"]]) if x["h"] else (1, 0))
        weeks.append(dict(days=(i + 1, min(i + DPW, len(days))), items=wk))
    return weeks


def p1_strands(t):
    """Phase 1 strands in teaching order: core (Placement Core, or the deeper DSA block), ai, track."""
    mods = t["p1"]
    ai = mod_items(next(m for m in mods if m["kind"] == "ai"), t)
    if t["code"] == "T7":
        lang, dsa, sqlcs = (mod_items(m, t) for m in mods[:3])
        core = lang + dsa[:4] + sqlcs + dsa[4:]
        track = [x for m in mods[4:] for x in mod_items(m, t)]
    elif t["code"] == "T10":
        core = mod_items(mods[0], t) + mod_items(mods[1], t)
        track = mod_items(mods[2], t) + mod_items(mods[3], t)
    else:
        core = core_items(t)
        track = [x for m in mods if m["kind"] == "fnd" for x in mod_items(m, t)]
    return {"core": core, "ai": ai, "track": track}


def p2_strands(t, mods):
    """Phase 2 strands in teaching order: spc (specialisation and cloud), ai, cap, int."""
    spc_mods = [m for m in mods if m["kind"] in ("spc", "cld")]
    if t["code"] == "T7":  # advanced DSA and mock coding rounds move to the end of the stream, nearer the drives
        spc_mods = spc_mods[1:] + spc_mods[:1]
    return {"spc": [x for m in spc_mods for x in mod_items(m, t)],
            "ai": mod_items(next(m for m in mods if m["kind"] == "ai"), t),
            "cap": mod_items(next(m for m in mods if m["kind"] == "cap"), t),
            "int": mod_items(next(m for m in mods if m["kind"] == "int"), t)}


GATE = "Phase-gate assessment: AI-off coding test, SQL test, track test; Phase 1 performance buckets set"
RECHECK = "Lower-bucket re-check (Phase 2 day 12): criteria scored 1 or 2 re-assessed"
P2_END = "Phase 2 ends: Phase 2 performance buckets set; the final-year drive season starts"


def phase1_days(t):
    quotas = p1_quotas(t["code"])
    assert len(quotas) == P1_DAYS
    days = fill(p1_strands(t), quotas, ["core", "track", "ai"])
    days[-1].append(dict(topic="", h=0, kind="", module="", ms=GATE, strand=""))
    return days


def phase2_days(t, mods):
    quotas = p2_quotas(t["code"])
    assert len(quotas) == P2_DAYS
    days = fill(p2_strands(t, mods), quotas, ["spc", "ai", "cap", "int"])
    days[RECHECK_DAY - 1].append(dict(topic="", h=0, kind="", module="", ms=RECHECK, strand=""))
    days[-1].append(dict(topic="", h=0, kind="", module="", ms=P2_END, strand=""))
    return days


def phase1(t):
    return weeks_of(phase1_days(t), ["core", "track", "ai"])


def phase2(t, mods):
    return weeks_of(phase2_days(t, mods), ["spc", "ai", "cap", "int"])


def schedules():
    out = []
    for t in T_ORDER():
        p1 = phase1(t)
        p2 = {ln: phase2(t, mods) for ln, mods in cp.lanes_of(t).items()}
        # every topic hour of the plan is in the schedule
        planned = sum(m["hours"] for m in t["p1"])
        assert sum(x["h"] for w in p1 for x in w["items"]) == planned == HPD * P1_DAYS
        for ln, w2 in p2.items():
            assert sum(x["h"] for w in w2 for x in w["items"]) == HPD * P2_DAYS, (t["code"], ln)
        out.append((t, p1, p2))
    return out


def T_ORDER():
    return cp.T

# ---------------------------------------------------------------- rendering helpers
def wk_kinds(wk):
    k = {}
    for x in wk["items"]:
        if x["h"]:
            k[x["kind"]] = k.get(x["kind"], 0) + x["h"]
    return k


def label(x):
    return x["topic"] + (" (cont.)" if x["cont"] else "")


def module_heads(wk):
    """Group a week's items by module, keeping order."""
    groups = []
    for x in wk["items"]:
        if not x["h"]:
            continue
        if groups and groups[-1][0] == x["module"]:
            groups[-1][1].append(x)
        else:
            groups.append((x["module"], [x]))
    return groups


def ms_of(wk):
    return [x["ms"] for x in wk["items"] if x.get("ms")]


def days_label(wk):
    a, b = wk["days"]
    return f"Days {a}–{b}" if b > a else f"Day {a}"

# ---------------------------------------------------------------- Markdown
def md(data):
    o = ["# LPU Technical Training Tracks: Week-by-Week Schedules", "",
         "**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)  ", "**Date:** December 2026  ",
         "**Companion to:** *Detailed Course Plans* (same modules and topic hours, laid out by week).", "", "---", "",
         "## How the schedules are built", ""]
    o += [f"- {x}" for x in RULES] + ["", "---"]
    for t, p1, p2 in data:
        o += ["", f"## {t['code']} {t['name']}", "", f"*{cp.TIER[t['tier']][0]} · Cloud: {t['cloud']}*", ""]
        for title, weeks, start in [(f"Phase 1 (weeks 1–{P1_WEEKS}, {P1_DAYS} days, {HPD * P1_DAYS} h)", p1, 1)] + [
                (f"Phase 2{'' if ln == 'Phase 2' else ' · ' + ln} (weeks {P1_WEEKS + 1}–{P1_WEEKS + P2_WEEKS}, {P2_DAYS} days, {HPD * P2_DAYS} h)",
                 w, P1_WEEKS + 1) for ln, w in p2.items()]:
            o += [f"### {title}", "", "| Week | Days (phase) | Topics (hours) | Milestones |", "|---|---|---|---|"]
            for i, wk in enumerate(weeks):
                parts = []
                for mod, xs in module_heads(wk):
                    parts.append(f"**{mod}:** " + "; ".join(f"{label(x)} ({x['h']})" for x in xs))
                o.append(f"| {start + i} | {days_label(wk)} | {'<br>'.join(parts)} | {'; '.join(ms_of(wk)) or ''} |")
            o.append("")
        o.append("---")
    return "\n".join(o) + "\n"


RULES = [
    "**Pace:** LPU's revised hours: 5 class hours a day, six days a week (Monday to Saturday), so 30 h a week. Phase 1 is 34 teaching days "
    "(170 h, weeks 1–6; week 6 has four days) and Phase 2 is 24 teaching days (120 h, weeks 7–10). Week numbers count teaching weeks; holidays "
    "push the dates back, not the order. The Excel lecture plan gives the same days hour by hour, with dates.",
    "**Phase 1:** two strands run side by side every day: the Placement Core (1–2 h a day; 3–4 h of the deeper DSA block in T7 and T10) and the "
    "track foundation (2–4 h). AI Literacy takes one hour a day on days 5–19. Git and Linux come first, so every assignment can go through GitHub.",
    "**Phase gate:** end of week 6 (day 34): AI-off coding test, SQL test and track test. With the rest of Phase 1's assessments they place each "
    "student in a Higher or Lower performance bucket (see the evaluation rubrics). Lower-bucket students are re-checked on day 12 of Phase 2 "
    "(end of week 8); Phase 2 buckets are set at the end of week 10.",
    "**Phase 2:** specialisation and cloud on days 1–14 (weeks 7–9), AI-Assisted Engineering on days 11–19 (just before and into the capstone), "
    "the capstone on days 15–23 and interview readiness on days 20–24, ending as the drive season starts. T10 runs a longer specialisation "
    "(days 1–16), a 15 h capstone and three days of mock interviews.",
    "**Topics** that run on from the week before are marked *(cont.)*. The number after each topic is its class hours that week.",
    "**Every week:** an AI-off DSA contest while DSA is being taught, and about 1–2 hours of self-practice a day for coding-heavy blocks. "
    "Aptitude and soft skills run outside these hours.",
    "**Milestones** are placed in the week a module ends: module tests, the cloud deployment practical, the AI module practical, capstone reviews, "
    "mock interviews, the phase gate and the bucket re-check.",
]

# ---------------------------------------------------------------- HTML
CSS = """
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:Figtree,Arial,sans-serif;color:#14161B;background:#fff;font-size:14px;line-height:1.45}
.w{max-width:960px;margin:0 auto;padding:0 28px}
header{padding:40px 0 10px}
.stripe{display:flex;width:240px;height:8px;margin-bottom:22px}.stripe i{flex:1}
.eb{font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#0A5CFF;margin:0 0 6px}
h1{font-size:36px;line-height:1.1;margin:0 0 10px;font-weight:800}
h2{font-size:26px;margin:0 0 6px;font-weight:800;line-height:1.15}
h3{font-size:16px;margin:18px 0 6px;font-weight:800}
p{margin:0 0 8px}.lede{font-size:16px;color:#4A5160}.small{font-size:12px;color:#6B7280}
section{padding:20px 0}
ul.rules{margin:6px 0;padding-left:18px}ul.rules li{margin:4px 0;font-size:13.5px}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:11.5px;color:#4A5160;margin:6px 0}
.kd{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:5px;vertical-align:0}
.thead{border-left:8px solid;padding:4px 0 4px 14px;margin-bottom:8px}
.strip{display:flex;gap:2px;align-items:flex-end;height:64px;margin:8px 0 2px}
.strip .c{flex:1;display:flex;flex-direction:column-reverse;height:100%;gap:1px}
.strip .c div{width:100%}
.strip .gap{flex:.6}
.wkn{display:flex;gap:2px;font-size:9px;color:#80858F}.wkn span{flex:1;text-align:center}.wkn .gap{flex:.6}
.phs{display:flex;gap:2px;font-size:11px;font-weight:800;margin-top:2px}.phs span{border-top:3px solid #14161B;padding-top:2px}
table{width:100%;border-collapse:collapse;margin:4px 0 8px}
th{font-size:11px;text-transform:uppercase;letter-spacing:.7px;color:#6B7280;text-align:left;padding:5px 8px;border-bottom:2px solid #14161B}
td{padding:6px 8px;border-bottom:1px solid #E6E4DC;vertical-align:top;font-size:12.5px}
td.wk{font-weight:800;font-size:15px;width:64px;text-align:center}
td.wk .dl{font-size:10px;font-weight:600;color:#6B7280;margin-top:2px;white-space:nowrap}
td.mb{width:62px}
.mini{display:flex;height:12px;border-radius:3px;overflow:hidden;gap:1px;margin-top:4px}
td.ms{width:25%;color:#14161B;font-size:12px}
td.ms div{border-left:3px solid #F2A900;padding-left:6px;margin:2px 0}
.mg{margin:2px 0}.mg .mn{font-weight:700}
.mg .tp{color:#4A5160}.mg .tp b{color:#14161B;font-weight:700}
tr{break-inside:avoid}
"""


def strip(p1, p2):
    lane = list(p2.values())[0]
    cols = ""
    full = HPD * DPW
    for i, wk in enumerate(p1 + lane):
        if i == P1_WEEKS:
            cols += "<div class='gap'></div>"
        k = wk_kinds(wk)
        order = list(dict.fromkeys(x["kind"] for x in wk["items"] if x["h"]))
        cols += "<div class='c'>" + "".join(f"<div style='height:{k[x] * 100 / full:.1f}%;background:{KC[x]}'></div>" for x in order) + "</div>"
    n = P1_WEEKS + P2_WEEKS
    nums = "".join(("<span class='gap'></span>" if i == P1_WEEKS else "") + f"<span>{i + 1}</span>" for i in range(n))
    return (f"<div class='strip'>{cols}</div><div class='wkn'>{nums}</div>"
            f"<div class='phs'><span style='flex:{P1_WEEKS}'>Phase 1 · weeks 1–{P1_WEEKS} · 170 h</span><span style='flex:.6;border:0'></span>"
            f"<span style='flex:{P2_WEEKS}'>Phase 2 · weeks {P1_WEEKS + 1}–{n} · 120 h</span></div>")


def week_table(weeks, start, title):
    rows = ""
    for i, wk in enumerate(weeks):
        k = wk_kinds(wk)
        order = list(dict.fromkeys(x["kind"] for x in wk["items"] if x["h"]))
        mini = "".join(f"<div style='flex:{k[x]};background:{KC[x]}'></div>" for x in order)
        body = ""
        for mod, xs in module_heads(wk):
            dot = f"<span class='kd' style='background:{KC[xs[0]['kind']]}'></span>"
            tps = "; ".join(f"{E(label(x))} <b>{x['h']}</b>" for x in xs)
            body += f"<div class='mg'>{dot}<span class='mn'>{E(mod)}:</span> <span class='tp'>{tps}</span></div>"
        ms = "".join(f"<div>{E(m)}</div>" for m in ms_of(wk))
        rows += (f"<tr><td class='wk'>{start + i}<div class='dl'>{E(days_label(wk))}</div></td><td class='mb'><div class='small'>{sum(k.values())} h</div>"
                 f"<div class='mini'>{mini}</div></td><td>{body}</td><td class='ms'>{ms}</td></tr>")
    return (f"<h3>{E(title)}</h3><table><thead><tr><th>Week</th><th>Hours</th><th>Topics (hours this week)</th><th>Milestones</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>")


def page(data):
    legend = "".join(f"<span><i class='kd' style='background:{c}'></i>{E(l)}</span>" for l, c in cp.KIND.values())
    toc = "".join(f"<li><b>{t['code']}</b> {E(t['name'])}</li>" for t, _, _ in data)
    h = ["<header><div class='w'><div class='stripe'><i style='background:#D42A1E'></i><i style='background:#0A5CFF'></i>"
         "<i style='background:#B87D00'></i><i style='background:#6A35E8'></i></div>"
         "<p class='eb'>Hitbullseye × Lovely Professional University</p><h1>Technical training tracks: week-by-week schedules</h1>"
         "<p class='lede'>All 12 tracks laid out week by week at LPU's revised hours: 5 hours a day, six days a week. Phase 1: 170 h in weeks 1–6 "
         "(34 days); Phase 2: 120 h in weeks 7–10 (24 days) · December 2026. "
         "Companion to the Detailed Course Plans.</p></div></header>",
         f"<section id='rules'><div class='w'><h2>How the schedules are built</h2><ul class='rules'>{''.join(f'<li>{x}</li>'.replace('**', '').replace('*', '') for x in RULES)}</ul>"
         f"<p class='small'>Block colours used in the week strips and tables:</p><div class='legend'>{legend}</div>"
         f"<h3>Tracks</h3><ul class='rules' style='columns:2'>{toc}</ul></div></section>"]
    for t, p1, p2 in data:
        tl, tc = cp.TIER[t["tier"]]
        tables = week_table(p1, 1, f"Phase 1 · weeks 1–{P1_WEEKS} · {P1_DAYS} days · 170 hours")
        for ln, w in p2.items():
            tables += week_table(w, P1_WEEKS + 1, f"Phase 2{'' if ln == 'Phase 2' else ' · ' + ln} · weeks {P1_WEEKS + 1}–{P1_WEEKS + P2_WEEKS} · {P2_DAYS} days · 120 hours")
        lanes = "" if len(p2) == 1 else f"<p class='small'>The strip shows the {E(list(p2)[0])}. Each Phase 2 lane has its own table below.</p>"
        h.append(f"<section id='{t['code'].lower()}'><div class='w'><div class='thead' style='border-color:{tc}'><p class='eb' style='color:{tc}'>{E(tl)}</p>"
                 f"<h2>{t['code']} {E(t['name'])}</h2><p class='small'>Cloud: {E(t['cloud'])} · Certification: {E(t['cert'])}</p></div>"
                 f"{strip(p1, p2)}<div class='legend'>{legend}</div>{lanes}{tables}</div></section>")
    return ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>LPU technical training tracks: week-by-week schedules</title>"
            "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap'>"
            f"<style>{CSS}</style></head><body>{''.join(h)}</body></html>")


if __name__ == "__main__":
    cp.check()
    data = schedules()
    open(MD_OUT, "w", encoding="utf-8").write(md(data))
    os.makedirs(os.path.dirname(HTML_OUT), exist_ok=True)
    open(HTML_OUT, "w", encoding="utf-8").write(page(data))
    print("checks passed;", MD_OUT, HTML_OUT)
