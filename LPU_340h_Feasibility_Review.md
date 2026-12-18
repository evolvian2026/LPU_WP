# LPU Training Delivery Scope & Track Feasibility Review (340 hours)

**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)
**Date:** December 2026
**Delivery model:** 340 instructional hours per track, in two phases: **Phase 1: 200 h** and **Phase 2: 140 h**
**Companion to:** *LPU Technical Training Mandate: Track Review* (`LPU_Track_Review.md`) and *Addendum: Cloud Scope (Deployment-Focused): Azure or AWS* (`LPU_Cloud_Deployment_Addendum.md`)

---

## 1. Bottom line

**340 hours is enough to make a fresher job-ready for one job lane. It is not enough for the multi-stack bundles in the original list.**

| Of the 10 original tracks | Count | Tracks |
|---|---|---|
| Fit 340 h as proposed | **2** | #5 QA/SDET, #9 Cybersecurity |
| Fit only after trimming or refocusing | **6** | #1 Java FS, #2 Python FS, #4 MERN, #6 Adv. DSA, #7 GenAI, #10 Data |
| Not viable in 340 h as proposed | **2** | #3 DSA + DevOps + Cloud + API, #8 Forward Deployed & Solutions |

The overload has the same cause every time: **Cloud + DevOps + API Lifecycle is added on top of a complete stack**, and tracks that drop DSA to make room fail the coding screen.

**Recommendation:** adopt the **revised portfolio of 12 tracks**. Each one is designed to fit exactly 200 h + 140 h, with a shared technical core in Phase 1 and a capstone plus interview block in Phase 2. #3 stays, rescoped as **T7 DSA, DevOps & Cloud**. #8 stays as a separate track at LPU's request, rescoped as **T12 Forward Deployed Engineering (FDE)**: it fits 340 h by sharing about three-quarters of its content with **T11 Applied GenAI & Agentic AI Engineering**. Every track includes a mandatory **30 h AI Literacy & AI-Assisted Engineering module** (15 h per phase) inside the 340 h. Pilot the new and rescoped tracks (T2 .NET, T6 Enterprise Platforms, T7 DSA, DevOps & Cloud) in smaller batches. Add a short **Tier-Upgrade Sprint** before the drives, the most direct lever on average CTC.

---

## 2. How feasibility was assessed

For each track, the hours were estimated for a student starting at the typical LPU pre-final-year level to reach **fresher job-ready**: able to clear the recruiter's coding and technical rounds, plus one deployed capstone. Every track includes:
- **DSA to the easy–medium level** (~45 h at minimum), since every mass recruiter tests coding.
- **~45 h for a capstone, mock interviews and certification prep.**

**Load = hours required ÷ 340.** Anything above ~105% cannot be delivered at depth in 340 h. Something gets skimmed, and it is usually DSA or projects, which are exactly what recruiters screen on.

*These are Hitbullseye planning estimates for instructional hours. They assume students also do roughly one hour of self-practice per instructional hour on coding-heavy content.*

### Assumptions
1. **Aptitude, verbal and soft skills sit outside the 340 h**, delivered as a parallel placement-readiness stream. If they must come out of the 340 h, each track loses ~40 h of Phase 1 track content (see §6).
2. The 340 h are instructor-led sessions with labs, not self-paced content.
3. Phase 2 finishes before the final-year campus drive season starts.
4. **Cloud content is deployment-focused and runs on Azure or AWS**, chosen for each batch. Hours and outcomes are the same on both (see the cloud scope addendum).
5. **The 30 h AI module sits inside the 340 h**, not on top. §4.4 shows which blocks were trimmed to make room.

---

## 3. The original 10 tracks against 340 hours

| # | Original track | Hours needed | Load | Feasibility | Why |
|---|---|---|---|---|---|
| 1 | Java Full Stack + (DSA / Cloud) | ~405 | 119% | **Overloaded** | Core Java 70 + DSA 100 + SQL 25 + front end 70 + Spring Boot 80 + Git/Docker 15 + capstone/mocks 45. If students pick "Cloud" instead of DSA, it fits (~345) but fails the coding screens. |
| 2 | Python Full Stack + (DSA / Cloud) | ~365 | 107% | **Slightly overloaded** | Python 50 + DSA 100 + SQL 25 + front end 60 + Django/FastAPI 70 + deploy 15 + capstone/mocks 45. It fits after trimming, but leads to the weakest fresher market of the development tracks. |
| 3 | DSA + DevOps + Cloud + API Lifecycle | ~390 | 115% | **Not viable as proposed** | It needs a language first (50) before DSA 100, then DevOps 110 + Cloud 60 + API 25 + capstone/mocks 45. Rescoped (API Lifecycle out, DevOps and cloud cut to deployment essentials) it fits: see T7 in §4.2. |
| 4 | MERN + DevOps + Cloud + API Lifecycle | ~440 | 129% | **Heavily overloaded** | MERN 160 + DevOps 80 + Cloud 50 + API 25 + capstone/mocks 45 = 360 *with no DSA*. Adding the DSA minimum (80) gives 440. |
| 5 | QA Automation & SDET using AI | ~330 | 97% | **Fits** | Testing fundamentals 20 + Java 50 + Selenium/Playwright 70 + frameworks 30 + API testing 30 + CI 15 + performance/mobile 10 + AI testing 15 + DSA 45 + capstone/mocks 45. |
| 6 | Adv. DSA + System Design + Cloud + API | ~410 | 121% | **Overloaded** | Language 30 + DSA (basic → advanced) 170 + CS fundamentals 35 + system design 55 + Cloud 50 + API 25 + mocks/project 45. Without Cloud/API it is ~335 and fits. |
| 7 | Applied GenAI & Agentic AI | ~350 | 103% | **Tight; needs an entry gate** | Python 50 + math 20 + ML 50 + DL/NLP 30 + LLM/RAG/agents 90 + LLMOps 20 + DSA 45 + capstone/mocks 45. It only works for students who arrive comfortable in Python. |
| 8 | Forward Deployed & Solutions Eng. | ~400+ | 118%+ | **Not viable** | Full stack 150 + GenAI 90 + cloud 40 + DSA 45 + solutioning/customer skills 30 + capstone/mocks 45. The role also assumes experience that hours alone can't supply. |
| 9 | Cybersecurity & Secure Cloud | ~330 | 97% | **Fits (scoped)** | Networking 40 + Linux/scripting 25 + security fundamentals 30 + SOC/SIEM 35 + VAPT 50 + cloud security 40 + GRC/IR 20 + DSA 45 + capstone/mocks 45. Deeper "secure cloud" content would push it over. |
| 10 | Data Engineering & Analytics | ~390 | 115% | **Overloaded** | Python + data libraries 60 + SQL 30 + statistics 20 + BI 70 + Spark 40 + cloud data platform 40 + orchestration 20 + modelling 20 + DSA 45 + capstone/mocks 45. Two jobs in one track. |

**Pattern:** the tracks that fit (#5, #9) are the ones organised around **one job**. The overloaded ones bundle **two jobs** (#10), or a **stack plus an operations discipline** (#1, #4, #6 with Cloud/DevOps/API).

---

## 4. The revised portfolio: designed to 200 h + 140 h

### 4.1 One template for every track

| Block | Phase | Hours | Contents |
|---|---|---|---|
| **Technical Placement Core** (shared) | 1 | **70** | DSA fundamentals in the track's language (45), SQL & DBMS (15), CS fundamentals, Git & Linux (10) |
| **AI Literacy** (AI module, part 1) | 1 | **15** | How LLMs work and fail, prompting for engineering work, AI assistants in the IDE, responsible use (§4.2) |
| **Track foundation** | 1 | **115** | The language and base stack of the job lane |
| **Track specialisation** | 2 | **80** | Job-specific depth (including the shared 30 h Cloud Deployment Essentials module, on Azure or AWS, in the development tracks) |
| **AI-Assisted Engineering** (AI module, part 2) | 2 | **15** | Agentic coding with Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity on the track's own codebase, run just before and into the capstone (§4.2) |
| **Capstone** | 2 | **30** | One deployed, reviewable project on GitHub |
| **Interview & certification readiness** | 2 | **15** | Mock technical interviews, company-pattern tests, certification prep |
| **Total** | | **340** | Phase 1 = 200, Phase 2 = 140 |

**Phase gate:** an assessment at the end of Phase 1 re-sorts students before Phase 2: up into a premium track, across to a better-fit lane, or into the Lower performance bucket with an improvement plan and a re-check in week 6 of Phase 2. The rubrics for each track and phase are in a separate document, *Evaluation rubrics and performance buckets*, with Excel score sheets.

### 4.2 The AI Literacy & AI-Assisted Engineering module (30 h, every track)

Mandatory in all 12 tracks and **inside the 340 h**: 15 h in Phase 1 and 15 h in Phase 2. Phase 1 builds AI literacy while students learn their stack; Phase 2 teaches agentic coding workflows with Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity on the track's own codebase, so students use them on the capstone. It replaces the few hours of "AI-assisted development" that used to sit inside the Core.

| Part | Block | Hours | What students can do by the end |
|---|---|---|---|
| **Part 1: AI Literacy** (Phase 1) | How LLMs work, and where they fail | 3 | Explain tokens, context windows and why models hallucinate; spot a confident wrong answer |
|  | Prompting and context for engineering work | 3 | Write task specs with constraints, examples and acceptance criteria |
|  | AI as a tutor, not a shortcut | 2 | Use AI to explain code and generate practice problems, while DSA practice and tests stay AI-off |
|  | AI assistants in the IDE | 4 | Use completion, chat and inline edits; read, test and correct what the assistant writes |
|  | Responsible use | 3 | Keep private data and secrets out of prompts, respect licences and academic-integrity rules, and check generated code for security flaws |
| **Part 2: AI-Assisted Engineering** (Phase 2, on the track's codebase) | Agentic coding tools | 3 | Set up Claude Code, Codex and Google Antigravity with scoped permissions and a project instruction file (AGENTS.md / CLAUDE.md) |
|  | Plan → build → verify | 4 | Give an agent a spec, review its plan and diff, and use tests as the guardrail before accepting a change |
|  | Git workflow with agents | 2 | Work in branches and small commits; open and review pull requests for AI-written changes |
|  | Agent work for the track | 3 | For example: test generation and repair (T4), Dockerfile and pipeline changes (T7), SQL and notebooks (T5), Apex and flows (T6), log triage (T8), MCP tool connections (T11), changes to an unfamiliar customer codebase (T12) |
|  | Risks and limits | 2 | Handle secrets, prompt injection, invented dependencies, cost and rate limits; know when not to use an agent |
|  | Practical assessment | 1 | A timed task on an unfamiliar repository with an agent, graded on correctness, tests and the student's review notes |
| **Total** | | **30** | |

**Delivery rules**

- **AI-off where recruiters are AI-off.** Campus coding tests and DSA interviews are proctored without AI. DSA practice, Core assessments and mock coding rounds stay AI-off; the module teaches when AI helps and when it must not be used.
- **The capstone uses agents openly.** Students keep short review notes on AI-written changes in the repository, so recruiters can see how they work with AI, not only what they built.
- **Teach workflows, not one product.** The tools change every few months. Labs are written so each one runs on any of the three tools, and the tool list is refreshed before each cycle.

### 4.3 Track-by-track hour plans

**T1 Java Full Stack**: *Volume*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · Core Java & OOP 55 · HTML/CSS/JavaScript 35 · React 25
- **Phase 2 (140):** Spring Boot, JPA, REST, Security & microservices intro 50 · Cloud Deployment Essentials (Azure or AWS) 30 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview/cert 15
- *Front end:* React by default; Angular where the anchor recruiters ask for it. C#/.NET is covered by the separate T2 track.

**T2 .NET Full Stack** *(new)*: *Volume*
- **Phase 1 (200):** Core (DSA in C#) 70 · **AI Literacy** (module part 1) 15 · C# & .NET fundamentals (OOP, collections, LINQ, async/await) 55 · HTML/CSS/JavaScript & TypeScript 35 · Angular 25
- **Phase 2 (140):** ASP.NET Core (Web API, MVC basics), Entity Framework Core, Identity/JWT & xUnit testing 50 · Cloud Deployment Essentials on **AWS** 30 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview 15
- *Cloud:* AWS, as specified for this track. Students run ASP.NET Core on Elastic Beanstalk's .NET platform and as .NET containers on ECS (Fargate), write functions on Lambda's managed .NET runtime, host the Angular build on S3, keep data on RDS (SQL Server Express or PostgreSQL) and send logs to CloudWatch.
- *Target roles:* .NET developer trainee, associate software engineer (.NET), full stack developer (.NET + Angular) in services firms' Microsoft practices and .NET-based enterprise GCCs.

**T3 JavaScript Full Stack (MERN + TypeScript)**: *Volume*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · JavaScript & TypeScript 45 · HTML/CSS 15 · React 55
- **Phase 2 (140):** Node/Express 30 · MongoDB + PostgreSQL 15 · testing 5 · Cloud Deployment Essentials (Azure or AWS) 30 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview/cert 15
- *Next.js* is an elective outside the 340 h.

**T4 Software Testing & SDET with AI**: *Volume*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · Java for testers 35 · testing fundamentals & agile 15 · Selenium/Playwright web automation 65
- **Phase 2 (140):** framework design (POM, TestNG/BDD) 30 · API testing (Postman, RestAssured) 30 · CI/CD & cloud test environments (Azure or AWS) 15 · performance & mobile basics 5 · **AI-Assisted Engineering**, centred on AI test generation and maintenance 15 · capstone 30 · ISTQB/interview 15
- *AI testing:* the module's Phase 2 part takes over the former 10 h "AI-assisted testing" block, so this track gives up only 20 h of other content.

**T5 Data Analytics & Engineering (two lanes, shared Phase 1)**: *Volume*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · Python for data 35 · advanced SQL 30 · statistics 15 · Excel & Power BI 35
- **Phase 2, Analyst lane (140):** Power BI/DAX depth 30 · analytics cases & storytelling 15 · Python analytics 20 · ML for analysts 15 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · PL-300/interview 15
- **Phase 2, Engineer lane (140):** data modelling & warehousing 15 · Spark/PySpark 30 · Databricks with a cloud data lake 20 · cloud for data pipelines 10 · Airflow/dbt 5 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · Databricks/interview 15

**T6 Enterprise Platforms & Solutions Consulting** *(new)*: *Volume*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · Java/OOP 35 · web & JavaScript basics 20 · CRM/ITSM business processes 15 · Salesforce admin & declarative build 45
- **Phase 2 (140):** **one** platform lane chosen by recruiter pipeline: Salesforce developer (Apex, LWC) *or* ServiceNow (admin + scripting) 60 · integrations/APIs 10 · consulting & solutioning skills 10 · **AI-Assisted Engineering**, including the platforms' own AI (Agentforce, Now Assist) 15 · capstone 30 · certification 15
- *SAP only if a delivery partner provides system access.*

**T7 DSA, DevOps & Cloud** *(rescoped #3)*: *Specialist*
- **Phase 1 (200):** language refresher (Python or Java) 20 · DSA, fundamentals to intermediate, 80 · SQL & CS fundamentals (OS, networks) 20 · **AI Literacy** (module part 1) 15 · Linux & shell scripting 30 · Git & CI fundamentals 10 · Docker 25
- **Phase 2 (140):** advanced DSA & mock coding rounds 15 · cloud deployment foundations (identity, VMs, storage, managed database) 15 · container registry & hosting 20 · managed app platform & serverless 10 · CI/CD to the cloud 10 · monitoring & release practices 10 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · certification/interview 15
- *What was cut from #3 to fit:* API Lifecycle (API work sits inside the development tracks), infrastructure administration and cloud architecture. Cloud is deployment-focused, on Azure or AWS chosen per batch (~65 h in all).
- *Entry:* comfortable in one programming language. DSA gets 95 h, about twice the standard Core's 45, because the target employers' coding rounds are DSA-heavy.
- *Target roles:* DevOps / cloud engineer trainee and build & release engineer at product companies, GCCs and services firms' cloud practices.
- *Certifications:* AZ-900 or AWS Cloud Practitioner; AZ-204 or AWS Developer – Associate as a stretch. Kubernetes and Terraform are electives outside the 340 h.

**T8 Cybersecurity & Secure Cloud**: *Specialist*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · networking 35 · Linux & scripting 20 · security fundamentals (crypto, threats, OWASP) 25 · SOC & SIEM 35
- **Phase 2 (140):** VAPT (web & network) 40 · securing cloud deployments (Azure or AWS) 25 · GRC & incident response 15 · **AI-Assisted Engineering**, including AI-assisted log triage and the security risks of AI agents 15 · capstone (SOC lab / CTF) 30 · Security+/interview 15

**T9 Python Backend & AI Applications**: *Specialist*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · Python 45 · advanced Python & OOP 15 · web basics 15 · Django/FastAPI 40
- **Phase 2 (140):** REST, auth & ORM depth 20 · LLM API integration & RAG basics 25 · async tasks & testing 5 · Cloud Deployment Essentials (Azure or AWS) 30 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview 15

**T10 Product Engineering (Advanced DSA + System Design)**: *Premium, entry by assessment*
- **Phase 1 (200):** C++/Java 25 · DSA, fundamentals to advanced, 115 · CS fundamentals (OS, DBMS, CN, OOP) 30 · SQL 15 · **AI Literacy** (module part 1) 15
- **Phase 2 (140):** advanced DSA & competitive programming 45 · LLD/OOD 25 · HLD basics 20 · **AI-Assisted Engineering** (module part 2) 15 · capstone 20 · mocks 15
- *Phase 1 replaces the standard Core with a deeper version.* DSA practice and mocks stay AI-off, as product-company coding rounds are.

**T11 Applied GenAI & Agentic AI Engineering**: *Premium, entry by assessment*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · advanced Python & data libraries 25 · math for ML 15 · ML fundamentals 45 · deep learning & transformers 30
- **Phase 2 (140):** LLM APIs & prompting 10 · RAG & vector databases 20 · agents & tool use 20 · evals & guardrails 10 · fine-tuning, open-weight models & LLMOps 10 · deploying AI apps on Azure or AWS 10 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview 15
- *Python fluency is an entry requirement.* The AI module here goes further into MCP and tool connections, which the agents block builds on.

**T12 Forward Deployed Engineering (FDE)** *(kept as a separate track at LPU's request)*: *Premium, entry by assessment*
- **Phase 1 (200):** Core 70 · **AI Literacy** (module part 1) 15 · advanced Python & data libraries 25 · ML fundamentals (applied) 35 · deep learning & transformers (applied) 20 · web front ends for AI apps (React, TypeScript) 20 · data integration (SQL, APIs, files) 15
- **Phase 2 (140):** LLM APIs & prompting 10 · RAG & vector databases 15 · agents, tool use & integrations 15 · evals & guardrails 10 · forward-deployed engineering practice 20 · deploying into the customer's cloud (Azure or AWS) 10 · **AI-Assisted Engineering** (module part 2) 15 · capstone 30 · interview 15
- *Shared with T11:* 260 of 340 h are the same modules (Core, AI module, Python, LLM APIs, evaluation, capstone format, interview block), plus most of ML, deep learning, RAG and agents: about three-quarters of the track. T12 drops math for ML, deep-learning depth and fine-tuning, and adds front ends, data integration, customer discovery and deployment into a customer's environment. As proposed, #8 needed ~400 h because it carried a full stack *and* GenAI; T12 keeps only the front-end layer a prototype needs.
- *Entry:* Python fluency plus a short problem-solving and communication interview, on the same selection test as T11. Solutions, implementation and pre-sales roles that hire in volume stay with T6.

### 4.4 Where the 30 hours came from

Protected in every track: the 70 h Core (or the deeper DSA block in T7 and T10, trimmed by 5 h at most), the capstone, interview prep and the 30 h cloud module in the development tracks. Each track gives up 15 h of foundation in Phase 1 and 15 h of specialisation in Phase 2, in 5 h steps.

| Track | Phase 1 (−15 h) | Phase 2 (−15 h) |
|---|---|---|
| T1 Java | Core Java −5 · HTML/CSS/JS −5 · React −5 | Spring Boot & microservices 65 → 50 |
| T2 .NET | C# & .NET −5 · web & TypeScript −5 · Angular −5 | ASP.NET Core, EF Core & testing 65 → 50 |
| T3 JavaScript | JS & TS −5 · HTML/CSS −5 · React −5 | Node −5 · databases −5 · testing −5 |
| T4 SDET | Java −5 · testing fundamentals −5 · Selenium/Playwright −5 | Former AI-assisted testing (10) folded into the module · performance & mobile −5 |
| T5 Data | Python −5 · statistics −5 · Excel & Power BI −5 | Analyst: Power BI −5 · cases −5 · Python analytics −5. Engineer: modelling −5 · Spark −5 · Airflow/dbt −5 |
| T6 Enterprise Platforms | Java −5 · web & JS −5 · Salesforce admin −5 | Platform lane −10 · integrations −5 |
| T7 DSA, DevOps & Cloud | Language refresher −10 · Git & CI −5 (agent labs give Git practice) | Advanced DSA −5 · cloud foundations −5 · CI/CD −5 |
| T8 Cybersecurity | Networking −5 · Linux −5 · security fundamentals −5 | VAPT −10 · GRC & IR −5 |
| T9 Python & AI | Python −5 · advanced Python −5 · web basics −5 | REST/ORM −5 · LLM & RAG −5 · async & testing −5 |
| T10 Product Engineering | C++/Java −5 · DSA −5 · CS fundamentals −5 | Advanced DSA −5 · LLD −5 · HLD −5 |
| T11 GenAI | Advanced Python −5 · math −5 · ML −5 | LLM APIs −5 · RAG −5 · agents −5 |
| T12 FDE | Advanced Python −5 · ML −5 · web front ends −5 | RAG −5 · agents −5 · forward-deployed practice −5 |

**Every revised track totals 340 h (200 + 140)**, with DSA, the AI module, a capstone and interview prep in each.

---

## 5. Final recommendation: original vs revised

| Original track | Fits 340 h? | Revised track | Fits 340 h? | Change |
|---|---|---|---|---|
| 1 Java FS + (DSA / Cloud) | ✗ 119% | **T1 Java Full Stack** | ✓ 340 | DSA mandatory via Core; cloud becomes a 30 h deployment module on Azure or AWS |
| 2 Python FS + (DSA / Cloud) | ~ 107% | **T9 Python Backend & AI Apps** | ✓ 340 | Repositioned toward AI integration, where Python demand is |
| 3 DSA + DevOps + Cloud + API | ✗ not viable as proposed | **T7 DSA, DevOps & Cloud** *(rescoped)* | ✓ 340 | API Lifecycle out; DevOps and cloud cut to deployment; DSA kept at depth |
| 4 MERN + DevOps + Cloud + API | ✗ 129% | **T3 JavaScript Full Stack** | ✓ 340 | DevOps/Cloud/API add-on removed; DSA added |
| 5 QA/SDET using AI | ✓ 97% | **T4 Software Testing & SDET** | ✓ 340 | Kept; sequenced into the phase template |
| 6 Adv. DSA + SD + Cloud + API | ✗ 121% | **T10 Product Engineering** | ✓ 340 | Cloud/API removed; entry by assessment |
| 7 GenAI & Agentic AI | ~ 103% | **T11 Applied GenAI & Agentic AI Engineering** | ✓ 340 | Python entry gate; adds fine-tuning and LLMOps |
| 8 Forward Deployed & Solutions | ✗ not viable | **T12 Forward Deployed Engineering** *(kept separate, rescoped)* | ✓ 340 | Shares ~75% with T11; full stack cut to a front-end layer; volume solutions roles go to T6 |
| 9 Cybersecurity & Secure Cloud | ✓ 97% | **T8 Cybersecurity & Secure Cloud** | ✓ 340 | Kept; cloud security scoped to securing deployments (25 h) |
| 10 Data Eng. & Analytics | ✗ 115% | **T5 Data Analytics & Engineering** | ✓ 340 | Shared Phase 1, two Phase 2 lanes |
| (none) | n/a | **T2 .NET Full Stack** *(new)* | ✓ 340 | New volume lane for .NET practices; deployed on AWS |
| (none) | n/a | **T6 Enterprise Platforms** *(new)* | ✓ 340 | New volume lane |

**Result:** feasible tracks go from **2 of 10 to 12 of 12**, and every student gets DSA, a deployed capstone and interview prep inside the 340 h.

---

## 6. New tracks and add-ons that measurably improve placements

| Addition | What it changes | Metric to track (baseline against the previous batch) | Expected impact |
|---|---|---|---|
| **T2 .NET Full Stack** | Serves the C#/.NET fresher roles in services firms' Microsoft practices and .NET-based enterprise GCCs, which Java training only partly fits. Deployed on AWS | Offers into .NET roles · share of .NET drive rounds cleared | **Medium–high:** size the track with DCS drive data |
| **T6 Enterprise Platforms & Solutions Consulting** | Opens the Salesforce/ServiceNow practice hiring at Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4, with a lower coding barrier | Certification pass rate (Salesforce Admin/PD1, ServiceNow CSA) · offers from platform practices · placement rate of non-CSE students | **High:** adds offers rather than redistributing them |
| **T7 DSA, DevOps & Cloud** *(rescoped #3)* | Keeps #3's intent but fits it to 340 h: DSA at depth for coding rounds, plus deployment-focused DevOps on Azure or AWS | Coding-round clear rate · certification pass rate (AZ-900/AWS Cloud Practitioner) · offers into DevOps and cloud roles | **High** |
| **Tier-Upgrade Sprint** *(add-on, ~40 h, not a track)* | A short pre-drive programme run just before the drives, aimed at premium-band tests (GenC Next/Pro, Infosys DSE/SP, TCS Digital/Prime, Accenture AASE, Capgemini Senior Analyst) | % of students clearing premium-band rounds · average CTC | **Highest on average CTC:** a band move roughly doubles a fresher offer |

The list is capped at 12 tracks; T11 and T12 share most of their content and one trainer pool. More would stretch the supply of specialist trainers and the lab set-up past what can be delivered well in the first cycle.

---

## 7. Conditions for delivering 340 h well

1. **Keep aptitude, verbal and soft skills outside the 340 h.** If they must sit inside, take them from Phase 1 track foundation (130 → ~90 h) and accept shallower stack depth. Don't cut DSA, the capstone or mocks.
2. **Self-practice:** plan ~1 h of practice per instructional hour for coding-heavy blocks, tracked on a practice platform with weekly contests.
3. **Timing:** run Phase 1 in the pre-final year and Phase 2 so it **ends before the final-year drive season**. Hold the phase-gate assessment between them.
4. **Entry gates:** T10 by assessment, sized at ~5–8% of the cohort. T11 and T12 share one selection test and are sized at ~3% each; both need Python fluency, and T12 adds a short communication interview.
5. **Batch size and labs:** ≤ 60 per batch. Labs needed: student cloud accounts with spending limits on the batch's chosen cloud, Azure or AWS (T1, T3, T4, T5, T7, T8, T9, T11, T12; AWS for T2), free Salesforce/ServiceNow developer instances (T6), a cyber range (T8).
6. **Trainer supply:** T6, T11 and T12 have the scarcest trainers. Pilot them with smaller batches in the first cohort and scale on results. T11 and T12 share their common modules, so one AI trainer pool can serve both, with a forward-deployed practitioner for T12's customer-facing modules.
7. **AI tool access:** every student needs accounts on the module's tools (Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity). Arrange institutional seats or credits before Phase 1, and keep each lab runnable on any one of the three so a batch isn't blocked if a tool is unavailable.
8. **AI-off assessment:** keep DSA practice, the Core assessments and mock coding rounds AI-off, matching proctored campus tests, and assess agent use separately through the module's practical.
9. **Track outcomes by band**, not only by placement %: offers per band, premium-band clear rate, certification pass rate and CTC uplift for each track.

### Caveats
- Hour estimates are planning estimates for a typical pre-final-year student. Recalibrate them after the Phase 1 diagnostic.
- Recruiter-segment weights and cohort sizes still need validating against LPU Division of Career Services drive data (see the Track Review, §7).
