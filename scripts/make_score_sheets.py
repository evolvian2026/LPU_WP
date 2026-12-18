"""Build the evaluation score sheets (Excel) from the same rubric data as the rubrics PDF.

Writes LPU_Evaluation_Score_Sheets.xlsx: a Read me sheet, a Settings sheet (cut-off and conditions), one sheet per
track and phase (and per lane in T5 and T6 Phase 2), and a Summary of bucket counts. Trainers enter a level (0-4) per
criterion and the attendance; formulas give the composite, the conditions, the status (Higher, Lower, Review,
Incomplete), the final bucket after any review, and the criteria the improvement plan should cover.

Usage: python3 scripts/make_score_sheets.py
Then recalculate: python3 <xlsx skill>/scripts/recalc.py LPU_Evaluation_Score_Sheets.xlsx
"""
import os

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

import make_rubrics as rb

OUT = os.path.join(rb.ROOT, "LPU_Evaluation_Score_Sheets.xlsx")
ROWS = 250                     # student rows per sheet, after the example row
FIRST, EX = 9, 8               # first student row, example row
F = "Arial"
INPUT = PatternFill("solid", fgColor="FFF5CC")
HEAD = PatternFill("solid", fgColor="14161B")
GROUP = PatternFill("solid", fgColor="E8E6DF")
CALC = PatternFill("solid", fgColor="F3F6FB")
THIN = Side(style="thin", color="D5D3CB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
BLUE, BLACK, GREY = "0000FF", "000000", "6B7280"
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Settings cells (sheet "Settings", column C)
SET = dict(cut=("C5", rb.CUT, "Composite score for the Higher bucket", "0"),
           review=("C6", rb.REVIEW, "Bottom of the review band (composite)", "0"),
           keymin=("C7", rb.KEY_MIN, "Level needed on the key AI-off test: the phase-gate coding test (Phase 1) or the company-pattern test (Phase 2)", "0"),
           att=("C8", rb.ATT_MIN, "Attendance needed", "0%"),
           cap=("C9", rb.CAP_MIN, "Capstone points needed, of 40 (Phase 2)", "0"),
           margin=("C10", rb.CAP_MARGIN, "Capstone review margin: a student this many points or fewer below the capstone bar counts as 'one level short' (Phase 2)", "0"),
           low=("C11", 0.2, "Spread check: flag a sheet if fewer than this share of students are in the Higher bucket", "0%"),
           high=("C12", 0.8, "Spread check: flag a sheet if more than this share are in the Higher bucket", "0%"))
S = {k: f"Settings!$C${v[0][1:]}" for k, v in SET.items()}


def font(color=BLACK, bold=False, italic=False, size=10):
    return Font(name=F, color=color, bold=bold, italic=italic, size=size)


def sheets():
    """(sheet name, track, phase, lane, groups) for every score sheet."""
    out = []
    for tr in rb.load():
        code = tr["t"]["code"]
        out.append((f"{code} P1", tr, "p1", None, rb.rubric(tr, "p1")))
        ls = rb.lanes(tr)
        for lane in ls:
            short = {"Analyst lane": "Analyst", "Engineer lane": "Engineer", "Salesforce developer lane": "Salesforce",
                     "ServiceNow lane": "ServiceNow"}.get(lane, "")
            out.append((f"{code} P2" + (f" {short}" if len(ls) > 1 else ""), tr, "p2", lane if len(ls) > 1 else None, rb.rubric(tr, "p2")))
    return out


def example_levels(n, phase, seed):
    base = [3, 4, 3, 3, 2, 3, 4, 3, 3, 3, 4, 3, 3, 3, 3, 4]
    lv = [base[(i + seed) % len(base)] for i in range(n)]
    return lv


def score_sheet(wb, name, tr, phase, lane, groups):
    ws = wb.create_sheet(name)
    t = tr["t"]
    crit = []  # (group label, row dict)
    for label, _, rows in groups:
        crit += [(label, r) for r in rows if r["lane"] in (None, lane)]
    n = len(crit)
    c0 = 4                                   # first criterion column (D)
    cl = c0 + n - 1                          # last criterion column
    lv_rng = lambda r: f"{L(c0)}{r}:{L(cl)}{r}"
    w_rng = f"${L(c0)}$6:${L(cl)}$6"
    key_name = "Phase-gate coding test (AI-off)" if phase == "p1" else "Company-pattern online test (AI-off)"
    key_col = L(c0 + [r["name"] for _, r in crit].index(key_name))
    cap_cols = [c0 + i for i, (g, _) in enumerate(crit) if g == "Capstone"]
    # computed columns after the criteria
    cols = ["Composite (of 100)", "Key AI-off test level"] + (["Capstone points (of 40)"] if phase == "p2" else []) + \
           ["Criteria at 0", "Criteria at 1 or 2", "Status", "Review decision", "Reason for the decision", "Final bucket", "Improvement plan covers (criteria at 0, 1 or 2)"]
    cc = {k: L(cl + 1 + i) for i, k in enumerate(cols)}
    last = cl + len(cols)

    phase_txt = "Phase 1 (200 h)" if phase == "p1" else "Phase 2 (140 h)"
    ws["A1"] = f"{t['code']} {t['name']} · {phase_txt}" + (f" · {lane}" if lane else "") + " · score sheet"
    ws["A1"].font = font(bold=True, size=14)
    rule = ("Higher bucket: composite ≥ cut-off, phase-gate coding test ≥ key level, no criterion at 0, attendance ≥ the minimum."
            if phase == "p1" else
            "Higher bucket: composite ≥ cut-off, capstone points ≥ the bar, company-pattern test ≥ key level, no criterion at 0, attendance ≥ the minimum.")
    ws["A2"] = (f"Enter a level from 0 to 4 for each criterion (yellow cells). Level descriptors are in each criterion's comment and in the rubrics PDF. "
                f"{rule} Values are on the Settings sheet. Row {EX} is an example: delete it or overwrite it.")
    ws["A2"].font = font(GREY, size=9)
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=min(last, 16))
    ws.row_dimensions[2].height = 40

    # header rows 4-7
    for c, txt in [(1, "Student ID (roll no.)"), (2, "Batch"), (3, "Attendance")]:
        ws.cell(5, c, txt)
        ws.cell(6, c, "")
        ws.cell(7, c, {1: "as in LPU's records", 2: "for example T1-B03", 3: "share of sessions, e.g. 86%"}[c])
    prev = None
    for i, (g, r) in enumerate(crit):
        c = c0 + i
        if g != prev:
            ws.cell(4, c, g)
            prev = g
        ws.cell(5, c, r["name"] + (f" ({r['lane'].replace(' lane', '')})" if r["lane"] else ""))
        ws.cell(6, c, r["w"])
        ws.cell(7, c, "level 0–4")
        desc = "\n".join(f"{k} {nm}: {r['lv'][k]}" for k, nm in rb.LEVELS)
        ws.cell(5, c).comment = Comment(f"{r['name']} (weight {r['w']})\nEvidence: {r['ev']}\n\n{desc}\n0 Not submitted: absent without make-up, "
                                        "not submitted, or an integrity breach.", "Hitbullseye", width=420, height=320)
    ws.cell(4, cl + 1, "Calculated (do not edit, except Review decision and Reason)")
    for i, k in enumerate(cols):
        ws.cell(5, cl + 1 + i, k)
        ws.cell(7, cl + 1 + i, {"Review decision": "pick from the list", "Reason for the decision": "short note"}.get(k, "formula"))
    ws.cell(6, 1, "Weight →")
    for c in range(1, last + 1):
        for r in (4, 5, 6, 7):
            cell = ws.cell(r, c)
            cell.border = BOX
        ws.cell(4, c).fill = GROUP
        ws.cell(4, c).font = font(bold=True, size=9)
        ws.cell(5, c).fill = HEAD
        ws.cell(5, c).font = Font(name=F, color="FFFFFF", bold=True, size=9)
        ws.cell(5, c).alignment = CENTER
        ws.cell(6, c).font = font(bold=True)
        ws.cell(6, c).alignment = CENTER
        ws.cell(7, c).font = font(GREY, italic=True, size=8)
        ws.cell(7, c).alignment = CENTER
    ws.row_dimensions[5].height = 78

    # data rows
    ex = example_levels(n, phase, len(name))
    if name == "T1 P1":
        _, s1, _, _, _ = rb.example([dict(t=tr["t"], info=tr["info"], rows=tr["rows"])])
        ex = s1
    for r in range(EX, FIRST + ROWS):
        is_ex = r == EX
        if is_ex:
            ws.cell(r, 1, "EXAMPLE")
            ws.cell(r, 2, "Example batch")
            ws.cell(r, 3, 0.86)
            for i, v in enumerate(ex):
                ws.cell(r, c0 + i, v)
        lv = lv_rng(r)
        A = f"$A{r}"
        comp, key, z, weak = cc["Composite (of 100)"], cc["Key AI-off test level"], cc["Criteria at 0"], cc["Criteria at 1 or 2"]
        ws[f"{comp}{r}"] = f'=IF({A}="","",IF(COUNT({lv})<{n},"",SUMPRODUCT({w_rng},{lv})/4))'
        ws[f"{key}{r}"] = f'=IF({A}="","",IF({key_col}{r}="","",{key_col}{r}))'
        if phase == "p2":
            cap = cc["Capstone points (of 40)"]
            terms = "+".join(f"{L(c)}$6*{L(c)}{r}" for c in cap_cols)
            cnt = ",".join(f"{L(c)}{r}" for c in cap_cols)
            ws[f"{cap}{r}"] = f'=IF({A}="","",IF(COUNT({cnt})<{len(cap_cols)},"",({terms})/4))'
        ws[f"{z}{r}"] = f'=IF({A}="","",COUNTIF({lv},0))'
        ws[f"{weak}{r}"] = f'=IF({A}="","",COUNTIF({lv},1)+COUNTIF({lv},2))'
        C, K, Z, ATT = f"{comp}{r}", f"{key}{r}", f"{z}{r}", f"$C{r}"
        ok = f"{Z}=0,{ATT}>={S['att']}"
        if phase == "p1":
            higher = f"AND({C}>={S['cut']},{K}>={S['keymin']},{ok})"
            review = (f"AND({ok},OR(AND({C}>={S['review']},{C}<{S['cut']},{K}>={S['keymin']}),"
                      f"AND({C}>={S['cut']},{K}={S['keymin']}-1)))")
        else:
            P = f"{cc['Capstone points (of 40)']}{r}"
            higher = f"AND({C}>={S['cut']},{K}>={S['keymin']},{P}>={S['cap']},{ok})"
            review = (f"AND({ok},OR(AND({C}>={S['review']},{C}<{S['cut']},{K}>={S['keymin']},{P}>={S['cap']}),"
                      f"AND({C}>={S['cut']},{K}={S['keymin']}-1,{P}>={S['cap']}),"
                      f"AND({C}>={S['cut']},{K}>={S['keymin']},{P}>={S['cap']}-{S['margin']})))")
        st, dec, fin = cc["Status"], cc["Review decision"], cc["Final bucket"]
        ws[f"{st}{r}"] = (f'=IF({A}="","",IF(OR(COUNT({lv})<{n},{ATT}=""),"Incomplete",'
                          f'IF({higher},"Higher (A)",IF({review},"Review","Lower (B)"))))')
        ws[f"{fin}{r}"] = (f'=IF({st}{r}="","",IF({st}{r}="Review",IF({dec}{r}="Move to Higher (A)","Higher (A)",'
                           f'IF({dec}{r}="","Lower (B), review pending","Lower (B)")),{st}{r}))')
        parts = ",".join(f'IF(AND({L(c)}{r}<>"",{L(c)}{r}<=2),{L(c)}$5,"")' for c in range(c0, cl + 1))
        ws[f"{cc['Improvement plan covers (criteria at 0, 1 or 2)']}{r}"] = f'=IF({A}="","",_xlfn.TEXTJOIN("; ",TRUE,{parts}))'
        # styles
        for c in range(1, last + 1):
            cell = ws.cell(r, c)
            cell.border = BOX
            col = L(c)
            inp = c <= cl or col in (dec, cc["Reason for the decision"])
            cell.fill = INPUT if inp else CALC
            cell.font = font(GREY if is_ex else (BLUE if inp else BLACK), italic=is_ex)
            cell.alignment = Alignment(horizontal="center" if 3 <= c <= cl + len(cols) - 3 else "left", vertical="top")
        ws[f"C{r}"].number_format = "0%"
        ws[f"{comp}{r}"].number_format = "0.00"
        if phase == "p2":
            ws[f"{cc['Capstone points (of 40)']}{r}"].number_format = "0.00"
        ws[f"{cc['Improvement plan covers (criteria at 0, 1 or 2)']}{r}"].alignment = Alignment(wrap_text=False, vertical="top")

    end = FIRST + ROWS - 1
    dv = DataValidation(type="whole", operator="between", formula1="0", formula2="4", allow_blank=True,
                        error="Enter a whole level from 0 to 4.", errorTitle="Level 0–4", showErrorMessage=True)
    dv.add(f"{L(c0)}{EX}:{L(cl)}{end}")
    da = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=True,
                        error="Enter attendance as a percentage from 0% to 100%.", showErrorMessage=True)
    da.add(f"C{EX}:C{end}")
    dd = DataValidation(type="list", formula1='"Move to Higher (A),Keep in Lower (B)"', allow_blank=True)
    dd.add(f"{dec}{EX}:{dec}{end}")
    for d in (dv, da, dd):
        ws.add_data_validation(d)
    lvl = f"{L(c0)}{EX}:{L(cl)}{end}"
    for val, color in [(4, "C9EFD8"), (3, "D6E4FF"), (2, "FFE9B8"), (1, "FFD3CF"), (0, "F2A8A1")]:
        ws.conditional_formatting.add(lvl, CellIsRule(operator="equal", formula=[str(val)], fill=PatternFill("solid", fgColor=color)))
    for col in (st, fin):
        rng = f"{col}{EX}:{col}{end}"
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'LEFT({col}{EX},6)="Higher"'], fill=PatternFill("solid", fgColor="C9EFD8"),
                                                       font=Font(name=F, bold=True, color="00602F")))
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'LEFT({col}{EX},5)="Lower"'], fill=PatternFill("solid", fgColor="FFE9B8"),
                                                       font=Font(name=F, bold=True, color="7A5200")))
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'{col}{EX}="Review"'], fill=PatternFill("solid", fgColor="D6E4FF"),
                                                       font=Font(name=F, bold=True, color="0A3FB0")))
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 14
    ws.column_dimensions["C"].width = 11
    for c in range(c0, cl + 1):
        ws.column_dimensions[L(c)].width = 12
    for k, w in zip(cols, [11, 10] + ([11] if phase == "p2" else []) + [9, 9, 12, 18, 24, 20, 60]):
        ws.column_dimensions[cc[k]].width = w
    ws.freeze_panes = f"D{EX}"
    return dict(name=name, code=t["code"], track=t["name"], phase="Phase 1" if phase == "p1" else "Phase 2", lane=lane or "",
                status=cc["Status"], final=fin, dec=dec, end=end)


def build():
    wb = Workbook()
    rd = wb.active
    rd.title = "Read me"
    st = wb.create_sheet("Settings")
    st["A1"] = "Settings: the bucket rules"
    st["A1"].font = font(bold=True, size=14)
    st["A2"] = ("Every score sheet reads these values. They match the rubrics document (December 2026). Change them only by agreement between LPU and "
                "Hitbullseye, and for all tracks at once, so a bucket means the same thing everywhere.")
    st["A2"].font = font(GREY, size=9)
    st["A2"].alignment = WRAP
    st.merge_cells("A2:D2")
    st.row_dimensions[2].height = 30
    for c, h in zip("ABCD", ["Setting", "What it means", "Value", "Source"]):
        st[f"{c}4"] = h
        st[f"{c}4"].font = Font(name=F, bold=True, color="FFFFFF")
        st[f"{c}4"].fill = HEAD
    labels = dict(cut="Cut-off", review="Review band from", keymin="Key test level", att="Attendance minimum", cap="Capstone bar",
                  margin="Capstone review margin", low="Spread check, low", high="Spread check, high")
    for k, (cell, val, about, fmt) in SET.items():
        r = int(cell[1:])
        st[f"A{r}"], st[f"B{r}"], st[cell] = labels[k], about, val
        st[f"D{r}"] = "Rubrics document, A4 and A7" if k not in ("margin",) else "Score-sheet working rule for 'one level short' on the capstone"
        st[cell].number_format = fmt
        st[cell].font = font(BLUE, bold=True)
        st[cell].fill = INPUT
        for c in "ABCD":
            st[f"{c}{r}"].border = BOX
            st[f"{c}{r}"].alignment = WRAP
            if c != "C":
                st[f"{c}{r}"].font = font()
    for c, w in zip("ABCD", [24, 70, 10, 34]):
        st.column_dimensions[c].width = w

    info = [score_sheet(wb, *s) for s in sheets()]

    sm = wb.create_sheet("Summary", 2)
    sm["A1"] = "Summary: bucket counts by sheet"
    sm["A1"].font = font(bold=True, size=14)
    sm["A2"] = ("Counts every student row (the example row is not counted). 'Higher' and 'Lower' use the final bucket, after any review. "
                "Share in Higher is of students with a final bucket. Post only these counts outside LPU's systems, never names or roll numbers.")
    sm["A2"].font = font(GREY, size=9)
    sm["A2"].alignment = WRAP
    sm.merge_cells("A2:L2")
    sm.row_dimensions[2].height = 30
    heads = ["Sheet", "Track", "Phase", "Lane", "Students", "Incomplete", "Higher (A)", "Lower (B), incl. pending", "Review pending", "Share in Higher", "Spread check", "Track name"]
    for i, h in enumerate(heads, 1):
        c = sm.cell(4, i, h)
        c.font = Font(name=F, bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = CENTER
    for j, s in enumerate(info):
        r = 5 + j
        q = f"'{s['name']}'"
        rng = lambda col: f"{q}!${col}${FIRST}:${col}${s['end']}"
        vals = [s["name"], s["code"], s["phase"], s["lane"],
                f"=COUNTA({rng('A')})",
                f'=COUNTIF({rng(s["final"])},"Incomplete")',
                f'=COUNTIF({rng(s["final"])},"Higher (A)")',
                f'=COUNTIF({rng(s["final"])},"Lower (B)*")',
                f'=COUNTIF({rng(s["final"])},"Lower (B), review pending")',
                f'=IF(G{r}+H{r}=0,"",G{r}/(G{r}+H{r}))',
                f'=IF(J{r}="","",IF(OR(J{r}<{S["low"]},J{r}>{S["high"]}),"Check papers and marking","OK"))',
                s["track"]]
        for i, v in enumerate(vals, 1):
            c = sm.cell(r, i, v)
            c.font = font()
            c.border = BOX
            c.alignment = Alignment(horizontal="left" if i in (1, 2, 3, 4, 11, 12) else "center")
        sm.cell(r, 10).number_format = "0%"
    r = 5 + len(info)
    sm.cell(r, 1, "All sheets").font = font(bold=True)
    for col in "EFGHI":
        sm[f"{col}{r}"] = f"=SUM({col}5:{col}{r - 1})"
        sm[f"{col}{r}"].font = font(bold=True)
        sm[f"{col}{r}"].alignment = Alignment(horizontal="center")
    sm[f"J{r}"] = f'=IF(G{r}+H{r}=0,"",G{r}/(G{r}+H{r}))'
    sm[f"J{r}"].number_format = "0%"
    sm[f"J{r}"].font = font(bold=True)
    sm[f"J{r}"].alignment = Alignment(horizontal="center")
    for c in range(1, 13):
        sm.cell(r, c).border = Border(top=Side(style="medium", color="14161B"))
    for c, w in zip("ABCDEFGHIJKL", [18, 7, 9, 24, 10, 11, 11, 10, 14, 13, 24, 44]):
        sm.column_dimensions[c].width = w
    sm.conditional_formatting.add(f"K5:K{r}", FormulaRule(formula=['K5="Check papers and marking"'], fill=PatternFill("solid", fgColor="FFD3CF")))
    sm.freeze_panes = "A5"

    # Read me
    lines = [
        ("LPU technical training: evaluation score sheets", "title"),
        ("Hitbullseye × Lovely Professional University · December 2026 · companion to the evaluation rubrics PDF", "sub"),
        ("What this workbook does", "h"),
        ("One sheet per track and phase (Phase 2 of T5 and T6 has one sheet per lane). For each student you enter the attendance and a level from 0 to 4 "
         "on every criterion. The sheet works out the composite score, checks the bucket conditions, gives the status (Higher, Lower, Review or "
         "Incomplete), the final bucket after any review, and lists the criteria the student's improvement plan should cover.", "p"),
        ("How to use it", "h"),
        ("1. Open the sheet for the track and phase, for example 'T1 P1'. Row 8 is an example: delete it or overwrite it with a real student.", "p"),
        ("2. Enter the student ID as it appears in LPU's records, the batch and the attendance (for example 86%).", "p"),
        ("3. Enter a level for each criterion. Hover over a criterion's heading to read its evidence and the four level descriptors. For timed "
         "tests the level comes from the mark, as the comment says.", "p"),
        ("4. Read the Status. 'Incomplete' means a level or the attendance is missing. 'Review' means the student is in the review band: the track lead "
         "reviews the last four weeks of work and holds a 20-minute viva, then picks Move to Higher (A) or Keep in Lower (B) and writes the reason.", "p"),
        ("5. The Final bucket is the one to use. A Review student without a decision shows 'Lower (B), review pending', as the rubrics require.", "p"),
        ("6. The Summary sheet counts each sheet's buckets and flags a batch where the share in the Higher bucket is unusually low or high.", "p"),
        ("Colours", "h"),
        ("Yellow cells with blue text are for you to fill in. Blue-grey cells are formulas: do not type over them. Levels are coloured "
         "4 green, 3 blue, 2 amber, 1 red, 0 dark red.", "p"),
        ("The rules (values on the Settings sheet)", "h"),
        ("Points for a criterion = weight × level ÷ 4. The composite is the sum, out of 100.", "p"),
        ("Higher bucket after Phase 1: composite at or above the cut-off, the phase-gate coding test at or above the key level, no criterion at 0, "
         "and attendance at or above the minimum.", "p"),
        ("Higher bucket after Phase 2: the same, with the company-pattern test as the key test, plus capstone points at or above the capstone bar.", "p"),
        ("Review band: no criterion at 0 and attendance met, and either the composite is in the review band with the other conditions met, or the "
         "composite is at the cut-off or above and one condition is missed by one level (key test one level short, or capstone within the review margin).", "p"),
        ("Everyone else is in the Lower bucket. The bucket changes the support a student gets, never whether they continue or which drives they may sit.", "p"),
        ("Privacy", "h"),
        ("A filled-in workbook holds student records. Keep it in LPU's own systems. Never upload it to the public training hub or its request desk, "
         "which show batch-level counts only.", "p"),
        ("Adding students", "h"),
        (f"Each sheet has {ROWS} student rows. For more, copy the last row down: every formula moves with it. The Summary counts rows {FIRST} to {FIRST + ROWS - 1}; "
         "extend its ranges if you add rows.", "p"),
    ]
    rd.column_dimensions["A"].width = 120
    for i, (txt, kind) in enumerate(lines, 1):
        c = rd.cell(i, 1, txt)
        c.font = {"title": font(bold=True, size=16), "sub": font(GREY, size=10), "h": font(bold=True, size=12)}.get(kind, font(size=10))
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if kind == "h":
            rd.row_dimensions[i].height = 24
        elif kind == "p":
            rd.row_dimensions[i].height = 14 * max(1, -(-len(txt) // 135))
    wb.save(OUT)
    return len(info)


if __name__ == "__main__":
    n = build()
    print(f"{OUT}: {n} score sheets")
