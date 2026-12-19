"""Generate site-tpo/index.html: the TPO brief comparing proposed and finalised tracks.

Usage: python3 scripts/make_tpo_brief.py site-tpo/index.html
Then build the PDF with python3 scripts/build_pdfs.py. Content lives in this file.
"""
import html as H
E=lambda s:s.replace('&','&amp;')
CSS='''
*{box-sizing:border-box}
@page{size:A4;margin:0}
html,body{margin:0;background:#fff}
body{font-family:Figtree,Arial,sans-serif;color:#14161B;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:794px;height:1123px;position:relative;overflow:hidden;padding:44px 50px 0;break-after:page;background:#fff}
.pg:last-child{break-after:auto}
.ft{position:absolute;left:50px;right:50px;bottom:22px;display:flex;justify-content:space-between;font-size:9px;color:#80858F;border-top:1px solid #E6E4DC;padding-top:7px}
.eb{font-size:9.5px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase;color:#0A5CFF;margin:0 0 6px}
h1{font-size:31px;line-height:1.12;font-weight:800;margin:0 0 10px}
h2{font-size:21px;line-height:1.2;font-weight:800;margin:0 0 6px}
h3{font-size:13px;font-weight:800;margin:0 0 6px}
p{font-size:11.5px;line-height:1.45;margin:0}
.lede{font-size:12.5px;color:#4A5160;margin-bottom:16px}
.mute{color:#4A5160}
.small{font-size:9.5px;color:#6B7280}
.sec{margin-top:22px}
.stripe{display:flex;width:220px;height:7px;margin-bottom:26px}.stripe i{flex:1}
/* glance */
.glance{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0 6px}
.gl{border:1px solid #E6E4DC;border-radius:10px;padding:11px 12px;background:#FBFBF8}
.gl .k{font-size:9.5px;font-weight:700;text-transform:uppercase;letter-spacing:.8px;color:#6B7280}
.gl .b{font-size:11px;color:#6B7280;margin-top:7px;text-decoration:line-through;text-decoration-color:#D42A1E}
.gl .a{font-size:17px;font-weight:800;margin-top:2px;line-height:1.15}
/* portfolio */
.band{border-radius:8px;padding:8px 12px;display:flex;gap:10px;align-items:baseline;margin-bottom:6px}
.band b{font-size:11.5px;white-space:nowrap}.band span{font-size:10.5px}
.core{background:#14161B;color:#F3F1EA}.aib{background:#6A35E8;color:#fff}
.tiers{display:grid;grid-template-columns:1.15fr 1.15fr 1fr;gap:10px;margin-top:10px}
.tier{border-top:4px solid;padding-top:8px}
.tier.t1{border-color:#D42A1E}.tier.t2{border-color:#0A5CFF}.tier.t3{border-color:#B87D00}
.tier h3{margin:0}.tier .ts{font-size:10px;color:#6B7280;margin:2px 0 6px}
.tier ul{list-style:none;margin:0;padding:0}
.tier li{font-size:11px;display:flex;justify-content:space-between;gap:6px;padding:3px 0;border-bottom:1px solid #EFEDE6}
.tier li em{font-style:normal;color:#6B7280;white-space:nowrap}
.tag{font-size:8.5px;font-weight:800;padding:1px 5px;border-radius:4px;color:#fff;margin-left:4px;vertical-align:1px}
.tg-new{background:#6A35E8}.tg-res{background:#0A5CFF}
.pts{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:10px}
.pt{background:#F1F0EA;border-radius:10px;padding:12px 13px}
.pt .n{font-size:20px;font-weight:800;color:#0A5CFF;line-height:1}
.pt p{margin-top:6px;font-size:11px}
/* mapping */
.mp{display:grid;grid-template-columns:1fr 112px 1fr;gap:7px 0;align-items:stretch;margin-top:12px}
.mh{font-size:9.5px;font-weight:800;text-transform:uppercase;letter-spacing:.8px;color:#6B7280;padding-bottom:2px}
.bx{border:1px solid #DCDAD2;border-radius:8px;padding:9px 11px;font-size:11.2px;line-height:1.3;background:#FBFBF8;display:flex;flex-direction:column;justify-content:center}
.bx .s{font-size:9.5px;color:#6B7280}
.bx.none{border-style:dashed;color:#80858F;background:#fff}
.bx.fin{background:#fff;border-left:5px solid}
.fin.t1{border-left-color:#D42A1E}.fin.t2{border-left-color:#0A5CFF}.fin.t3{border-left-color:#B87D00}
.ar{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px}
.ar .ln{width:62px;height:2px;background:#9AA0AA;position:relative}
.ar .ln:after{content:"";position:absolute;right:-1px;top:-4px;border-left:7px solid #9AA0AA;border-top:5px solid transparent;border-bottom:5px solid transparent}
.chip{font-size:8.5px;font-weight:800;color:#fff;border-radius:4px;padding:2px 6px;text-transform:uppercase;letter-spacing:.5px;white-space:nowrap}
.c-keep{background:#00804A}.c-res{background:#0A5CFF}.c-split{background:#B87D00}.c-new{background:#6A35E8}
.legend{display:flex;gap:16px;margin-top:14px;font-size:10.5px;color:#4A5160;align-items:center;flex-wrap:wrap}
.legend span{display:flex;gap:6px;align-items:center}
.sw{display:inline-block;width:11px;height:11px;border-radius:3px}
/* tables */
table{width:100%;border-collapse:collapse}
th{font-size:9.5px;text-transform:uppercase;letter-spacing:.7px;color:#6B7280;text-align:left;padding:6px 8px;border-bottom:2px solid #14161B}
td{font-size:11.2px;line-height:1.42;padding:10px 8px;border-bottom:1px solid #E6E4DC;vertical-align:top}
td.d{font-weight:800}
td.was{color:#6B7280}
td.now{font-weight:700}
tr.z td{background:#FBFBF8}
/* charts */
.ch{border:1px solid #E6E4DC;border-radius:10px;padding:14px 16px}
.ch h3{margin-bottom:2px}.ch .sub{font-size:10px;color:#6B7280;margin-bottom:10px}
.br{display:grid;grid-template-columns:var(--lw,130px) 1fr var(--vw,44px);gap:10px;align-items:center;margin:8px 0}
.br .l{font-size:10.8px}.br .v{font-size:10.8px;font-weight:700;text-align:right}
.tk{position:relative;height:15px;background:linear-gradient(90deg,#F1F0EA,#F1F0EA)}
.fl{position:absolute;left:0;top:0;height:15px;border-radius:0 4px 4px 0}
.mk{position:absolute;top:-4px;width:2px;height:21px;background:#14161B}
.pair .tk{height:26px;background:none}
.pair .fl{height:12px}.pair .fl.b{top:14px}
.lgd{display:flex;gap:14px;font-size:10px;color:#4A5160;margin-bottom:6px}
.lgd span{display:flex;gap:5px;align-items:center}
.twoc{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:16px}
.tile{border:1px solid #E6E4DC;border-radius:10px;padding:11px 12px}
.tile .big{font-size:21px;font-weight:800;line-height:1.05}
.tile p{font-size:10.3px;color:#4A5160;margin-top:5px;line-height:1.35}
.imp{margin-top:22px}
.imp .r{display:grid;grid-template-columns:1fr 18px 1fr;gap:8px;align-items:center;padding:9px 0;border-bottom:1px solid #E6E4DC}
.imp .r p{font-size:10.8px}.imp .r .x{color:#9AA0AA;font-weight:800;text-align:center}
sup{font-size:7.5px;color:#0A5CFF;font-weight:700}
/* template */
.tpl{margin-top:10px}
.phl{display:flex;gap:6px}.phl p{font-size:10.5px;font-weight:800;border-top:3px solid #14161B;padding-top:3px}
.tb{display:flex;gap:6px;height:38px;margin-top:4px}
.tph{display:flex;gap:2px}
.sg{display:flex;align-items:center;justify-content:center;border-radius:4px;font-size:12px;font-weight:800}
.s-core{background:#14161B;color:#fff}.s-ai{background:#6A35E8;color:#fff}.s-fnd{background:#0A5CFF;color:#fff}.s-spc{background:#9DBBFF}.s-cap{background:#00804A;color:#fff}.s-int{background:#B9BDC4}
.tlg{display:grid;grid-template-columns:repeat(3,1fr);gap:4px 14px;margin-top:8px}
.tlg p{font-size:10px;display:flex;gap:6px;align-items:flex-start}
.tlg .sw{margin-top:2px;flex:none}
/* cards */
.cards{display:flex;flex-direction:column;gap:11px;margin-top:12px}
.card{border:1px solid #DCDAD2;border-radius:10px;overflow:hidden}
.card .hd{display:flex;align-items:center;gap:10px;padding:8px 12px;background:#FBFBF8;border-bottom:1px solid #E6E4DC}
.code{font-size:12px;font-weight:800;color:#fff;border-radius:6px;padding:3px 7px}
.k1{background:#D42A1E}.k2{background:#0A5CFF}.k3{background:#B87D00}
.card .nm{font-size:14.5px;font-weight:800;flex:1}
.meta{display:flex;gap:6px;align-items:center}
.pill{font-size:9.5px;color:#4A5160;border:1px solid #DCDAD2;border-radius:20px;padding:2px 8px;background:#fff;white-space:nowrap}
.card .bd{display:grid;grid-template-columns:1fr 1fr;gap:8px 18px;padding:9px 12px 11px}
.fld .fk{font-size:8.8px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;color:#6B7280;margin-bottom:2px}
.fld p{font-size:10.6px;line-height:1.4}
.fld.why p{color:#14161B}
.why{background:#EEF4FF;border-radius:6px;padding:6px 8px;margin:-2px -4px}
/* hero */
.hero{display:grid;grid-template-columns:150px 1fr;gap:18px;align-items:center;background:#14161B;color:#F3F1EA;border-radius:12px;padding:16px 20px;margin-top:16px}
.hero .x{font-size:52px;font-weight:800;color:#F2A900;line-height:1}
.hero p{font-size:11.3px;color:#C9CCD3}.hero h3{color:#fff;font-size:14px;margin-bottom:4px}
.asks{counter-reset:a;list-style:none;padding:0;margin:8px 0 0}
.asks li{counter-increment:a;display:grid;grid-template-columns:26px 1fr;gap:10px;padding:6px 0;border-bottom:1px solid #E6E4DC;font-size:11px;line-height:1.4}
.asks li:before{content:counter(a);width:22px;height:22px;border-radius:11px;background:#0A5CFF;color:#fff;font-weight:800;font-size:11px;display:flex;align-items:center;justify-content:center}
.srcl{margin:8px 0 0;padding:0;list-style:none}
.srcl li{font-size:10.3px;line-height:1.4;padding:5px 0;border-bottom:1px solid #EFEDE6;display:grid;grid-template-columns:26px 1fr}
.srcl li b{color:#0A5CFF}
.srcl .u{color:#6B7280;word-break:break-all;font-size:9.3px}
'''
pages=[]
def page(body): pages.append(body)

# ---------- P1 cover & glance
TR={'T1':('Java Full Stack',16,1,''),'T2':('.NET Full Stack',6,1,'new'),'T3':('JavaScript Full Stack',8,1,''),'T4':('Software Testing & SDET with AI',10,1,''),
'T5':('Data Analytics & Engineering',14,1,''),'T6':('Enterprise Platforms',10,1,'new'),'T7':('DSA, DevOps & Cloud',10,2,'res'),'T8':('Cybersecurity & Secure Cloud',7,2,''),
'T9':('Python Backend & AI Apps',7,2,''),'T10':('Product Engineering',6,3,''),'T11':('Applied GenAI & Agentic AI Eng.',3,3,''),'T12':('Forward Deployed Engineering',3,3,'')}
def tli(c):
    n,s,t,g=TR[c]; tag={'new':'<span class="tag tg-new">NEW</span>','res':'<span class="tag tg-res">RESCOPED</span>'}.get(g,'')
    return f'<li><span><b>{c}</b> {E(n)}{tag}</span><em>{s}%</em></li>'
tiers=f'''<div class="band core"><b>Placement Core · every student</b><span>Aptitude · DSA fundamentals · SQL · CS fundamentals · Git &amp; Linux · communication</span></div>
<div class="band aib"><b>+ AI Literacy &amp; AI-Assisted Engineering · 30 h</b><span>inside every track: Claude Code, Codex, Google Antigravity</span></div>
<div class="tiers">
<div class="tier t1"><h3>Tier 1 · Volume · 64%</h3><p class="ts">Lanes where mass recruiters hire in volume</p><ul>{''.join(tli(c) for c in ['T1','T2','T3','T4','T5','T6'])}</ul></div>
<div class="tier t2"><h3>Tier 2 · Specialist · 24%</h3><p class="ts">Smaller, well-defined demand</p><ul>{''.join(tli(c) for c in ['T7','T8','T9'])}</ul></div>
<div class="tier t3"><h3>Tier 3 · Premium · 12%</h3><p class="ts">Entry by assessment; product firms, GCCs, AI</p><ul>{''.join(tli(c) for c in ['T10','T11','T12'])}</ul></div>
</div><p class="small" style="margin-top:6px">Percentages are the suggested share of the trained cohort, to be adjusted with DCS offer data.</p>'''
page(f'''<div class="stripe"><i style="background:#D42A1E"></i><i style="background:#0A5CFF"></i><i style="background:#B87D00"></i><i style="background:#6A35E8"></i></div>
<p class="eb">For the Training &amp; Placement Office · Lovely Professional University</p>
<h1>Technical training tracks: what was proposed, what we have finalised, and why it matters</h1>
<p class="lede">Prepared by Hitbullseye · December 2026. A comparison of LPU's 10 proposed tracks with the 12 finalised tracks, with the evidence behind each change and the difference we expect it to make to placements.</p>
<h2 style="font-size:16px">At a glance</h2>
<div class="glance">
<div class="gl"><p class="k">Tracks</p><p class="b">10, by technology stack</p><p class="a">1 Core + 12, by job lane</p></div>
<div class="gl"><p class="k">Fit in LPU's 290 hours</p><p class="b">0 of 10 tracks</p><p class="a">12 of 12 tracks</p></div>
<div class="gl"><p class="k">DSA, aptitude, SQL</p><p class="b">Optional or missing</p><p class="a">Mandatory for every student</p></div>
<div class="gl"><p class="k">AI skills</p><p class="b">One specialist track</p><p class="a">30 h in all 12 tracks</p></div>
</div>
<div class="sec"><h2 style="font-size:16px">The finalised structure</h2>
<p class="mute" style="font-size:11px;margin-bottom:8px">Every student takes the Placement Core, then one track. Each track is 290 hours, at LPU's revised 5 hours a day: 170 in Phase 1 (34 days) and 120 in Phase 2 (24 days).</p>
{tiers}</div>
<div class="sec"><h2 style="font-size:16px">What it changes for placements</h2>
<div class="pts">
<div class="pt"><p class="n">1</p><p><b>Every student is trained for the first filter.</b> Aptitude, coding and SQL rounds decide most campus drives, so they are now taught to all, not left as an option.</p></div>
<div class="pt"><p class="n">2</p><p><b>Each track aims at a real hiring lane and its premium band.</b> Moving a student from a base band to a premium band roughly doubles the offer.</p></div>
<div class="pt"><p class="n">3</p><p><b>Two new lanes open more offers.</b> .NET Full Stack and Enterprise Platforms reach recruiter practices the proposal missed, including for BCA and B.Sc students.</p></div>
</div></div>''')

# ---------- P2 mapping
M=[('1','Core Java + Java Full Stack (Spring Boot) + (DSA / Cloud)','keep','Kept','T1','Java Full Stack',1,'DSA moves into the Core'),
('2','Python + Python Full Stack + (DSA / Cloud)','res','Restructured','T9','Python Backend & AI Apps',2,'Backend + LLM apps, not Django full stack'),
('3','DSA + DevOps + Cloud Computing + API Lifecycle','res','Rescoped','T7','DSA, DevOps & Cloud',2,'API Lifecycle out; cloud for deployment only'),
('4','MERN Stack + DevOps + Cloud + API Lifecycle','res','Refocused','T3','JavaScript Full Stack',1,'MERN + TypeScript/Next.js; add-ons removed'),
('5','Software Testing: QA Automation & SDET using AI','keep','Kept','T4','Software Testing & SDET with AI',1,'Positioned as SDET, not manual QA'),
('6','Advanced DSA + System Design + Cloud + API Lifecycle','keep','Kept','T10','Product Engineering',3,'Cloud/API removed; entry by assessment'),
('7','Applied Generative AI & Agentic AI Engineering','keep','Kept','T11','Applied GenAI & Agentic AI Engineering',3,'Python entry gate; entry by assessment'),
('8','Forward Deployed & Solutions Engineering','res','Rescoped','T12','Forward Deployed Engineering (FDE)',3,'Kept separate at LPU\'s request; ~75% shared with T11'),
('9','Cybersecurity & Secure Cloud','keep','Kept','T8','Cybersecurity & Secure Cloud',2,'Built around SOC, VAPT, GRC roles'),
('10','Data Engineering & Analytics','keep','Kept','T5','Data Analytics & Engineering',1,'Two lanes: analyst and engineer'),
(None,'','new','New','T2','.NET Full Stack',1,'C#, ASP.NET Core, Angular; deployed on AWS'),
(None,'','new','New','T6','Enterprise Platforms',1,'Salesforce, ServiceNow, SAP, Power Platform')]
rows='<p class="mh">Proposed by LPU</p><p></p><p class="mh">Finalised</p>'
for n,pn,cc,cl,code,fn,t,note in M:
    left=f'<div class="bx"><span><b>#{n}</b> {E(pn)}</span></div>' if n else '<div class="bx none">Not in the proposal</div>'
    rows+=left+f'<div class="ar"><span class="chip c-{cc}">{cl}</span><div class="ln"></div></div><div class="bx fin t{t}"><span><b>{code}</b> {E(fn)}</span><span class="s">{E(note)}</span></div>'
page(f'''<p class="eb">Proposed vs finalised</p><h2>Where each proposed track goes</h2>
<p class="lede" style="margin-bottom:4px">Nothing LPU proposed is discarded. Six tracks are kept with a sharper scope, four are reshaped, and two are added. The finalised boxes are coloured by tier.</p>
<div class="mp">{rows}</div>
<div class="legend"><span><i class="sw" style="background:#00804A"></i>Kept · 6</span><span><i class="sw" style="background:#0A5CFF"></i>Reshaped · 4</span><span><i class="sw" style="background:#6A35E8"></i>New · 2</span>
<span style="margin-left:auto">Tier:</span><span><i class="sw" style="background:#D42A1E"></i>1 Volume</span><span><i class="sw" style="background:#0A5CFF"></i>2 Specialist</span><span><i class="sw" style="background:#B87D00"></i>3 Premium</span></div>''')

# ---------- P3 design comparison
C=[('How tracks are organised','By technology stack','By job lane, in three tiers','Recruiters hire for roles. Each track now names the roles and recruiters it prepares students for.'),
('DSA, aptitude and SQL','An option in #1 and #2 ("DSA / Cloud"); missing elsewhere','70 h Placement Core for every student','They are the first filter in almost every campus drive. No student should reach a drive without them.'),
('Cloud computing','Added to five tracks, with no limit on scope','One 25 h deployment module on Azure or AWS, only where the job needs it','Frees hours for core skills, and every capstone is deployed live as proof of work.'),
('"API Lifecycle"','A separate subject in three tracks','API design, testing and integration inside each development track','Freshers are screened on building and testing REST APIs, not on lifecycle governance.'),
('AI skills','One specialist track','30 h module in all 12 tracks, plus the GenAI and FDE tracks','Employers now rank AI fluency among the top skills for freshers.<sup>7</sup> Coding tests stay AI-off, as campus tests are.'),
('Fit in 290 hours','0 of 10 fit (2 fitted the earlier 340 h)','12 of 12, on one 170 + 120 h template','No track runs out of time before DSA, the capstone or interview preparation.'),
('Entry','Open to all','Premium tracks (T10, T11, T12) by assessment: T10 about 6%, T11 and T12 about 3% each','Advanced tracks keep the pace that product companies and GCCs test at.'),
('Proof of work','Not specified','A deployed capstone on GitHub and one industry certification per track','Only 4.3% of tech postings are tagged entry-level;<sup>4</sup> visible work sets candidates apart.'),
('Hiring lanes covered','No .NET or enterprise-platform lane','.NET Full Stack and Enterprise Platforms added','Both are large fresher intakes at LPU\'s mass recruiters.'),
('How success is measured','Placement %','Offers by band, premium-band clear rate, CTC uplift','A band move roughly doubles a fresher offer, so it is the biggest lever on average CTC.<sup>9,10</sup>')]
rows=''.join(f'<tr><td class="d">{E(a)}</td><td class="was">{E(b)}</td><td class="now">{E(c)}</td><td>{d.replace("&","&amp;") if "<sup>" not in d else d}</td></tr>' for a,b,c,d in C)
page(f'''<p class="eb">Proposed vs finalised</p><h2>What changes in the design, and why it matters</h2>
<p class="lede">The changes below apply across all tracks. They are what turn a list of courses into a placement programme.</p>
<table><colgroup><col style="width:17%"><col style="width:22%"><col style="width:26%"><col style="width:35%"></colgroup>
<tr><th>Area</th><th>Proposed</th><th>Finalised</th><th>Why it matters for placements</th></tr>{rows}</table>''')

# ---------- P4 evidence: market
def bar(l,v,mx,col,vt,lw='130px'):
    return f'<div class="br" style="--lw:{lw}"><span class="l">{l}</span><div class="tk"><div class="fl" style="width:{v/mx*100:.1f}%;background:{col}"></div></div><span class="v">{vt}</span></div>'
sk=''.join(bar(a,b,30,'#0A5CFF',f'{b}%','70px') for a,b in [('Python',28.2),('SQL',21.6),('Azure',19.2),('AWS',17.1),('GCP',8.5)])
def pair(l,a,b,mx):
    return f'<div class="br pair" style="--lw:84px;--vw:70px"><span class="l">{l}</span><div class="tk"><div class="fl" style="width:{a/mx*100:.1f}%;background:#B9BDC4"></div><div class="fl b" style="width:{b/mx*100:.1f}%;background:#0A5CFF"></div></div><span class="v">{a}% → {b}%</span></div>'
pr=pair('IT services',32,24,35)+pair('GCCs',8,11,35)+pair('Data eng. postings',4.3,7.7,35)
IMP=[('DSA, aptitude and SQL are still the gate; SQL is the second most requested skill','Placement Core with DSA and SQL for every student'),
('Hiring is shifting towards GCCs, which test DSA and CS fundamentals harder','T10 Product Engineering and T7, with DSA at depth'),
('Data engineering\'s share of postings nearly doubled; Python leads all skills','T5 with an engineer lane; T9 refocused on Python backend and AI'),
('Azure and AWS demand is close (19.2% vs 17.1%)','Either cloud, chosen per batch; deployment skills only'),
('AI fluency is now a baseline skill, but fresher "AI engineer" seats are few','30 h AI module in every track; T11 and T12 by assessment'),
('Entry-level postings are scarce, so proof of work counts','Deployed capstone and a certification in every track')]
imp=''.join(f'<div class="r"><p>{E(a)}</p><span class="x">→</span><p><b>{E(b)}</b></p></div>' for a,b in IMP)
page(f'''<p class="eb">The evidence · 1 of 2</p><h2>What the 2026 hiring market is asking for</h2>
<p class="lede">Public 2026 hiring data points the same way as the changes. Read the figures as direction rather than precise measures: the reports use different samples.</p>
<div class="twoc">
<div class="ch"><h3>Most requested skills in tech job postings</h3><p class="sub">Share of postings, Sep–Oct 2026 · PrepNPlaced<sup>4</sup></p>{sk}</div>
<div class="ch"><h3>Where fresher hiring is moving</h3><p class="sub">2025 → 2026 · foundit<sup>3</sup>, PrepNPlaced<sup>4</sup></p>
<div class="lgd"><span><i class="sw" style="background:#B9BDC4"></i>2025</span><span><i class="sw" style="background:#0A5CFF"></i>2026</span></div>{pr}
<p class="small" style="margin-top:6px">Top two rows: share of fresher hiring. Bottom row: data engineering's share of tech postings.</p></div>
</div>
<div class="tiles">
<div class="tile"><p class="big">~510,000</p><p>GCC hires expected in 2026; about two-thirds ask for AI, data or automation skills<sup>3</sup></p></div>
<div class="tile"><p class="big">4.3%</p><p>of tech postings are tagged entry-level or junior<sup>4</sup></p></div>
<div class="tile"><p class="big">Skills first</p><p>Employers rank AI fluency, cyber, cloud/DevOps and data skills above degree filters<sup>7</sup></p></div>
<div class="tile"><p class="big">Fastest rising</p><p>Agentic AI demand, mostly for experienced engineers, not freshers<sup>6</sup></p></div>
</div>
<div class="imp"><h3 style="font-size:14px;margin-bottom:2px">What the market says → what we did</h3>{imp}</div>''')

# ---------- P5 evidence: LPU segments + band
S=[('A. IT services &amp; consulting','Cognizant, Capgemini, Accenture, Infosys, TCS, Wipro, HCLTech, Tech Mahindra, LTIMindtree','Aptitude, communication, easy–medium coding, SQL, OOP; premium bands add full stack and medium DSA','Largest by offer volume','T1–T6, T7 + Placement Core'),
('B. GCCs &amp; product companies','Amazon, Microsoft, Google, Bosch, Zscaler and other GCCs','Medium–hard DSA, CS fundamentals, low-level design, projects','Small volume, highest CTCs','T10, T7, T11, T12'),
('C. Big 4 &amp; tech consulting','Deloitte, PwC, EY, KPMG','Aptitude, group discussion or case, domain basics, communication','Medium','T6, T8, T5'),
('D. Analytics &amp; data firms','Mu Sigma, Fractal, Tiger Analytics, LatentView, ZS','SQL, Python, statistics, Excel/BI, case','Medium, growing','T5, T9'),
('E. Core / electronics','Bosch, automotive and semiconductor firms','Embedded C, electronics, microcontroller projects','Small to medium','No dedicated track; ECE/EEE students go to T1, T4, T5, T7')]
rows=''.join(f'<tr><td class="d">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td class="now">{e}</td></tr>' for a,b,c,d,e in S)
page(f'''<p class="eb">The evidence · 2 of 2</p><h2>Where LPU's offers come from, and which track serves each</h2>
<p class="lede">Built from LPU's published recruiter lists and public placement coverage.<sup>1,2,11</sup> Every segment except core electronics now has at least one track aimed at it. Segment weights should be checked against DCS drive data.</p>
<table><colgroup><col style="width:16%"><col style="width:24%"><col style="width:28%"><col style="width:13%"><col style="width:19%"></colgroup>
<tr><th>Segment</th><th>Typical recruiters</th><th>What their selection tests</th><th>Weight for LPU</th><th>Finalised tracks</th></tr>{rows}</table>
<div class="hero"><p class="x">≈ 2×</p><div><h3>The biggest lever on average CTC is moving students up a band</h3>
<p>Mass recruiters hire on band ladders: GenC → GenC Pro → GenC Next, Analyst → Senior Analyst, ASE → AASE, SE → DSE → SP, Ninja → Digital → Prime, Elite → Turbo. Moving from GenC to GenC Next, reported at about ₹6.5–7.5 LPA, roughly doubles a fresher's offer.<sup>9,10</sup> So every Tier 1 track aims at the premium band, and a ~40-hour Tier-Upgrade Sprint runs just before the drives.</p></div></div>
<div class="sec"><h3 style="font-size:14px">Why the proposed list could not deliver this</h3>
<p class="mute" style="font-size:11px">Most of LPU's offers come from segment A, where the premium bands test strong full stack plus medium DSA. In the proposal, DSA was optional in the two largest-volume tracks, and cloud and API add-ons took the hours that DSA, the capstone and interview preparation need. The next page shows the effect on hours.</p></div>''')

# ---------- P6 hours
HR=[('1 · Java Full Stack + (DSA / Cloud)',405,'over'),('2 · Python Full Stack + (DSA / Cloud)',365,'over'),('3 · DSA + DevOps + Cloud + API',390,'no'),('4 · MERN + DevOps + Cloud + API',440,'over'),('5 · QA Automation & SDET using AI',330,'tight'),('6 · Adv. DSA + Sys. Design + Cloud/API',410,'over'),('7 · Applied GenAI & Agentic AI',350,'over'),('8 · Forward Deployed & Solutions',400,'no'),('9 · Cybersecurity & Secure Cloud',330,'tight'),('10 · Data Engineering & Analytics',390,'over')]
COL={'over':'#D42A1E','tight':'#B87D00','no':'#8E1B12','fit':'#00804A'}
W={'over':'over','tight':'over (fitted 340)','no':'not viable','fit':'fits'}
hb=''.join(f'<div class="br" style="--lw:210px;--vw:150px"><span class="l">{E(n)}</span><div class="tk"><div class="fl" style="width:{h/460*100:.1f}%;background:{COL[s]}"></div><div class="mk" style="left:{290/460*100:.1f}%"></div></div><span class="v">~{h} h · {round(h/290*100)}% · {W[s]}</span></div>' for n,h,s in HR)
def sg(x,c): return f'<div class="sg {c}" style="flex:{x}">{x}</div>'
page(f'''<p class="eb">Feasibility</p><h2>None of the 10 proposed tracks fits LPU's 290 hours; all 12 finalised tracks do</h2>
<p class="lede">Hours each proposed track needs to make a typical pre-final-year student job-ready, including DSA and about 45 hours of capstone and interview preparation, against LPU's revised 290 hours (170 + 120, at 5 hours a day). Two tracks that fitted the earlier 340 hours are now about 14% over. Hitbullseye planning estimates.</p>
<div class="ch"><div class="lgd"><span><i class="sw" style="background:#00804A"></i>Fits</span><span><i class="sw" style="background:#B87D00"></i>Over, fitted 340 h</span><span><i class="sw" style="background:#D42A1E"></i>Over</span><span><i class="sw" style="background:#8E1B12"></i>Not viable as written</span><span><i class="sw" style="background:#14161B;width:3px"></i>290-hour budget</span></div>{hb}</div>
<div class="sec"><h3 style="font-size:14px">Why most proposed tracks run over</h3>
<table><colgroup><col style="width:34%"><col style="width:66%"></colgroup>
<tr><td class="d">Add-ons on top of a full stack</td><td>Cloud, DevOps and API Lifecycle sit on top of a complete stack in #1, #3, #4 and #6, so DSA or the capstone gets squeezed.</td></tr>
<tr><td class="d">DSA dropped to make room</td><td>Where DSA is an option, students who skip it fail the coding screen that opens most drives.</td></tr>
<tr><td class="d">#3 and #8 not viable as written</td><td>#3 packs four subjects into one track. #8 asks for full stack, GenAI and solutioning in one track; as T12 it fits by sharing its AI content with T11.</td></tr></table></div>
<div class="sec"><h3 style="font-size:14px">The finalised tracks: one 290-hour template for all 12</h3>
<div class="tpl"><div class="phl"><p style="flex:170">Phase 1 · 170 h · 34 days</p><p style="flex:120">Phase 2 · 120 h · 24 days</p></div>
<div class="tb"><div class="tph" style="flex:170">{sg(60,'s-core')}{sg(15,'s-ai')}{sg(95,'s-fnd')}</div><div class="tph" style="flex:120">{sg(65,'s-spc')}{sg(15,'s-ai')}{sg(25,'s-cap')}{sg(15,'s-int')}</div></div>
<div class="tlg"><p><i class="sw s-core"></i>Placement Core 60: DSA 40, SQL 12, CS/Git/Linux 8</p><p><i class="sw s-ai"></i>AI module 15 + 15</p><p><i class="sw s-fnd"></i>Track foundation 95</p>
<p><i class="sw s-spc"></i>Specialisation 65 (includes cloud where used)</p><p><i class="sw s-cap"></i>Deployed capstone 25</p><p><i class="sw s-int"></i>Interview preparation 15</p></div></div>
<p class="small" style="margin-top:8px">Aptitude and soft skills run alongside, outside the 290 hours. A gate test between the phases confirms each student's track and places them in a Higher or Lower performance bucket; the Lower bucket gets an improvement plan and a re-check.</p></div>''')

# ---------- P7-9 cards
K=[('T1','Java Full Stack',1,'From #1 · kept',16,'Azure · 25 h',
'Java / full-stack developer trainee (GenC, ASE, SE and their premium bands)','Cognizant, Capgemini, Accenture, Infosys, TCS, Wipro, HCLTech, LTIMindtree',
'Mass recruiters give LPU its largest offer volume, and full stack plus DSA is what their premium bands test. GenC to GenC Next roughly doubles the offer.<sup>9,10</sup>',
'DSA is no longer an option; it sits in the Core for everyone. Adds a React front end, REST, JPA, JUnit and Docker. Cloud is limited to 25 h of deployment.',
'Deployed full-stack capstone on GitHub · AZ-900 or AWS Cloud Practitioner'),
('T2','.NET Full Stack',1,'New track',6,'AWS · 25 h',
'.NET developer trainee, associate software engineer (.NET), full stack (.NET + Angular)','Microsoft practices of Capgemini, Accenture, Cognizant, Infosys, TCS, Wipro, HCLTech, LTIMindtree; .NET-based BFSI GCCs',
'These practices hire C#/.NET freshers in volume, and Java training only partly fits their rounds. The proposal had no lane for them.',
'Not in the proposal. C#, ASP.NET Core, Angular and SQL, deployed on AWS.',
'Deployed .NET capstone · deployment practical · AWS Cloud Practitioner (optional)'),
('T3','JavaScript Full Stack',1,'From #4 · refocused',8,'Azure · 25 h',
'Front-end, React and MERN full-stack developer trainee','Digital practices of services firms, product start-ups, GCC web teams',
'A medium-volume lane in services firms\' digital practices and start-ups. React is also T1\'s front end, so the skills carry across. As proposed, #4 needed ~440 h, 29% over budget.',
'DevOps, Cloud and "API Lifecycle" add-ons removed. Adds TypeScript, Next.js, testing and basic CI.',
'Deployed full-stack capstone · AZ-900 or AWS Cloud Practitioner'),
('T4','Software Testing &amp; SDET with AI',1,'From #5 · kept',10,'Azure · 12 h',
'SDET, QA automation engineer, test engineer trainee','Testing practices of services firms; product companies and GCCs',
'High, steady fresher demand, and the track came closest to the budget (it fitted the earlier 340 h). Automation and AI-assisted test generation set students apart from manual-QA applicants.',
'Positioned as SDET, not manual QA: Selenium/Playwright, API testing with Postman/RestAssured, tests run in CI.',
'Automation framework on GitHub · ISTQB Foundation'),
('T5','Data Analytics &amp; Engineering',1,'From #10 · two lanes',14,'Engineer lane: Azure · 8 h',
'Business / data analyst, BI developer, data engineer trainee','Mu Sigma, Fractal, Tiger Analytics, LatentView, ZS; Big 4 and GCC data teams',
'Python (28.2%) and SQL (21.6%) are the most requested skills, and data engineering\'s share of postings nearly doubled, from 4.3% to 7.7%.<sup>4</sup>',
'Split into an analyst lane (SQL, Excel, Power BI, Python, statistics; open to non-CSE students) and an engineer lane (Spark, Databricks, Airflow, dbt). ~390 h brought to 290.',
'Dashboard or pipeline capstone · PL-300 or Databricks Data Engineer Associate'),
('T6','Enterprise Platforms',1,'New track',10,'No cloud module',
'Salesforce / ServiceNow developer or admin, SAP associate consultant, implementation engineer','Platform practices of Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4',
'A large fresher intake the proposal did not reach. Its lower coding barrier opens it to BCA and B.Sc students, so it adds offers instead of moving them between tracks.',
'Not in the proposal. Takes over the solutions-engineering aim of #8 and points it at roles that hire in volume.',
'Platform capstone · Salesforce Admin/PD1 or ServiceNow CSA'),
('T7','DSA, DevOps &amp; Cloud',2,'From #3 · rescoped',10,'AWS · ~53 h',
'DevOps / cloud engineer trainee, build &amp; release engineer','Product companies, GCCs and services firms\' cloud practices',
'Employers rank cloud and DevOps among the top skills,<sup>7</sup> and these roles\' coding rounds are DSA-heavy. As proposed, #3 packed four subjects into ~390 h.',
'"API Lifecycle" removed and cloud limited to deployment and hosting. DSA kept at depth (84 h) alongside CI/CD, containers and monitoring.',
'Automated deployment pipeline capstone · AZ-900 or AWS Cloud Practitioner'),
('T8','Cybersecurity &amp; Secure Cloud',2,'From #9 · kept',7,'Azure or AWS · 21 h',
'SOC analyst, VAPT associate, GRC analyst, cloud security trainee','Big 4 (Deloitte, PwC, EY, KPMG), managed security providers, security product firms',
'AI, cloud and cybersecurity are driving IT job demand,<sup>8</sup> and employers rank cyber awareness among the top skills.<sup>7</sup> It fitted the earlier 340 h as proposed; trimmed to 290.',
'Built around named roles and lab work on a cyber range. Cloud content is 21 h on securing deployments.',
'Lab portfolio and incident write-ups · CompTIA Security+'),
('T9','Python Backend &amp; AI Apps',2,'From #2 · restructured',7,'AWS · 25 h',
'Python backend developer, AI application developer trainee','GCCs, product firms and analytics firms building data and AI features',
'Python is the most requested skill (28.2%),<sup>4</sup> but that demand comes from data and AI work, not Django full stack, which has thin campus demand.',
'Python full stack (Django) replaced by backend APIs (FastAPI/Django), SQL and LLM API integration. Feeds T5, T11 and T12.',
'Deployed API and LLM-app capstone · AWS Cloud Practitioner'),
('T10','Product Engineering',3,'From #6 · by assessment',6,'No cloud module',
'SDE / SDE intern / engineer trainee','Amazon, Microsoft, Google, Bosch, Zscaler, other GCCs and product firms',
'Few offers but the highest CTCs, and they shape LPU\'s brand. GCCs\' share of fresher hiring rose from 8% to 11%;<sup>3</sup> their rounds test medium–hard DSA and CS fundamentals.',
'Cloud and API add-ons removed (~410 h to 290). Adds OS, DBMS, networks, low-level design and mock interviews. Entry by assessment, top ~5–8%.',
'Competitive programming record · system-design project'),
('T11','Applied GenAI &amp; Agentic AI Engineering',3,'From #7 · kept · by assessment',3,'AWS · 8 h',
'AI application engineer trainee (RAG, agents, evaluation, LLMOps)','GCCs and product firms with AI teams; services firms\' AI practices',
'Agentic AI is the fastest-rising demand,<sup>6</sup> and about two-thirds of GCC hiring asks for AI, data or automation skills.<sup>3</sup> Fresher seats are few, so entry is by assessment.',
'Python and ML basics required at entry. Adds fine-tuning, open-weight models and LLMOps. Shares about three-quarters of its content with T12.',
'Deployed RAG or agent capstone with evaluations'),
('T12','Forward Deployed Engineering (FDE)',3,'From #8 · kept separate · by assessment',3,'AWS · 8 h',
'Forward-deployed engineer, AI deployment / solutions engineer, customer engineer trainee','AI product companies and start-ups with forward-deployed roles; GCC AI-enablement teams; services firms\' AI and consulting practices',
'Kept as its own track at LPU\'s request. Firms rolling out AI need engineers who can build on a customer\'s data and systems and explain the result. The title is still rare in campus hiring, so batches stay small and entry is by assessment.',
'Rescoped from ~400 h to 290 by sharing about three-quarters of its content with T11. Adds web front ends, data integration, customer discovery and deployment into a customer\'s cloud. Volume solutions roles stay with T6.',
'Partner-organisation capstone, deployed and measured · customer-case interview')]
def card(k):
    c,n,t,o,s,cl,ro,re_,why,ch,pf=k
    return f'''<div class="card"><div class="hd"><span class="code k{t}">{c}</span><span class="nm">{n}</span><div class="meta"><span class="pill">{o}</span><span class="pill">{s}% of cohort</span><span class="pill">Cloud: {cl}</span></div></div>
<div class="bd"><div class="fld"><p class="fk">Target roles</p><p>{ro}</p></div><div class="fld"><p class="fk">Recruiters it prepares for</p><p>{re_}</p></div>
<div class="fld why"><p class="fk">Why it matters</p><p>{why}</p></div><div class="fld"><p class="fk">What changed from the proposal</p><p>{ch}</p></div>
<div class="fld" style="grid-column:1/3"><p class="fk">Proof students leave with</p><p>{pf}</p></div></div></div>'''
grp=[(K[0:4],'Tier 1 · Volume (1 of 2)'),(K[4:8],'Tier 1 · Volume (2 of 2) and Tier 2 · Specialist'),(K[8:12],'Tier 2 · Specialist and Tier 3 · Premium')]
for i,(ks,lab) in enumerate(grp):
    head='<h2>The 12 finalised tracks: why each one matters</h2><p class="lede" style="margin-bottom:0">Each card shows the jobs and recruiters the track aims at, the evidence for it, how it differs from what was proposed, and what students leave with.</p>' if i==0 else f'<h2>The 12 finalised tracks, continued</h2>'
    page(f'<p class="eb">Track by track · {lab}</p>{head}<div class="cards">{"".join(card(k) for k in ks)}</div>')

# ---------- P10 difference & asks
D=[('Placement Core for every student','More students clear the first filter: aptitude, coding and SQL','Online-test clear rate in mass-recruiter drives'),
('Tier 1 aimed at premium bands, plus a ~40 h Tier-Upgrade Sprint','Students move from base to premium bands, roughly doubling those offers','% clearing premium-band rounds · average CTC'),
('T6 Enterprise Platforms (new)','New offers from platform practices, including for BCA and B.Sc students','Offers from platform practices · certification pass rate · non-CSE placement rate'),
('T2 .NET Full Stack (new)','Offers in .NET roles that Java training only partly fitted','Offers into .NET roles · .NET rounds cleared'),
('T7 DSA, DevOps &amp; Cloud (rescoped)','DevOps and cloud roles filled by students who also clear DSA rounds','Coding-round clear rate · offers into DevOps and cloud roles'),
('T10, T11 and T12 by assessment','Focused preparation for high-CTC product, GCC, AI and forward-deployed offers','Offers from product firms and GCCs · CTC of the top decile'),
('AI module in every track','Students who use AI coding tools well and can still code without them','AI module practical · AI-off coding test scores'),
('Deployed capstone and a certification per track','Visible proof of work in a market with few entry-level postings','Capstones deployed · certification pass rate')]
rows=''.join(f'<tr><td class="d">{a}</td><td>{b}</td><td class="mute">{c}</td></tr>' for a,b,c in D)
page(f'''<p class="eb">Outcomes</p><h2>The difference it makes, and how we will measure it</h2>
<p class="lede">These are the effects we expect. Each is measured against the previous batch, so LPU can see what moved and by how much.</p>
<table><colgroup><col style="width:30%"><col style="width:38%"><col style="width:32%"></colgroup><tr><th>Change</th><th>Expected difference</th><th>Measure (vs previous batch)</th></tr>{rows}</table>
<div class="sec"><h2 style="font-size:16px">What we need from the Training &amp; Placement Office</h2>
<ol class="asks">
<li><span><b>Two to three seasons of DCS drive data:</b> company, role and band, offers made, test pattern and JD skills. We will use it to size each track by the offers it leads to.</span></li>
<li><span><b>Introductions to 8–10 anchor recruiters</b> to review the track outcomes, especially the premium-band targets.</span></li>
<li><span><b>A slot to run the Placement Core diagnostic,</b> which sets each student's baseline and places them in a track.</span></li>
<li><span><b>The drive calendar,</b> so Phase 2 ends just before the final-year drive season.</span></li>
<li><span><b>Each batch's cloud, Azure or AWS,</b> and student lab accounts. We have set a default for each track.</span></li>
</ol></div>''')

# ---------- P11 sources
SR=[('LPU Placements (official)','https://www.lpu.in/placements'),
('LPU CSE placement report (PDF)','https://www.lpu.in/schools/common-assets/images/computer-science-engineering/pdf/cse-placement-report.pdf'),
('foundit insights tracker, July 2026: fresher hiring shares, GCC hiring','https://www.foundit.in/career-advice/foundit-insights-tracker-july-2026/'),
('Careers360: Tech hiring India 2026 (PrepNPlaced data): skills, entry-level share, data engineering','https://news.careers360.com/tech-hiring-india-2026-entry-senior-level-jobs-data-engineering-share-doubles-freshers-experienced-linkedin-naukri-job-posting'),
('Business Today: India\'s fresher hiring is no longer just an IT story (Aug 2026)','https://www.businesstoday.in/jobs/story/ai-gccs-and-a-changing-job-market-indias-fresher-hiring-is-no-longer-just-an-it-story-whos-driving-the-shift-547654-2026-08-06'),
('Business Today: Agentic AI engineers emerge as the hottest tech hire (Sep 2026)','https://www.businesstoday.in/jobs/story/ai-job-shift-agentic-ai-engineers-emerge-as-the-hottest-tech-hire-demand-up-260-percent-553968-2026-09-08'),
('Careers360: AI, data and digital skills drive fresher hiring (TeamLease EdTech)','https://news.careers360.com/ai-data-digital-skills-fresher-hiring-degree-screening-proof-of-work-adaptability-teamlease-edtech-report-india'),
('YourStory: AI, cloud and cybersecurity driving IT jobs demand (foundit, May 2026)','https://www.yourstory.com/2026/05/ai-cloud-and-cybersecurity-driving-it-jobs-demand-says-foundit-report'),
('Cognizant: GenC program revamp','https://careers.cognizant.com/india-en/pathways-and-programs/genc-program-revamp/'),
('GUVI: Cognizant GenC Next recruitment process','https://www.guvi.in/blog/cognizant-genc-next-recruitment-process/'),
('Careers360: LPU 2025 placements, 1,700+ offers','https://news.careers360.com/lpu-placements-2025-btech-ece-student-grabs-rs-1-02-crore-package-1700-get-job-offers')]
li=''.join(f'<li><b>{i}</b><span>{E(t)}<br><span class="u">{u}</span></span></li>' for i,(t,u) in enumerate(SR,1))
page(f'''<p class="eb">Sources and caveats</p><h2>Sources</h2>
<p class="lede" style="margin-bottom:4px">Superscript numbers in this document refer to these sources.</p>
<ol class="srcl">{li}</ol>
<div class="sec"><h2 style="font-size:16px">Caveats</h2>
<p class="mute" style="font-size:11px;margin-top:6px">• Market figures come from 2026 press coverage of foundit, PrepNPlaced and TeamLease EdTech reports. Their samples differ, so read them as direction rather than precise measures.</p>
<p class="mute" style="font-size:11px;margin-top:6px">• LPU figures come from public and aggregator sources, which don't always agree. Recruiter-segment weights and the cohort mix are working assumptions until DCS drive data confirms them.</p>
<p class="mute" style="font-size:11px;margin-top:6px">• Hour estimates for the proposed tracks are Hitbullseye planning estimates for a typical pre-final-year student, to be recalibrated after the Phase 1 diagnostic.</p>
<p class="mute" style="font-size:11px;margin-top:6px">• Full detail is in the three supporting documents: the Track Review, the 290-hour Feasibility Review and the Cloud Scope Addendum.</p></div>''')

N=len(pages)
FT='Technical training tracks: proposed vs finalised · Hitbullseye for LPU · December 2026'
body=''.join(f'<section class="pg">{p}<div class="ft"><span>{FT}</span><span>{i} / {N}</span></div></section>' for i,p in enumerate(pages,1))
out=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Technical training tracks: proposed vs finalised</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap">
<style>{CSS}</style></head><body>{body}</body></html>'''
import sys
open(sys.argv[1],'w',encoding='utf-8').write(out)
print(N,'pages')
