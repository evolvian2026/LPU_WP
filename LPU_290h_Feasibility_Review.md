# LPU Training Delivery Scope & Track Feasibility Review (290 hours)

**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)
**Date:** December 2026
**Delivery model (LPU's revised hours):** 290 instructional hours per track, in two phases at **5 hours a day**: **Phase 1: 170 h** (34 teaching days) and **Phase 2: 120 h** (24 teaching days). This replaces the earlier 340 h model (200 h + 140 h).
**Companion to:** *LPU Technical Training Mandate: Track Review* (`LPU_Track_Review.md`) and *Addendum: Cloud Scope (Deployment-Focused): Azure or AWS* (`LPU_Cloud_Deployment_Addendum.md`)

---

## 1. Bottom line

**290 hours is still enough to make a fresher job-ready for one job lane, at less depth than 340. It is far from enough for the multi-stack bundles in the original list.**

| Of the 10 original tracks | Count | Tracks |
|---|---|---|
| Fit 290 h as proposed | **0** | #5 QA/SDET and #9 Cybersecurity fitted 340 h but are about 14% over 290 h |
| Fit only after trimming or refocusing | **8** | #1 Java FS, #2 Python FS, #4 MERN, #5 QA/SDET, #6 Adv. DSA, #7 GenAI, #9 Cybersecurity, #10 Data |
| Not viable in 290 h as proposed | **2** | #3 DSA + DevOps + Cloud + API, #8 Forward Deployed & Solutions |

The overload has the same cause every time: **Cloud + DevOps + API Lifecycle is added on top of a complete stack**, and tracks that drop DSA to make room fail the coding screen. The cut from 340 h to 290 h makes this sharper: there is no slack left for add-ons.

**Recommendation:** keep the **revised portfolio of 12 tracks**, now re-planned to exactly 170 h + 120 h. Every track keeps the shared technical core in Phase 1, the mandatory **30 h AI Literacy & AI-Assisted Engineering module** (15 h per phase) and a capstone plus interview block in Phase 2. The 50 hours come out of the Placement Core (−10), the track foundation (−20), the specialisation and cloud (−15) and the capstone (−5). #3 stays, rescoped as **T7 DSA, DevOps & Cloud**. #8 stays as a separate track at LPU's request, rescoped as **T12 Forward Deployed Engineering (FDE)**, sharing about three-quarters of its content with **T11 Applied GenAI & Agentic AI Engineering**. Pilot the new and rescoped tracks (T2 .NET, T6 Enterprise Platforms, T7 DSA, DevOps & Cloud) in smaller batches. The short **Tier-Upgrade Sprint** before the drives matters more now: it is the most direct lever on average CTC, and it adds back practice that the shorter phases lose.

---

## 2. How feasibility was assessed

For each track, the hours were estimated for a student starting at the typical LPU pre-final-year level to reach **fresher job-ready**: able to clear the recruiter's coding and technical rounds, plus one deployed capstone. Every track includes:
- **DSA to the easy–medium level** (~45 h at minimum, or 40 h in class with structured self-practice), since every mass recruiter tests coding.
- **~40–45 h for a capstone, mock interviews and certification prep.**

**Load = hours required ÷ 290.** Anything above ~105% cannot be delivered at depth in 290 h. Something gets skimmed, and it is usually DSA or projects, which are exactly what recruiters screen on.

*These are Hitbullseye planning estimates for instructional hours. The hour estimates per track are unchanged from the 340 h review; only the budget has changed.*

### Assumptions
1. **Aptitude, verbal and soft skills sit outside the 290 h**, delivered as a parallel placement-readiness stream. If they must come out of the 290 h, each track loses ~40 h of Phase 1 track content (see §7).
2. The 290 h are instructor-led sessions with labs, not self-paced content: **5 one-hour lectures a day, six days a week** (Monday to Saturday), so Phase 1 runs about six weeks (34 teaching days) and Phase 2 four weeks (24 teaching days).
3. Phase 2 finishes before the final-year campus drive season starts.
4. **Cloud content is deployment-focused and runs on Azure or AWS**, chosen for each batch. Hours and outcomes are the same on both (see the cloud scope addendum).
5. **The 30 h AI module sits inside the 290 h**, not on top, and is not cut: it is LPU's mandate.
6. At 5 class hours a day, realistic self-practice is **1–2 hours a day**, not one hour per class hour as the 340 h plan assumed over a longer calendar.

---

## 3. The original 10 tracks against 290 hours

| # | Original track | Hours needed | Load | Feasibility | Why |
|---|---|---|---|---|---|
| 1 | Java Full Stack + (DSA / Cloud) | ~405 | 140% | **Overloaded** | Core Java 70 + DSA 100 + SQL 25 + front end 70 + Spring Boot 80 + Git/Docker 15 + capstone/mocks 45. Picking "Cloud" instead of DSA (~345) is still over budget, and fails the coding screens. |
| 2 | Python Full Stack + (DSA / Cloud) | ~365 | 126% | **Overloaded** | Python 50 + DSA 100 + SQL 25 + front end 60 + Django/FastAPI 70 + deploy 15 + capstone/mocks 45. It fits only after deep trimming, and leads to the weakest fresher market of the development tracks. |
| 3 | DSA + DevOps + Cloud + API Lifecycle | ~390 | 134% | **Not viable as proposed** | It needs a language first (50) before DSA 100, then DevOps 110 + Cloud 60 + API 25 + capstone/mocks 45. Rescoped (API Lifecycle out, DevOps and cloud cut to deployment essentials) it fits: see T7 in §4.3. |
| 4 | MERN + DevOps + Cloud + API Lifecycle | ~440 | 152% | **Heavily overloaded** | MERN 160 + DevOps 80 + Cloud 50 + API 25 + capstone/mocks 45 = 360 *with no DSA*. Adding the DSA minimum (80) gives 440. |
| 5 | QA Automation & SDET using AI | ~330 | 114% | **Over at 290 (fitted 340)** | Testing fundamentals 20 + Java 50 + Selenium/Playwright 70 + frameworks 30 + API testing 30 + CI 15 + performance/mobile 10 + AI testing 15 + DSA 45 + capstone/mocks 45. Fits after trimming each block by about 15%. |
| 6 | Adv. DSA + System Design + Cloud + API | ~410 | 141% | **Overloaded** | Language 30 + DSA (basic → advanced) 170 + CS fundamentals 35 + system design 55 + Cloud 50 + API 25 + mocks/project 45. Without Cloud/API it is ~335 (116%), so DSA and design depth are trimmed as well. |
| 7 | Applied GenAI & Agentic AI | ~350 | 121% | **Overloaded; needs an entry gate** | Python 50 + math 20 + ML 50 + DL/NLP 30 + LLM/RAG/agents 90 + LLMOps 20 + DSA 45 + capstone/mocks 45. It only works for students who arrive comfortable in Python. |
| 8 | Forward Deployed & Solutions Eng. | ~400+ | 138%+ | **Not viable** | Full stack 150 + GenAI 90 + cloud 40 + DSA 45 + solutioning/customer skills 30 + capstone/mocks 45. The role also assumes experience that hours alone can't supply. |
| 9 | Cybersecurity & Secure Cloud | ~330 | 114% | **Over at 290 (fitted 340, scoped)** | Networking 40 + Linux/scripting 25 + security fundamentals 30 + SOC/SIEM 35 + VAPT 50 + cloud security 40 + GRC/IR 20 + DSA 45 + capstone/mocks 45. Fits after trimming; deeper "secure cloud" content is out of reach. |
| 10 | Data Engineering & Analytics | ~390 | 134% | **Overloaded** | Python + data libraries 60 + SQL 30 + statistics 20 + BI 70 + Spark 40 + cloud data platform 40 + orchestration 20 + modelling 20 + DSA 45 + capstone/mocks 45. Two jobs in one track. |

**Pattern:** the tracks closest to the budget (#5, #9) are the ones organised around **one job**. The overloaded ones bundle **two jobs** (#10), or a **stack plus an operations discipline** (#1, #4, #6 with Cloud/DevOps/API).

---

## 4. The revised portfolio: designed to 170 h + 120 h

### 4.1 One template for every track

| Block | Phase | Hours | Contents |
|---|---|---|---|
| **Technical Placement Core** (shared) | 1 | **60** | DSA fundamentals in the track's language (40), SQL & DBMS (12), CS fundamentals, Git & Linux (8) |
| **AI Literacy** (AI module, part 1) | 1 | **15** | How LLMs work and fail, prompting for engineering work, AI assistants in the IDE, responsible use (§4.2) |
| **Track foundation** | 1 | **95** | The language and base stack of the job lane |
| **Track specialisation** | 2 | **65** | Job-specific depth (including the shared 25 h Cloud Deployment Essentials module, on Azure or AWS, in the development tracks) |
| **AI-Assisted Engineering** (AI module, part 2) | 2 | **15** | Agentic coding with Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity on the track's own codebase, run just before and into the capstone (§4.2) |
| **Capstone** | 2 | **25** | One deployed, reviewable project on GitHub |
| **Interview & certification readiness** | 2 | **15** | Mock technical interviews, company-pattern tests, certification prep |
| **Total** | | **290** | Phase 1 = 170 (34 days × 5 h), Phase 2 = 120 (24 days × 5 h) |

**Daily rhythm.** Phase 1: Placement Core / DSA first each day (1–2 h), then the track foundation (2–4 h); AI Literacy takes one hour a day on days 5–19. Phase 2: specialisation and cloud on days 1–14, the AI module on days 11–19, the capstone on days 15–23 and interview readiness on days 20–24.

**Phase gate:** an assessment at the end of Phase 1 (day 34) re-sorts students before Phase 2: up into a premium track, across to a better-fit lane, or into the Lower performance bucket with an improvement plan and a re-check on day 12 of Phase 2. The rubrics for each track and phase are in a separate document, *Evaluation rubrics and performance buckets*, with Excel score sheets.

### 4.2 The AI Literacy & AI-Assisted Engineering module (30 h, every track)

Mandatory in all 12 tracks and **inside the 290 h**: 15 h in Phase 1 and 15 h in Phase 2. It keeps its full 30 hours in the revised plan. Phase 1 builds AI literacy while students learn their stack; Phase 2 teaches agentic coding workflows with Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity on the track's own codebase, so students use them on the capstone.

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
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · Core Java & OOP 45 · HTML/CSS/JavaScript 30 · React 20
- **Phase 2 (120):** Spring Boot, JPA, REST, Security & microservices intro 40 · Cloud Deployment Essentials (Azure or AWS) 25 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview/cert 15
- *Front end:* React by default; Angular where the anchor recruiters ask for it. C#/.NET is covered by the separate T2 track.

**T2 .NET Full Stack** *(new)*: *Volume*
- **Phase 1 (170):** Core (DSA in C#) 60 · **AI Literacy** (module part 1) 15 · C# & .NET fundamentals (OOP, collections, LINQ, async/await) 45 · HTML/CSS/JavaScript & TypeScript 30 · Angular 20
- **Phase 2 (120):** ASP.NET Core (Web API, MVC basics), Entity Framework Core, Identity/JWT & xUnit testing 40 · Cloud Deployment Essentials on **AWS** 25 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview 15
- *Cloud:* AWS, as specified for this track. Students run ASP.NET Core on Elastic Beanstalk's .NET platform and as .NET containers on ECS (Fargate), write functions on Lambda's managed .NET runtime, host the Angular build on S3, keep data on RDS (SQL Server Express or PostgreSQL) and send logs to CloudWatch.
- *Target roles:* .NET developer trainee, associate software engineer (.NET), full stack developer (.NET + Angular) in services firms' Microsoft practices and .NET-based enterprise GCCs.

**T3 JavaScript Full Stack (MERN + TypeScript)**: *Volume*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · JavaScript & TypeScript 37 · HTML/CSS 12 · React 46
- **Phase 2 (120):** Node/Express 24 · MongoDB + PostgreSQL 12 · testing 4 · Cloud Deployment Essentials (Azure or AWS) 25 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview/cert 15
- *Next.js* is an elective outside the 290 h.

**T4 Software Testing & SDET with AI**: *Volume*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · Java for testers 28 · testing fundamentals & agile 12 · Selenium/Playwright web automation 55
- **Phase 2 (120):** framework design (POM, TestNG/BDD) 25 · API testing (Postman, RestAssured) 25 · CI/CD & cloud test environments (Azure or AWS) 12 · performance & mobile basics 3 · **AI-Assisted Engineering**, centred on AI test generation and maintenance 15 · capstone 25 · ISTQB/interview 15
- *AI testing:* the module's Phase 2 part covers AI-assisted test generation and maintenance.

**T5 Data Analytics & Engineering (two lanes, shared Phase 1)**: *Volume*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · Python for data 29 · advanced SQL 25 · statistics 12 · Excel & Power BI 29
- **Phase 2, Analyst lane (120):** Power BI/DAX depth 25 · analytics cases & storytelling 12 · Python analytics 16 · ML for analysts 12 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · PL-300/interview 15
- **Phase 2, Engineer lane (120):** data modelling & warehousing 12 · Spark/PySpark 25 · Databricks with a cloud data lake 16 · cloud for data pipelines 8 · Airflow/dbt 4 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · Databricks/interview 15

**T6 Enterprise Platforms & Solutions Consulting** *(new)*: *Volume*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · Java/OOP 28 · web & JavaScript basics 16 · CRM/ITSM business processes 12 · Salesforce admin & declarative build 39
- **Phase 2 (120):** **one** platform lane chosen by recruiter pipeline: Salesforce developer (Apex, LWC) *or* ServiceNow (admin + scripting) 49 · integrations/APIs 8 · consulting & solutioning skills 8 · **AI-Assisted Engineering**, including the platforms' own AI (Agentforce, Now Assist) 15 · capstone 25 · certification 15
- *SAP only if a delivery partner provides system access.*

**T7 DSA, DevOps & Cloud** *(rescoped #3)*: *Specialist*
- **Phase 1 (170):** language refresher (Python or Java) 16 · DSA, fundamentals to intermediate, 72 · SQL & CS fundamentals (OS, networks) 17 · **AI Literacy** (module part 1) 15 · Linux & shell scripting 24 · Git & CI fundamentals 8 · Docker 18
- **Phase 2 (120):** advanced DSA & mock coding rounds 12 · cloud deployment foundations (identity, VMs, storage, managed database) 12 · container registry & hosting 17 · managed app platform & serverless 8 · CI/CD to the cloud 8 · monitoring & release practices 8 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · certification/interview 15
- *What was cut from #3 to fit:* API Lifecycle (API work sits inside the development tracks), infrastructure administration and cloud architecture. Cloud is deployment-focused, on Azure or AWS chosen per batch (~53 h in all).
- *Entry:* comfortable in one programming language. DSA gets 84 h, about twice the standard Core's 40, because the target employers' coding rounds are DSA-heavy.
- *Target roles:* DevOps / cloud engineer trainee and build & release engineer at product companies, GCCs and services firms' cloud practices.
- *Certifications:* AZ-900 or AWS Cloud Practitioner; AZ-204 or AWS Developer – Associate as a stretch. Kubernetes and Terraform are electives outside the 290 h.

**T8 Cybersecurity & Secure Cloud**: *Specialist*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · networking 29 · Linux & scripting 16 · security fundamentals (crypto, threats, OWASP) 21 · SOC & SIEM 29
- **Phase 2 (120):** VAPT (web & network) 32 · securing cloud deployments (Azure or AWS) 21 · GRC & incident response 12 · **AI-Assisted Engineering**, including AI-assisted log triage and the security risks of AI agents 15 · capstone (SOC lab / CTF) 25 · Security+/interview 15

**T9 Python Backend & AI Applications**: *Specialist*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · Python 37 · advanced Python & OOP 12 · web basics 12 · Django/FastAPI 34
- **Phase 2 (120):** REST, auth & ORM depth 16 · LLM API integration & RAG basics 20 · async tasks & testing 4 · Cloud Deployment Essentials (Azure or AWS) 25 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview 15

**T10 Product Engineering (Advanced DSA + System Design)**: *Premium, entry by assessment*
- **Phase 1 (170):** C++/Java 20 · DSA, fundamentals to advanced, 100 · CS fundamentals (OS, DBMS, CN, OOP) 25 · SQL 10 · **AI Literacy** (module part 1) 15
- **Phase 2 (120):** advanced DSA & competitive programming 38 · LLD/OOD 21 · HLD basics 16 · **AI-Assisted Engineering** (module part 2) 15 · capstone 15 · mocks 15
- *Phase 1 replaces the standard Core with a deeper version.* DSA practice and mocks stay AI-off, as product-company coding rounds are.

**T11 Applied GenAI & Agentic AI Engineering**: *Premium, entry by assessment*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · advanced Python & data libraries 21 · math for ML 12 · ML fundamentals 37 · deep learning & transformers 25
- **Phase 2 (120):** LLM APIs & prompting 8 · RAG & vector databases 17 · agents & tool use 17 · evals & guardrails 8 · fine-tuning, open-weight models & LLMOps 7 · deploying AI apps on Azure or AWS 8 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview 15
- *Python fluency is an entry requirement.* The AI module here goes further into MCP and tool connections, which the agents block builds on.

**T12 Forward Deployed Engineering (FDE)** *(kept as a separate track at LPU's request)*: *Premium, entry by assessment*
- **Phase 1 (170):** Core 60 · **AI Literacy** (module part 1) 15 · advanced Python & data libraries 21 · ML fundamentals (applied) 29 · deep learning & transformers (applied) 16 · web front ends for AI apps (React, TypeScript) 16 · data integration (SQL, APIs, files) 13
- **Phase 2 (120):** LLM APIs & prompting 8 · RAG & vector databases 12 · agents, tool use & integrations 13 · evals & guardrails 8 · forward-deployed engineering practice 16 · deploying into the customer's cloud (Azure or AWS) 8 · **AI-Assisted Engineering** (module part 2) 15 · capstone 25 · interview 15
- *Shared with T11:* about 165 of its 290 h are identical modules (Core, AI module, Python, LLM APIs, evaluation, capstone format, interview block); with the shared parts of ML, deep learning, RAG and agents, about three-quarters of the track. T12 drops math for ML, deep-learning depth and fine-tuning, and adds front ends, data integration, customer discovery and deployment into a customer's environment. As proposed, #8 needed ~400 h because it carried a full stack *and* GenAI; T12 keeps only the front-end layer a prototype needs.
- *Entry:* Python fluency plus a short problem-solving and communication interview, on the same selection test as T11. Solutions, implementation and pre-sales roles that hire in volume stay with T6.

### 4.4 Where the 50 hours came from (340 h → 290 h)

Protected in every track: the 30 h AI module (LPU's mandate) and the 15 h interview & certification block. Each track gives up 30 h in Phase 1 (Placement Core −10, track foundation −20; in T7 and T10 the deeper DSA block shares the cut) and 20 h in Phase 2 (specialisation and cloud −15, capstone −5). Topic hours inside each module were reduced in proportion, keeping every topic.

| Track | Phase 1 (−30 h) | Phase 2 (−20 h) |
|---|---|---|
| T1 Java | Core 70 → 60 · Core Java 55 → 45 · HTML/CSS/JS 35 → 30 · React 25 → 20 | Spring Boot & microservices 50 → 40 · cloud 30 → 25 · capstone 30 → 25 |
| T2 .NET | Core 70 → 60 · C# & .NET 55 → 45 · web & TypeScript 35 → 30 · Angular 25 → 20 | ASP.NET Core, EF Core & testing 50 → 40 · cloud 30 → 25 · capstone 30 → 25 |
| T3 JavaScript | Core 70 → 60 · JS & TS 45 → 37 · HTML/CSS 15 → 12 · React 55 → 46 | Node 30 → 24 · databases 15 → 12 · testing 5 → 4 · cloud 30 → 25 · capstone 30 → 25 |
| T4 SDET | Core 70 → 60 · Java 35 → 28 · testing fundamentals 15 → 12 · Selenium/Playwright 65 → 55 | Frameworks 30 → 25 · API testing 30 → 25 · CI/CD & cloud 15 → 12 · performance & mobile 5 → 3 · capstone 30 → 25 |
| T5 Data | Core 70 → 60 · Python 35 → 29 · SQL 30 → 25 · statistics 15 → 12 · Excel & Power BI 35 → 29 | Analyst: Power BI 30 → 25 · cases 15 → 12 · Python analytics 20 → 16 · ML 15 → 12. Engineer: modelling 15 → 12 · Spark 30 → 25 · Databricks 20 → 16 · cloud 10 → 8 · Airflow/dbt 5 → 4. Both: capstone 30 → 25 |
| T6 Enterprise Platforms | Core 70 → 60 · Java 35 → 28 · web & JS 20 → 16 · CRM/ITSM 15 → 12 · Salesforce admin 45 → 39 | Platform lane 60 → 49 · integrations 10 → 8 · consulting 10 → 8 · capstone 30 → 25 |
| T7 DSA, DevOps & Cloud | Language 20 → 16 · DSA 80 → 72 · SQL & CS 20 → 17 · Linux 30 → 24 · Git & CI 10 → 8 · Docker 25 → 18 | Advanced DSA 15 → 12 · cloud and release modules 65 → 53 · capstone 30 → 25 |
| T8 Cybersecurity | Core 70 → 60 · networking 35 → 29 · Linux 20 → 16 · security fundamentals 25 → 21 · SOC & SIEM 35 → 29 | VAPT 40 → 32 · cloud security 25 → 21 · GRC & IR 15 → 12 · capstone 30 → 25 |
| T9 Python & AI | Core 70 → 60 · Python 45 → 37 · advanced Python 15 → 12 · web basics 15 → 12 · Django/FastAPI 40 → 34 | REST/ORM 20 → 16 · LLM & RAG 25 → 20 · async & testing 5 → 4 · cloud 30 → 25 · capstone 30 → 25 |
| T10 Product Engineering | C++/Java 25 → 20 · DSA 115 → 100 · CS fundamentals 30 → 25 · SQL 15 → 10 | Advanced DSA 45 → 38 · LLD 25 → 21 · HLD 20 → 16 · capstone 20 → 15 |
| T11 GenAI | Core 70 → 60 · advanced Python 25 → 21 · math 15 → 12 · ML 45 → 37 · deep learning 30 → 25 | LLM APIs 10 → 8 · RAG 20 → 17 · agents 20 → 17 · evals 10 → 8 · fine-tuning 10 → 7 · deployment 10 → 8 · capstone 30 → 25 |
| T12 FDE | Core 70 → 60 · advanced Python 25 → 21 · ML 35 → 29 · deep learning 20 → 16 · web front ends 20 → 16 · data integration 15 → 13 | LLM APIs 10 → 8 · RAG 15 → 12 · agents 15 → 13 · evals 10 → 8 · forward-deployed practice 20 → 16 · deployment 10 → 8 · capstone 30 → 25 |

**Every revised track totals 290 h (170 + 120)**, with DSA, the full AI module, a capstone and interview prep in each.

### 4.5 What the shorter plan costs, and how to protect outcomes

| Risk from 340 h → 290 h | What the plan does about it |
|---|---|
| **DSA** drops from 45 h to 40 h of class in the Core, the floor for easy–medium coding rounds | DSA runs every day of Phase 1, first in the day. A graded list of ~120 problems and a weekly AI-off contest carry the practice; the Tier-Upgrade Sprint adds timed practice before the drives |
| **Stack depth:** the track foundation is 17% shorter | Every topic is kept with fewer guided-lab hours; mini-projects are scoped smaller; set 1 projects are used as homework |
| **Capstone** is 25 h, not 30 | Scope fixed at three or four core features per team, deployed; Higher-bucket students take set 2 industry projects |
| **Pace:** 5 hours a day, six days a week, is intensive, and Phase 1 is only about six weeks | Two short breaks are built into the lecture times; self-practice is planned at 1–2 h a day; weekly contests and module tests give early warning |
| **Phase 2 is four weeks** | The Lower-bucket re-check moves to day 12 of Phase 2, with a short clinic outside the 290 h; the phase gate falls on day 34 of Phase 1 |

---

## 5. Final recommendation: original vs revised

| Original track | Fits 290 h? | Revised track | Fits 290 h? | Change |
|---|---|---|---|---|
| 1 Java FS + (DSA / Cloud) | ✗ 140% | **T1 Java Full Stack** | ✓ 290 | DSA mandatory via Core; cloud becomes a 25 h deployment module on Azure or AWS |
| 2 Python FS + (DSA / Cloud) | ✗ 126% | **T9 Python Backend & AI Apps** | ✓ 290 | Repositioned toward AI integration, where Python demand is |
| 3 DSA + DevOps + Cloud + API | ✗ not viable as proposed | **T7 DSA, DevOps & Cloud** *(rescoped)* | ✓ 290 | API Lifecycle out; DevOps and cloud cut to deployment; DSA kept at depth |
| 4 MERN + DevOps + Cloud + API | ✗ 152% | **T3 JavaScript Full Stack** | ✓ 290 | DevOps/Cloud/API add-on removed; DSA added |
| 5 QA/SDET using AI | ~ 114% | **T4 Software Testing & SDET** | ✓ 290 | Kept; trimmed and sequenced into the phase template |
| 6 Adv. DSA + SD + Cloud + API | ✗ 141% | **T10 Product Engineering** | ✓ 290 | Cloud/API removed; entry by assessment |
| 7 GenAI & Agentic AI | ✗ 121% | **T11 Applied GenAI & Agentic AI Engineering** | ✓ 290 | Python entry gate; adds fine-tuning and LLMOps |
| 8 Forward Deployed & Solutions | ✗ not viable | **T12 Forward Deployed Engineering** *(kept separate, rescoped)* | ✓ 290 | Shares about three-quarters with T11; full stack cut to a front-end layer; volume solutions roles go to T6 |
| 9 Cybersecurity & Secure Cloud | ~ 114% | **T8 Cybersecurity & Secure Cloud** | ✓ 290 | Kept; cloud security scoped to securing deployments (21 h) |
| 10 Data Eng. & Analytics | ✗ 134% | **T5 Data Analytics & Engineering** | ✓ 290 | Shared Phase 1, two Phase 2 lanes |
| (none) | n/a | **T2 .NET Full Stack** *(new)* | ✓ 290 | New volume lane for .NET practices; deployed on AWS |
| (none) | n/a | **T6 Enterprise Platforms** *(new)* | ✓ 290 | New volume lane |

**Result:** feasible tracks go from **0 of 10 to 12 of 12** at 290 h, and every student gets DSA, the AI module, a deployed capstone and interview prep inside the 290 h.

---

## 6. New tracks and add-ons that measurably improve placements

| Addition | What it changes | Metric to track (baseline against the previous batch) | Expected impact |
|---|---|---|---|
| **T2 .NET Full Stack** | Serves the C#/.NET fresher roles in services firms' Microsoft practices and .NET-based enterprise GCCs, which Java training only partly fits. Deployed on AWS | Offers into .NET roles · share of .NET drive rounds cleared | **Medium–high:** size the track with DCS drive data |
| **T6 Enterprise Platforms & Solutions Consulting** | Opens the Salesforce/ServiceNow practice hiring at Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4, with a lower coding barrier | Certification pass rate (Salesforce Admin/PD1, ServiceNow CSA) · offers from platform practices · placement rate of non-CSE students | **High:** adds offers rather than redistributing them |
| **T7 DSA, DevOps & Cloud** *(rescoped #3)* | Keeps #3's intent but fits it to 290 h: DSA at depth for coding rounds, plus deployment-focused DevOps on Azure or AWS | Coding-round clear rate · certification pass rate (AZ-900/AWS Cloud Practitioner) · offers into DevOps and cloud roles | **High** |
| **Tier-Upgrade Sprint** *(add-on, ~40 h, not a track)* | A short pre-drive programme run just before the drives, aimed at premium-band tests (GenC Next/Pro, Infosys DSE/SP, TCS Digital/Prime, Accenture AASE, Capgemini Senior Analyst) | % of students clearing premium-band rounds · average CTC | **Highest on average CTC:** a band move roughly doubles a fresher offer |

The list is capped at 12 tracks; T11 and T12 share most of their content and one trainer pool. More would stretch the supply of specialist trainers and the lab set-up past what can be delivered well in the first cycle.

---

## 7. Conditions for delivering 290 h well

1. **Keep aptitude, verbal and soft skills outside the 290 h.** If they must sit inside, take them from Phase 1 track foundation (95 → ~55 h) and accept much shallower stack depth. Don't cut DSA, the capstone or mocks.
2. **Self-practice:** plan 1–2 h of practice a day for coding-heavy blocks, on top of the 5 class hours, tracked on a practice platform with weekly contests.
3. **Timing:** run Phase 1 (34 days) in the pre-final year and Phase 2 (24 days) so it **ends before the final-year drive season**. Phase 2 is for the same students, so it follows Phase 1 with the phase-gate assessment in between (planned, with Republic Day and Holi off: Phase 1 from Tue 6 Jan to Sat 14 Feb 2026, a free day on Mon 16 Feb to set the buckets, then Phase 2 from Tue 17 Feb to Tue 17 Mar 2026). The phases must not overlap: 10 class hours a day is not workable for one student.
4. **Entry gates:** T10 by assessment, sized at ~5–8% of the cohort. T11 and T12 share one selection test and are sized at ~3% each; both need Python fluency, and T12 adds a short communication interview.
5. **Batch size and labs:** ≤ 60 per batch. Labs needed: student cloud accounts with spending limits on the batch's chosen cloud, Azure or AWS (T1, T3, T4, T5, T7, T8, T9, T11, T12; AWS for T2), free Salesforce/ServiceNow developer instances (T6), a cyber range (T8).
6. **Trainer supply:** at 5 hours a day, each batch needs a lead trainer plus a lab assistant or a second trainer for the longer lab blocks. T6, T11 and T12 have the scarcest trainers: pilot them with smaller batches in the first cohort and scale on results. T11 and T12 share their common modules, so one AI trainer pool can serve both, with a forward-deployed practitioner for T12's customer-facing modules.
7. **AI tool access:** every student needs accounts on the module's tools (Claude Code (Anthropic), Codex (OpenAI) and Google Antigravity). Arrange institutional seats or credits before Phase 1, and keep each lab runnable on any one of the three so a batch isn't blocked if a tool is unavailable.
8. **AI-off assessment:** keep DSA practice, the Core assessments and mock coding rounds AI-off, matching proctored campus tests, and assess agent use separately through the module's practical.
9. **Track outcomes by band**, not only by placement %: offers per band, premium-band clear rate, certification pass rate and CTC uplift for each track.

### Caveats
- Hour estimates are planning estimates for a typical pre-final-year student. Recalibrate them after the Phase 1 diagnostic and the first cohort's phase gate.
- Recruiter-segment weights and cohort sizes still need validating against LPU Division of Career Services drive data (see the Track Review, §7).
