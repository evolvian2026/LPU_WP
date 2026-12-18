"""Build LPU_Daily_Lecture_Plans.xlsx: an hour-by-hour lecture plan for each of the 12 tracks.

Calendar (as specified by Hitbullseye for this delivery):
  Phase 1: 5 hours a day, 6 days a week (Mon-Sat), 40 teaching days = 200 h, from 6 Jan 2026.
  Phase 2: 10 hours a week for 14 weeks = 140 h, from 22 Jan 2026, run as 2 hours a day, Mon-Fri.

Topic order and hours come from the course plans (scripts/make_course_plans.py) through the same
strands as the weekly schedules (scripts/make_schedules.py). Dates are Excel formulas driven by the
Settings sheet, so changing a start date or adding a holiday reflows every track.

Usage: python3 scripts/make_lecture_plan_xlsx.py   (then recalculate with LibreOffice before sharing)
"""
import datetime as dt
import os
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_course_plans as cp  # noqa: E402
import make_schedules as ms  # noqa: E402

OUT = os.path.join(cp.ROOT, "LPU_Daily_Lecture_Plans.xlsx")

P1_START, P1_DAYS, P1_HPD = dt.date(2026, 1, 6), 40, 5
P2_START, P2_SESSIONS, P2_HPS = dt.date(2026, 1, 22), 70, 2
P1_SLOTS = ["09:00–10:00", "10:00–11:00", "11:15–12:15", "12:15–13:15", "14:00–15:00"]
P2_SLOTS = ["15:30–16:30", "16:30–17:30"]
HOLIDAY_ROWS = 20

SHEET = {"T1": "T1 Java", "T2": "T2 .NET", "T3": "T3 JavaScript", "T4": "T4 SDET", "T5": "T5 Data", "T6": "T6 Enterprise Platforms",
         "T7": "T7 DSA DevOps Cloud", "T8": "T8 Cybersecurity", "T9": "T9 Python & AI", "T10": "T10 Product Eng", "T11": "T11 GenAI", "T12": "T12 FDE"}
BLOCK = {"core": "Placement Core", "ai": "AI module", "fnd": "Track foundation", "spc": "Specialisation", "cld": "Cloud",
         "cap": "Capstone", "int": "Interview & certification"}
TINT = {"core": "D9DADC", "ai": "E4DAFB", "fnd": "D6E4FF", "spc": "EAF0FF", "cld": "D3EEEE", "cap": "D3EDE0", "int": "ECEDEF"}

# ---------------------------------------------------------------- daily quotas
def p1_days(code):
    """Hours per strand for each of the 40 Phase 1 days, in slot order (core, track, ai). Sums: see checks."""
    days = []
    for d in range(1, P1_DAYS + 1):
        ai = 1 if 5 <= d <= 19 else 0  # AI Literacy: one hour a day on days 5-19
        if code == "T7":    # coding strand 120 · Linux/Git/Docker 65 · AI 15
            q = {"core": 3, "track": 2 - ai, "ai": ai}
        elif code == "T10":  # language + DSA 140 · CS fundamentals + SQL 45 · AI 15
            dsa = 3 if ai or d >= 36 else 4
            q = {"core": dsa, "track": 5 - dsa - ai, "ai": ai}
        else:                # Placement Core 70 · track foundation 115 · AI 15
            core = 1 if 5 <= d <= 14 else 2
            q = {"core": core, "track": 5 - core - ai, "ai": ai}
        days.append(q)
    return days


def p2_sessions(code):
    """Split the weekly Phase 2 quotas (10 h a week) into five 2-hour sessions, strands in teaching order."""
    weeks = ms.P2_T10 if code == "T10" else ms.P2_STD
    out = []
    for wq in weeks:
        hours = [k for k in ["spc", "ai", "cap", "int"] for _ in range(wq.get(k, 0))]
        assert len(hours) == 10
        out += [hours[i:i + 2] for i in range(0, 10, 2)]
    return out

# ---------------------------------------------------------------- hour expansion
def hours_of(items):
    """One entry per class hour: topic, part 'i of n', milestone on the topic's last hour."""
    out = []
    for it in items:
        for i in range(1, it["h"] + 1):
            out.append(dict(topic=it["topic"], kind=it["kind"], module=it["module"], part=f"{i} of {it['h']}",
                            i=i, n=it["h"], ms=it["ms"] if i == it["h"] else None))
    return out


def activity(x):
    k, i, n, t = x["kind"], x["i"], x["n"], x["topic"]
    if k == "core":
        if any(w in t for w in ("SQL", "SELECT", "Joins", "Window", "Relational", "Transactions", "Schema", "Queries", "Subqueries", "Indexes")):
            return "Concept + SQL lab"
        if any(w in t for w in ("Git", "Linux", "OOP", "OS", "Networks", "DBMS", "Syntax", "Functions", "Exceptions", "Interview Q&A")):
            return "Lecture + demo"
        return "Practice set (AI-off)" if n > 1 and i == n else "Concept + live problem solving (AI-off)"
    if k == "ai":
        return "Assessment" if t.startswith("Practical") else "Hands-on AI lab"
    if k == "cld":
        return "Cloud lab"
    if k == "cap":
        return "Capstone studio (team work)"
    if k == "int":
        return "Mock test / interview practice"
    if n == 1:
        return "Lecture + lab"
    return "Lecture + demo" if i == 1 else ("Lab / exercise" if i == n else "Lecture + guided lab")


def build_rows(t):
    """All rows of a track: Phase 1 (40 days x 5 h), then Phase 2 per lane (70 sessions x 2 h)."""
    rows = []
    st = ms.p1_strands(t)
    q = {k: hours_of(v) for k, v in st.items()}
    hour = 0
    for d, dq in enumerate(p1_days(t["code"]), 1):
        slot = 0
        for strand in ["core", "track", "ai"]:
            for _ in range(dq[strand]):
                x = q[strand].pop(0)
                slot += 1
                hour += 1
                rows.append(dict(x, phase="Phase 1", lane="All" if "lanes" in t else "—", seq=d, slot=slot, hour=hour))
        assert slot == P1_HPD, (t["code"], d, slot)
    assert all(not v for v in q.values()) and hour == 200, (t["code"], {k: len(v) for k, v in q.items()})
    rows[-1]["ms"] = "; ".join(filter(None, [rows[-1]["ms"], ms.GATE]))
    for ln, mods in cp.lanes_of(t).items():
        q = {k: hours_of(v) for k, v in ms.p2_strands(t, mods).items()}
        hour = 0
        for s, kinds in enumerate(p2_sessions(t["code"]), 1):
            for slot, k in enumerate(kinds, 1):
                x = q[k].pop(0)
                hour += 1
                rows.append(dict(x, phase="Phase 2", lane=ln if "lanes" in t else "—", seq=s, slot=slot, hour=hour))
        assert all(not v for v in q.values()) and hour == 140, (t["code"], ln)
        r60 = next(r for r in rows if r["phase"] == "Phase 2" and r["lane"] == (ln if "lanes" in t else "—") and r["hour"] == 60)
        r60["ms"] = "; ".join(filter(None, [r60["ms"], ms.RECHECK]))
        rows[-1]["ms"] = "; ".join(filter(None, [rows[-1]["ms"], ms.P2_END]))
    return rows

# ---------------------------------------------------------------- styles
ARIAL = "Arial"
F = lambda **k: Font(name=ARIAL, size=k.pop("size", 10), **k)  # noqa: E731
HEAD_FILL = PatternFill("solid", fgColor="14161B")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
BLUE = "0000FF"
GREEN = "008000"
THIN = Side(style="thin", color="D9D9D9")
DAYTOP = Side(style="medium", color="7F7F7F")
WRAP = Alignment(wrap_text=True, vertical="top")
TOP = Alignment(vertical="top")


def head(ws, row, labels, widths=None):
    for c, lab in enumerate(labels, 1):
        cell = ws.cell(row=row, column=c, value=lab)
        cell.font = F(bold=True, color="FFFFFF")
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for c, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(c)].width = w


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = F(bold=True, size=14)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = F(size=10, color="4A5160")

# ---------------------------------------------------------------- sheets
def settings_sheet(wb):
    ws = wb.create_sheet("Settings")
    title(ws, "Settings: calendar inputs", "Yellow cells with blue text are inputs. Every date in the workbook is calculated from them.")
    rows = [
        (4, "Phase 1 start date", P1_START, "dd-mmm-yyyy", "As specified: 6 Jan 2026. Change the year here if the plan is for 2027."),
        (5, "Phase 1 working-day pattern", "0000001", "@", "Seven digits, Monday to Sunday; 1 = no class. 0000001 = Monday to Saturday."),
        (6, "Phase 1 hours per day", P1_HPD, "0", "Fixed by the plan (5 one-hour lectures). Changing it does not re-slot the topics."),
        (7, "Phase 1 teaching days", P1_DAYS, "0", "Fixed by the plan: 40 days x 5 h = 200 h."),
        (9, "Phase 2 start date", P2_START, "dd-mmm-yyyy", "As specified: 22 Jan 2026."),
        (10, "Phase 2 working-day pattern", "0000011", "@", "0000011 = Monday to Friday."),
        (11, "Phase 2 hours per session", P2_HPS, "0", "Fixed by the plan: 2 h a day, 5 days a week = 10 h a week."),
        (12, "Phase 2 sessions", P2_SESSIONS, "0", "Fixed by the plan: 70 sessions x 2 h = 140 h over 14 weeks."),
    ]
    for r, lab, val, fmt, note in rows:
        ws.cell(row=r, column=1, value=lab).font = F(bold=True)
        c = ws.cell(row=r, column=2, value=val)
        c.number_format = fmt
        editable = r in (4, 5, 9, 10)
        c.font = F(color=BLUE if editable else "000000")
        if editable:
            c.fill = INPUT_FILL
        ws.cell(row=r, column=3, value=note).font = F(color="4A5160")
    ws["A14"], ws["B14"], ws["C14"] = "Phase 1 ends", "=Calendar!B44", "Calculated: day 40 of Phase 1."
    ws["A15"], ws["B15"], ws["C15"] = "Phase 2 ends", "=Calendar!G74", "Calculated: session 70 of Phase 2."
    for r in (14, 15):
        ws.cell(row=r, column=1).font = F(bold=True)
        ws.cell(row=r, column=2).number_format = "ddd dd-mmm-yyyy"
        ws.cell(row=r, column=2).font = F(color=GREEN)
        ws.cell(row=r, column=3).font = F(color="4A5160")

    ws["E3"] = "Lecture times"
    ws["E3"].font = F(bold=True, size=11)
    head(ws, 4, [None] * 4 + ["Phase", "Slot", "Time"])
    for c in range(1, 5):
        ws.cell(row=4, column=c).fill = PatternFill(fill_type=None)
    r = 5
    for ph, slots in [("Phase 1", P1_SLOTS), ("Phase 2", P2_SLOTS)]:
        for i, tm in enumerate(slots, 1):
            ws.cell(row=r, column=5, value=ph).font = F()
            ws.cell(row=r, column=6, value=i).font = F()
            c = ws.cell(row=r, column=7, value=tm)
            c.font, c.fill = F(color=BLUE), INPUT_FILL
            r += 1
    ws["E13"] = "Times are suggestions (Phase 2 in the late afternoon so it can run alongside Phase 1). Edit freely."
    ws["E13"].font = F(color="4A5160", italic=True)

    ws["A18"] = "Holidays (no class on these dates)"
    ws["A18"].font = F(bold=True, size=11)
    ws["A19"], ws["B19"] = "#", "Date"
    for c in ("A19", "B19"):
        ws[c].font = F(bold=True)
    for i in range(HOLIDAY_ROWS):
        ws.cell(row=20 + i, column=1, value=i + 1).font = F(color="4A5160")
        c = ws.cell(row=20 + i, column=2)
        c.fill, c.font, c.number_format = INPUT_FILL, F(color=BLUE), "dd-mmm-yyyy"
    ws["C20"] = ("Empty by default, so Phase 1 ends on 20 Feb as specified. Add Republic Day (26 Jan) and any LPU holidays or exam days here: "
                 "each later class moves to the next working day and the end dates above update.")
    ws["C20"].font = F(color="B87D00")
    ws["C20"].alignment = WRAP
    ws.merge_cells("C20:G24")
    for col, w in zip("ABCDEFG", [30, 16, 60, 2, 10, 6, 14]):
        ws.column_dimensions[col].width = w
    return ws


HOL = "Settings!$B$20:$B$39"
AHEAD = "{" + ",".join(str(i) for i in range(1, 15)) + "}"


def next_day(prev, pattern):
    """First date after `prev` that is a working day in `pattern` (Mon..Sun, 1 = off) and not a holiday.
    Classic functions only (no WORKDAY.INTL), so it evaluates the same in Excel and LibreOffice."""
    return (f"={prev}+MATCH(0,INDEX((MID({pattern},WEEKDAY({prev}+{AHEAD},2),1)=\"1\")"
            f"+COUNTIF({HOL},{prev}+{AHEAD}),0),0)")


def calendar_sheet(wb):
    ws = wb.create_sheet("Calendar")
    title(ws, "Calendar: teaching days", "Calculated from Settings. Track sheets look their dates up here.")
    ws["A3"], ws["F3"] = "Phase 1 · 40 days · 5 h a day", "Phase 2 · 70 sessions · 2 h a day"
    ws["A3"].font = ws["F3"].font = F(bold=True, size=11)
    head(ws, 4, ["Day", "Date", "Week", "Hours", None, "Session", "Date", "Week", "Hours"], [8, 18, 8, 8, 3, 9, 18, 8, 8])
    ws.cell(row=4, column=5).fill = PatternFill(fill_type=None)
    for d in range(1, P1_DAYS + 1):
        r = 4 + d
        ws.cell(row=r, column=1, value=d)
        prev = "(Settings!$B$4-1)" if d == 1 else f"B{r - 1}"
        ws.cell(row=r, column=2, value=next_day(prev, "Settings!$B$5")).number_format = "ddd dd-mmm-yyyy"
        ws.cell(row=r, column=3, value=f"=INT((B{r}-(Settings!$B$4-WEEKDAY(Settings!$B$4,2)+1))/7)+1")
        ws.cell(row=r, column=4, value="=Settings!$B$6")
        for c in range(1, 5):
            ws.cell(row=r, column=c).font = F()
    for s in range(1, P2_SESSIONS + 1):
        r = 4 + s
        ws.cell(row=r, column=6, value=s)
        prev = "(Settings!$B$9-1)" if s == 1 else f"G{r - 1}"
        ws.cell(row=r, column=7, value=next_day(prev, "Settings!$B$10")).number_format = "ddd dd-mmm-yyyy"
        ws.cell(row=r, column=8, value=f"=INT((G{r}-Settings!$B$9)/7)+1")
        ws.cell(row=r, column=9, value="=Settings!$B$11")
        for c in range(6, 10):
            ws.cell(row=r, column=c).font = F()
    ws["A46"], ws["D46"] = "Total", "=SUM(D5:D44)"
    ws["F76"], ws["I76"] = "Total", "=SUM(I5:I74)"
    for c in ("A46", "D46", "F76", "I76"):
        ws[c].font = F(bold=True)
    ws.freeze_panes = "A5"
    return ws


def row_height(texts, widths=None):
    """Excel does not always re-fit wrapped rows in a generated file, so estimate the height from the text."""
    import math
    widths = widths or {c + 1: w for c, w in enumerate(WIDTHS)}
    lines = max(max(1, math.ceil(len(str(v)) / (widths[c] * 1.15))) for c, v in texts.items())
    return 13.5 * lines + 3


COLS = ["Phase", "Lane", "Week", "Day / session", "Date", "Slot", "Time", "Hour #", "Hours", "Block", "Module", "Topic", "Lecture",
        "Activity", "Milestone / assessment", "Trainer", "Status", "Remarks"]
WIDTHS = [9, 16, 7, 9, 17, 6, 13, 7, 6, 17, 30, 52, 8, 26, 34, 14, 11, 24]
FIRST = 6  # first data row


def track_sheet(wb, t):
    ws = wb.create_sheet(SHEET[t["code"]])
    tl = cp.TIER[t["tier"]][0]
    title(ws, f"{t['code']} {t['name']}: daily lecture plan",
          f"{tl} · Cloud: {t['cloud']} · Certification: {t['cert']}")
    ws["A3"] = ("Phase 1: 40 days x 5 lectures (Mon–Sat). Phase 2: 70 sessions x 2 lectures (Mon–Fri)."
                + (" Phase 2 has one block per lane; filter the Lane column." if "lanes" in t else "")
                + " Dates come from the Calendar sheet. Trainer, Status and Remarks (yellow) are for the delivery team to fill in.")
    ws["A3"].font = F(color="4A5160", italic=True)
    head(ws, FIRST - 1, COLS, WIDTHS)
    for c in (16, 17, 18):
        ws.cell(row=FIRST - 1, column=c).fill = PatternFill("solid", fgColor="B87D00")
    ws.row_dimensions[FIRST - 1].height = 28
    rows = build_rows(t)
    r = FIRST
    prev_key = None
    for x in rows:
        p1 = x["phase"] == "Phase 1"
        cal_date = f"INDEX(Calendar!$B$5:$B$44,D{r})" if p1 else f"INDEX(Calendar!$G$5:$G$74,D{r})"
        cal_week = f"INDEX(Calendar!$C$5:$C$44,D{r})" if p1 else f"INDEX(Calendar!$H$5:$H$74,D{r})"
        slot_off = 0 if p1 else len(P1_SLOTS)
        vals = [x["phase"], x["lane"], f"={cal_week}", x["seq"], f"={cal_date}", x["slot"], f"=INDEX(Settings!$G$5:$G$11,{slot_off}+F{r})",
                x["hour"], 1, BLOCK[x["kind"]], x["module"], x["topic"], x["part"], activity(x), x["ms"] or None, None, None, None]
        key = (x["phase"], x["lane"], x["seq"])
        newday = key != prev_key
        prev_key = key
        for c, v in enumerate(vals, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font = F(color=GREEN if c in (3, 5, 7) else "000000", bold=(c == 15))
            cell.alignment = WRAP if c in (11, 12, 14, 15, 18) else TOP
            cell.border = Border(bottom=THIN, top=DAYTOP if newday else None)
        ws.cell(row=r, column=5).number_format = "ddd dd-mmm-yyyy"
        ws.cell(row=r, column=10).fill = PatternFill("solid", fgColor=TINT[x["kind"]])
        for c in (16, 17, 18):
            ws.cell(row=r, column=c).fill = INPUT_FILL
        if x["ms"]:
            ws.cell(row=r, column=15).fill = PatternFill("solid", fgColor="FDEBC8")
        ws.row_dimensions[r].height = row_height({11: x["module"], 12: x["topic"], 14: activity(x), 15: x["ms"] or ""})
        r += 1
    last = r - 1
    dv = DataValidation(type="list", formula1='"Planned,Delivered,Rescheduled,Cancelled"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"Q{FIRST}:Q{last}")
    ws.auto_filter.ref = f"A{FIRST - 1}:R{last}"
    ws.freeze_panes = ws.cell(row=FIRST, column=6)
    ws.cell(row=FIRST - 1, column=9).comment = Comment("Each row is one 1-hour lecture.", "Hitbullseye")
    return ws, last


def overview_sheet(wb, tracks):
    ws = wb["Overview"]
    title(ws, "Overview: hours check by track", "Every figure is a formula over the track sheets. Each track must show 200 + 140 = 340 and 30 h of AI.")
    ws["A4"], ws["B4"], ws["C4"] = "Phase 1", "=Settings!B4", "=Settings!B14"
    ws["A5"], ws["B5"], ws["C5"] = "Phase 2", "=Settings!B9", "=Settings!B15"
    for c in ("B4", "C4", "B5", "C5"):
        ws[c].number_format = 'ddd dd-mmm-yyyy' if c[0] == "B" else '"to "ddd dd-mmm-yyyy'
        ws[c].font = F(color=GREEN)
    for c in ("A4", "A5"):
        ws[c].font = F(bold=True)
    blocks = ["core", "ai", "fnd", "spc", "cld", "cap", "int"]
    head(ws, 7, ["Track", "Sheet", "Lane", "Phase 1 h", "Phase 2 h"] + [BLOCK[b] for b in blocks] + ["Total h", "Check"],
         [58, 22, 24, 10, 10, 12, 10, 12, 13, 8, 10, 14, 9, 9])
    ws.row_dimensions[7].height = 30
    r = 8
    for t, last in tracks:
        sn = SHEET[t["code"]]
        rng = lambda col: f"'{sn}'!${col}${FIRST}:${col}${last}"  # noqa: E731
        for ln in cp.lanes_of(t):
            lane = ln if "lanes" in t else "—"
            p1lane = "All" if "lanes" in t else "—"
            ws.cell(row=r, column=1, value=f"{t['code']} {t['name']}")
            ws.cell(row=r, column=2, value=sn)
            ws.cell(row=r, column=3, value=lane if "lanes" in t else "—")
            ws.cell(row=r, column=4, value=f'=SUMIFS({rng("I")},{rng("A")},"Phase 1")')
            ws.cell(row=r, column=5, value=f'=SUMIFS({rng("I")},{rng("A")},"Phase 2",{rng("B")},"{lane}")')
            for i, b in enumerate(blocks):
                ws.cell(row=r, column=6 + i, value=(f'=SUMIFS({rng("I")},{rng("J")},"{BLOCK[b]}",{rng("B")},"{p1lane}")'
                                                    + (f'+SUMIFS({rng("I")},{rng("J")},"{BLOCK[b]}",{rng("B")},"{lane}")' if "lanes" in t else "")))
            ws.cell(row=r, column=13, value=f"=SUM(F{r}:L{r})")
            ws.cell(row=r, column=14, value=f'=IF(AND(D{r}=200,E{r}=140,M{r}=340,G{r}=30),"OK","Check")')
            for c in range(1, 15):
                ws.cell(row=r, column=c).font = F(bold=(c in (13, 14)))
                ws.cell(row=r, column=c).border = Border(bottom=THIN)
            r += 1
    ws.cell(row=r + 1, column=1, value="Hours count one per lecture row. Placement Core covers the deeper DSA blocks of T7 and T10.").font = F(color="4A5160", italic=True)
    ws.freeze_panes = "A8"


def readme_sheet(wb):
    ws = wb["Read me"]
    title(ws, "LPU technical training tracks: daily lecture plans", "Hitbullseye for Lovely Professional University · December 2026")
    lines = [
        ("What this is", "An hour-by-hour lecture plan for each of the 12 finalised tracks: every lecture has a date, time, module, topic, activity "
                         "and any test that falls due. The topics and hours are those of the Detailed Course Plans."),
        ("Calendar", "Phase 1: 5 lectures a day, Monday to Saturday, 40 teaching days (200 h), 6 Jan to 20 Feb 2026. Phase 2: 10 h a week for 14 weeks "
                     "(140 h) from 22 Jan 2026, run as 2 lectures a day, Monday to Friday. All dates, as specified."),
        ("Sheets", "Overview: hours check per track. Settings: start dates, working days, lecture times, holidays (inputs). Calendar: the teaching days. "
                   "T1 to T12: one plan per track. T5 and T6 have two Phase 2 lanes, listed one after the other (filter the Lane column)."),
        ("Each row", "One 1-hour lecture. 'Lecture' shows its place in the topic (for example 3 of 8). Grey-bordered groups are one day (Phase 1) or one "
                     "session (Phase 2). Milestones (shaded) are placed on the lecture where a module or test falls due."),
        ("Changing dates", "Edit the yellow cells in Settings. A different start date, a different working week (for example Monday to Friday), "
                           "or holidays added to the list move every date in every track. The order of topics does not change."),
        ("Inputs to fill", "Yellow columns in the track sheets: Trainer (name), Status (Planned, Delivered, Rescheduled, Cancelled) and Remarks. "
                           "Example: Trainer 'A. Sharma' · Status 'Delivered' · Remarks 'Covered with an extra practice set'."),
        ("Colours", "Blue text = an input you can change. Green text = a value calculated from another sheet. Block column tints match the course-plan colours."),
        ("Check before use: overlap", "Phase 2 (from 22 Jan) starts while Phase 1 runs (to 20 Feb). That works if the phases are for different cohorts. "
                                      "For the same students it means about 40 h a week for five weeks, and Phase 2 topics would start before their "
                                      "Phase 1 prerequisites, the phase gate and the Phase 1 performance buckets."),
        ("Check before use: year", "The dates are in 2026 as given. If the plan is for January 2027, change the two start dates in Settings: "
                                   "the 40 days still end on 20 Feb (a Saturday in 2027)."),
        ("Check before use: holidays", "No holidays are applied, so Phase 1 ends on 20 Feb as specified. Republic Day (26 Jan) falls on a teaching day: "
                                       "add it and any LPU holidays in Settings and the end dates move."),
        ("Rhythm", "Phase 1, each day: Placement Core / DSA first (1–4 h), then the track foundation, then AI Literacy (1 h on days 5–19). "
                   "Phase 2 follows the weekly order of the schedules: specialisation and cloud, then the AI module into the capstone, then interview readiness. "
                   "DSA practice and coding tests stay AI-off."),
        ("Note on the weekly schedules", "The Week-by-Week Schedules PDF assumed 10 h a week for both phases. This workbook uses the compressed Phase 1 "
                                         "calendar above; topic order is the same."),
    ]
    r = 4
    for k, v in lines:
        ws.cell(row=r, column=1, value=k).font = F(bold=True, color="B87D00" if k.startswith("Check") else "000000")
        c = ws.cell(row=r, column=2, value=v)
        c.font, c.alignment = F(), WRAP
        ws.cell(row=r, column=1).alignment = TOP
        ws.row_dimensions[r].height = row_height({2: v}, {2: 120})
        r += 1
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 120


def main():
    cp.check()
    wb = Workbook()
    wb.active.title = "Read me"
    wb.create_sheet("Overview")
    settings_sheet(wb)
    calendar_sheet(wb)
    tracks = [(t, track_sheet(wb, t)[1]) for t in cp.T]
    overview_sheet(wb, tracks)
    readme_sheet(wb)
    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = ws.title not in ("Read me",)
    wb.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
