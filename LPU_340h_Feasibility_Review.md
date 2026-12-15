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

**Recommendation:** adopt the **revised portfolio of 11 tracks**. Each one is designed to fit exactly 200 h + 140 h, with a shared technical core in Phase 1 and a capstone plus interview block in Phase 2. #3 stays, rescoped as **T7 DSA, DevOps & Cloud**. Pilot the new and rescoped tracks (T2 .NET, T6 Enterprise Platforms, T7 DSA, DevOps & Cloud) in smaller batches. Add a short **Tier-Upgrade Sprint** before the drives, the most direct lever on average CTC.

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
| **Technical Placement Core** (shared) | 1 | **70** | DSA fundamentals in the track's language (45), SQL & DBMS (15), CS fundamentals, Git/Linux and AI-assisted development (10) |
| **Track foundation** | 1 | **130** | The language and base stack of the job lane |
| **Track specialisation** | 2 | **95** | Job-specific depth (including the shared 30 h Cloud Deployment Essentials module, on Azure or AWS, in the development tracks) |
| **Capstone** | 2 | **30** | One deployed, reviewable project on GitHub |
| **Interview & certification readiness** | 2 | **15** | Mock technical interviews, company-pattern tests, certification prep |
| **Total** | | **340** | Phase 1 = 200, Phase 2 = 140 |

**Phase gate:** an assessment at the end of Phase 1 re-sorts students before Phase 2: up into a premium track, across to a better-fit lane, or into remediation.

### 4.2 Track-by-track hour plans

**T1 Java Full Stack**: *Volume*
- **Phase 1 (200):** Core 70 · Core Java & OOP 60 · HTML/CSS/JavaScript 40 · React 30
- **Phase 2 (140):** Spring Boot, JPA, REST, Security 55 · microservices basics 10 · Cloud Deployment Essentials (Azure or AWS) 30 · capstone 30 · interview/cert 15
- *Front end:* React by default; Angular where the anchor recruiters ask for it. C#/.NET is covered by the separate T2 track.

**T2 .NET Full Stack** *(new)*: *Volume*
- **Phase 1 (200):** Core 70 (DSA in C#) · C# & .NET fundamentals (OOP, collections, LINQ, async/await) 60 · HTML/CSS/JavaScript & TypeScript 40 · Angular 30
- **Phase 2 (140):** ASP.NET Core (Web API, MVC basics), Entity Framework Core, authentication (Identity/JWT) 55 · microservices basics & xUnit testing 10 · Cloud Deployment Essentials on **AWS** 30 · capstone 30 · interview 15
- *Cloud:* AWS, as specified for this track. Students run ASP.NET Core on Elastic Beanstalk's .NET platform and as .NET containers on ECS (Fargate), write functions on Lambda's managed .NET runtime, host the Angular build on S3, keep data on RDS (SQL Server Express or PostgreSQL) and send logs to CloudWatch.
- *Target roles:* .NET developer trainee, associate software engineer (.NET), full stack developer (.NET + Angular) in services firms' Microsoft practices and .NET-based enterprise GCCs.

**T3 JavaScript Full Stack (MERN + TypeScript)**: *Volume*
- **Phase 1 (200):** Core 70 · JavaScript & TypeScript 50 · HTML/CSS 20 · React 60
- **Phase 2 (140):** Node/Express 35 · MongoDB + PostgreSQL 20 · testing 10 · Cloud Deployment Essentials (Azure or AWS) 30 · capstone 30 · interview/cert 15 *(Next.js as an elective)*

**T4 Software Testing & SDET with AI**: *Volume*
- **Phase 1 (200):** Core 70 · Java for testers 40 · testing fundamentals & agile 20 · Selenium/Playwright web automation 70
- **Phase 2 (140):** framework design (POM, TestNG/BDD) 30 · API testing (Postman, RestAssured) 30 · CI/CD & cloud test environments (Azure or AWS) 15 · performance & mobile basics 10 · AI-assisted testing 10 · capstone 30 · ISTQB/interview 15

**T5 Data Analytics & Engineering (two lanes, shared Phase 1)**: *Volume*
- **Phase 1 (200):** Core 70 · Python for data 40 · advanced SQL 30 · statistics 20 · Excel & Power BI 40
- **Phase 2, Analyst lane (140):** Power BI/DAX depth 30 · analytics cases & storytelling 20 · Python analytics 25 · ML for analysts 15 · cloud data sources 5 · capstone 30 · PL-300/interview 15
- **Phase 2, Engineer lane (140):** data modelling & warehousing 20 · Spark/PySpark 35 · Databricks with a cloud data lake 20 · cloud for data pipelines 10 · Airflow/dbt 10 · capstone 30 · Databricks/interview 15

**T6 Enterprise Platforms & Solutions Consulting** *(new)*: *Volume*
- **Phase 1 (200):** Core 70 · Java/OOP 40 · web & JavaScript basics 25 · CRM/ITSM business processes 15 · Salesforce admin & declarative build 50
- **Phase 2 (140):** **one** platform lane chosen by recruiter pipeline: Salesforce developer (Apex, LWC) *or* ServiceNow (admin + scripting) 70 · integrations/APIs 15 · consulting & solutioning skills 10 · capstone 30 · certification 15
- *SAP only if a delivery partner provides system access.*

**T7 DSA, DevOps & Cloud** *(rescoped #3)*: *Specialist*
- **Phase 1 (200):** language refresher (Python or Java) 30 · DSA, fundamentals to intermediate, 80 · SQL & CS fundamentals (OS, networks) 20 · Linux & shell scripting 30 · Git & CI fundamentals 15 · Docker 25
- **Phase 2 (140):** advanced DSA & mock coding rounds 20 · cloud deployment foundations (identity, VMs, storage, managed database) 20 · container registry & hosting 20 · managed app platform & serverless 10 · CI/CD to the cloud 15 · monitoring & release practices 10 · capstone 30 · certification/interview 15
- *What was cut from #3 to fit:* API Lifecycle (API work sits inside the development tracks), infrastructure administration and cloud architecture. Cloud is deployment-focused, on Azure or AWS chosen per batch (~75 h in all).
- *Entry:* comfortable in one programming language. DSA gets 100 h, more than the standard Core's 45, because the target employers' coding rounds are DSA-heavy.
- *Target roles:* DevOps / cloud engineer trainee and build & release engineer at product companies, GCCs and services firms' cloud practices.
- *Certifications:* AZ-900 or AWS Cloud Practitioner; AZ-204 or AWS Developer – Associate as a stretch. Kubernetes and Terraform are electives outside the 340 h.

**T8 Cybersecurity & Secure Cloud**: *Specialist*
- **Phase 1 (200):** Core 70 · networking 40 · Linux & scripting 25 · security fundamentals (crypto, threats, OWASP) 30 · SOC & SIEM 35
- **Phase 2 (140):** VAPT (web & network) 50 · securing cloud deployments (Azure or AWS) 25 · GRC & incident response 20 · capstone (SOC lab / CTF) 30 · Security+/interview 15

**T9 Python Backend & AI Applications**: *Specialist*
- **Phase 1 (200):** Core 70 · Python 50 · advanced Python & OOP 20 · web basics 20 · Django/FastAPI 40
- **Phase 2 (140):** REST, auth & ORM depth 25 · LLM API integration & RAG basics 30 · async tasks & testing 10 · Cloud Deployment Essentials (Azure or AWS) 30 · capstone 30 · interview 15

**T10 Product Engineering (Advanced DSA + System Design)**: *Premium, entry by assessment*
- **Phase 1 (200):** C++/Java 30 · DSA, fundamentals to advanced, 120 · CS fundamentals (OS, DBMS, CN, OOP) 35 · SQL 15 *(replaces the standard Core with a deeper version)*
- **Phase 2 (140):** advanced DSA & competitive programming 50 · LLD/OOD 30 · HLD basics 25 · capstone 20 · mocks 15

**T11 Applied GenAI & Agentic AI (+ Forward Deployed specialisation)**: *Premium, entry by assessment*
- **Phase 1 (200):** Core 70 · advanced Python & data libraries 30 · math for ML 20 · ML fundamentals 50 · deep learning & transformers 30
- **Phase 2 (140):** LLM APIs & prompting 15 · RAG & vector databases 25 · agents & tool use 25 · evals & guardrails 10 · forward-deployed / AI solutioning 10 · deploying AI apps on Azure or AWS 10 · capstone 30 · interview 15

**Every revised track totals 340 h (200 + 140)**, with DSA, a capstone and interview prep protected in each.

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
| 7 GenAI & Agentic AI | ~ 103% | **T11 Applied GenAI & Agentic AI** | ✓ 340 | Python entry gate; FDE added as a 10 h specialisation |
| 8 Forward Deployed & Solutions | ✗ not viable | **Split → T11 (FDE) + T6 Enterprise Platforms** | ✓ 340 | Solutions work goes where fresher seats exist |
| 9 Cybersecurity & Secure Cloud | ✓ 97% | **T8 Cybersecurity & Secure Cloud** | ✓ 340 | Kept; cloud security scoped to securing deployments (25 h) |
| 10 Data Eng. & Analytics | ✗ 115% | **T5 Data Analytics & Engineering** | ✓ 340 | Shared Phase 1, two Phase 2 lanes |
| (none) | n/a | **T2 .NET Full Stack** *(new)* | ✓ 340 | New volume lane for .NET practices; deployed on AWS |
| (none) | n/a | **T6 Enterprise Platforms** *(new)* | ✓ 340 | New volume lane |

**Result:** feasible tracks go from **2 of 10 to 11 of 11**, and every student gets DSA, a deployed capstone and interview prep inside the 340 h.

---

## 6. New tracks and add-ons that measurably improve placements

| Addition | What it changes | Metric to track (baseline against the previous batch) | Expected impact |
|---|---|---|---|
| **T2 .NET Full Stack** | Serves the C#/.NET fresher roles in services firms' Microsoft practices and .NET-based enterprise GCCs, which Java training only partly fits. Deployed on AWS | Offers into .NET roles · share of .NET drive rounds cleared | **Medium–high:** size the track with DCS drive data |
| **T6 Enterprise Platforms & Solutions Consulting** | Opens the Salesforce/ServiceNow practice hiring at Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4, with a lower coding barrier | Certification pass rate (Salesforce Admin/PD1, ServiceNow CSA) · offers from platform practices · placement rate of non-CSE students | **High:** adds offers rather than redistributing them |
| **T7 DSA, DevOps & Cloud** *(rescoped #3)* | Keeps #3's intent but fits it to 340 h: DSA at depth for coding rounds, plus deployment-focused DevOps on Azure or AWS | Coding-round clear rate · certification pass rate (AZ-900/AWS Cloud Practitioner) · offers into DevOps and cloud roles | **High** |
| **Tier-Upgrade Sprint** *(add-on, ~40 h, not a track)* | A short pre-drive programme run just before the drives, aimed at premium-band tests (GenC Next/Pro, Infosys DSE/SP, TCS Digital/Prime, Accenture AASE, Capgemini Senior Analyst) | % of students clearing premium-band rounds · average CTC | **Highest on average CTC:** a band move roughly doubles a fresher offer |

The list is capped at 11 tracks. More would stretch the supply of specialist trainers and the lab set-up past what can be delivered well in the first cycle.

---

## 7. Conditions for delivering 340 h well

1. **Keep aptitude, verbal and soft skills outside the 340 h.** If they must sit inside, take them from Phase 1 track foundation (130 → ~90 h) and accept shallower stack depth. Don't cut DSA, the capstone or mocks.
2. **Self-practice:** plan ~1 h of practice per instructional hour for coding-heavy blocks, tracked on a practice platform with weekly contests.
3. **Timing:** run Phase 1 in the pre-final year and Phase 2 so it **ends before the final-year drive season**. Hold the phase-gate assessment between them.
4. **Entry gates:** T10 and T11 by assessment, sized at ~5–8% of the cohort each. T11 also needs Python fluency.
5. **Batch size and labs:** ≤ 60 per batch. Labs needed: student cloud accounts with spending limits on the batch's chosen cloud, Azure or AWS (T1, T3, T4, T5, T7, T8, T9, T11; AWS for T2), free Salesforce/ServiceNow developer instances (T6), a cyber range (T8).
6. **Trainer supply:** T6 and T11 have the scarcest trainers. Pilot them with smaller batches in the first cohort and scale on results.
7. **Track outcomes by band**, not only by placement %: offers per band, premium-band clear rate, certification pass rate and CTC uplift for each track.

### Caveats
- Hour estimates are planning estimates for a typical pre-final-year student. Recalibrate them after the Phase 1 diagnostic.
- Recruiter-segment weights and cohort sizes still need validating against LPU Division of Career Services drive data (see the Track Review, §7).
