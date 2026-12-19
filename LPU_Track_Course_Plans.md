# LPU Technical Training Tracks: Detailed Course Plans

**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)  
**Date:** December 2026  
**Scope:** Module-by-module plans for the 12 finalised tracks, each 290 hours (Phase 1: 170 h, Phase 2: 120 h, at 5 hours a day).

---

## How to read this document

This document turns the agreed track structure into course plans. Following LPU's revised hours, each of the 12 tracks runs for 290 instructional hours: 170 in Phase 1 and 120 in Phase 2, at 5 hours a day. Every module is broken into topics with hours, and every total has been checked: modules add up to their topics, phases to 170 and 120, and each track (and each Phase 2 lane) to 290.

- **Part A** sets out what all tracks share: the delivery model, the assessment framework and the shared modules (Placement Core, AI module, Cloud Deployment Essentials, capstone, interview readiness). They are defined once and referenced in each plan.
- **Part B** has one plan per track: profile, hours by block, Phase 1 and Phase 2 module tables with topic hours and labs, assessments, capstone options and outcomes.
- **Appendix** summarises the hours of every track by block.

Hours in brackets are class hours. Self-practice is extra.

---

## Part A: Common elements

### A1. Delivery model

| Item | Plan |
|---|---|
| **Phase 1 (170 h)** | Run in the pre-final year: 34 teaching days of 5 hours, six days a week, so about six weeks. Two strands run side by side every day: the Placement Core (1–2 h a day) and the track foundation (2–4 h a day). AI Literacy takes one hour a day on days 5–19. |
| **Phase gate** | Between the phases: an AI-off coding test, an SQL test and a track-foundation test. With the rest of Phase 1's assessments they place each student in a Higher or Lower performance bucket. Every student continues to Phase 2: a Higher-bucket student may sit the Tier 3 entry assessment, a student may move to a better-fit lane, and a Lower-bucket student gets an improvement plan and a re-check on day 12 of Phase 2. |
| **Phase 2 (120 h)** | Run so it ends just before the final-year drive season: 24 teaching days of 5 hours, six days a week, so four weeks. Specialisation and cloud first (days 1–14), the AI-Assisted Engineering part just before and into the capstone (days 11–19), the capstone in the last two weeks (days 15–23) and interview readiness in the final week (days 20–24). |
| **Outside the 290 h** | Aptitude, verbal and soft skills; about 1–2 hours of self-practice a day for coding-heavy blocks; electives (Next.js, Kubernetes, Terraform); the ~40 h Tier-Upgrade Sprint before the drives. |
| **Batch and labs** | 60 students or fewer per batch. Labs: student cloud accounts with spending limits (Azure or AWS, per the track's default), Salesforce / ServiceNow developer instances (T6), a cyber range (T8), and accounts on the AI module's tools. |

**Assessment framework (proposed weights)**

| Item | Plan |
|---|---|
| **Phase 1** | Weekly AI-off DSA contests 20% · module tests 30% · mini-projects 20% · phase-gate assessment 30% |
| **Phase 2** | Module practicals, including the cloud deployment practical where the track has cloud, 25% · AI module practical 10% · capstone 40% · mock interviews and company-pattern tests 25% |
| **Performance buckets** | After each phase, a composite of 70 or more out of 100 plus the phase's conditions puts a student in the Higher bucket; everyone else is in the Lower bucket, with an improvement plan. The rubric for each track and phase is in the evaluation rubrics document, and the Excel score sheets work out each student's bucket. |
| **AI rules** | DSA practice, Core assessments and mock coding rounds are AI-off, as campus tests are. The capstone uses agents openly, with review notes on AI-written changes. Agent use is assessed separately in the AI module practical. |
| **Certification** | Each track names one industry certification. Attempts are scheduled in the interview-readiness block; the exam fee sits outside the training budget unless LPU decides otherwise. |

### A2. Placement Core (60 h)

Taught as a parallel strand through Phase 1, alongside the track foundation. DSA is taught in the track's own language. T7 and T10 replace it with a deeper DSA block, shown in their plans.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| DSA in the track's language | 40 | Complexity analysis, arrays and strings (6) · Recursion and backtracking basics (4) · Hashing (maps, sets), two pointers, sliding window (5) · Linked lists, stacks and queues (5) · Sorting, searching and binary-search patterns (5) · Trees and binary search trees (5) · Heaps and priority queues (3) · Graphs: BFS, DFS, shortest-path basics (4) · Greedy and an introduction to dynamic programming (3) | A graded list of ~120 problems, easy to medium. About 1–2 hours of self-practice a day on a practice platform. Weekly AI-off contest. |
| SQL and DBMS | 12 | Relational model, keys, normalisation (2) · SELECT, filtering, sorting, aggregation (3) · Joins and subqueries (3) · Window functions and CTEs (2) · Transactions, indexes, ACID (1) · Schema design exercise (1) | 30 graded SQL problems on a shared practice database. |
| CS fundamentals, Git and Linux | 8 | OOP concepts recap (2) · OS essentials: processes, threads, memory, scheduling (1) · Networks: TCP/IP, DNS, HTTP (1) · Git and GitHub: branches, pull requests (2) · Linux command line (2) | Every assignment from here on is submitted through a GitHub pull request. |

### A3. AI Literacy (AI module, part 1) (15 h)

Phase 1, one hour a day on days 5–19, once students can write and run code in their track language.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| AI Literacy | 15 | How LLMs work, and where they fail: tokens, context windows, hallucination (3) · Prompting and context for engineering work: specs, constraints, examples, acceptance criteria (3) · AI as a tutor, not a shortcut: explaining code, generating practice problems (2) · AI assistants in the IDE: completion, chat, inline edits; reading and testing what they write (4) · Responsible use: private data and secrets, licences, academic integrity, insecure code (3) | Weekly short labs inside the student's own track code. DSA practice and tests stay AI-off. |

### A3. AI-Assisted Engineering (AI module, part 2) (15 h)

Phase 2, just before and into the capstone, so students use agents on the capstone with review notes.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| AI-Assisted Engineering | 15 | Agentic coding tools: Claude Code, Codex, Google Antigravity; scoped permissions; AGENTS.md / CLAUDE.md (3) · Plan → build → verify: spec to agent, review the plan and diff, tests as the guardrail (4) · Git workflow with agents: branches, small commits, pull requests for AI-written changes (2) · Agent work for the track (see each track plan) (3) · Risks and limits: secrets, prompt injection, invented dependencies, cost, when not to use an agent (2) · Practical assessment: timed task on an unfamiliar repository (1) | Labs run on any of the three tools, so a batch is never blocked if one is unavailable. |

### A4. Cloud Deployment Essentials (Azure or AWS) (25 h)

Used in T1, T2 (on AWS), T3 and T9, in Phase 2 after the backend framework. Scope is deployment and hosting only.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| Cloud Deployment Essentials | 25 | Account, cost guardrails and identity (IAM / Entra ID, budgets, MFA) (2) · Hosting on a virtual machine behind Nginx (EC2 / Virtual Machines) (4) · Static front end and file storage (S3 / Blob Storage) (3) · Managed database, backup and restore (RDS / Azure Database) (2) · Managed app platform, rolling update, rollback (Elastic Beanstalk / App Service) (3) · Containers: Docker, registry, hosting (ECR + ECS Fargate / ACR + Container Apps) (5) · Serverless functions with HTTP and storage triggers (Lambda / Functions) (2) · Monitoring and troubleshooting (CloudWatch / Azure Monitor) (2) · Continuous deployment with GitHub Actions and short-lived credentials (2) | Every lab deploys the student's own track application. Assessed by the 90-minute deployment practical. |

### A5. Capstone (25 h)

Last two weeks of Phase 2 (days 15–23). Agents are used openly, with review notes on every AI-written change.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| Capstone | 25 | Problem, scope and design review (3) · Build sprint 1 (7) · Build sprint 2 (7) · Testing and security review (3) · Deployment and monitoring (2) · Documentation, AI review notes and demo (3) | Teams of 3–4, one GitHub repository, deployed where the track uses cloud, reviewed by a trainer and a guest from industry. |

### A6. Interview & certification readiness (15 h)

Final week of Phase 2 (days 20–24), ending just before the drive season. Aptitude and HR preparation sit outside the 290 hours.

| Block | Hours | Topics (hours) | Practice / output |
|---|---|---|---|
| Interview & certification readiness | 15 | Company-pattern online tests, AI-off (4) · Technical mock interviews (5) · Project walkthrough and resume review (2) · Certification preparation and practice exam (4) | Mapped to the anchor recruiters' tests for the track (see each plan). |

---

## Part B: Track plans

### T1 Java Full Stack

*Tier 1 · Volume · 16% of the cohort*

| | |
|---|---|
| **Target roles** | Java / full-stack developer trainee: GenC, ASE, SE and their premium bands (GenC Next/Pro, AASE, DSE/SP, Digital/Prime) |
| **Recruiters** | Cognizant, Capgemini, Accenture, Infosys, TCS, Wipro, HCLTech, LTIMindtree |
| **Entry** | Open. Placed by the Placement Core diagnostic. |
| **Cloud** | Azure (default) · 25 h |
| **Certification** | AZ-900 (Azure batches) or AWS Cloud Practitioner (AWS batches) |
| **Tools** | Java 21, IntelliJ IDEA / VS Code, Maven, JUnit 5, Mockito, React (Vite), Spring Boot 3, MySQL / PostgreSQL, Postman, Docker, GitHub Actions |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Java) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Core Java and OOP | 45 | Java basics, JVM, types, control flow (5) · Classes, objects, constructors, encapsulation (5) · Inheritance, polymorphism, abstraction, interfaces (6) · Exceptions (2) · Strings and wrapper classes (2) · Collections framework: List, Set, Map, iterators (7) · Generics (2) · Lambdas, functional interfaces, streams (5) · File I/O and JDBC with MySQL / PostgreSQL (5) · Multithreading basics and concurrency utilities (3) · Maven and JUnit 5 basics (3) | Library-management console app; JDBC CRUD app with unit tests. |
| HTML, CSS and JavaScript | 30 | HTML5, semantic markup, forms (3) · CSS box model, flexbox, grid (5) · Responsive design with Bootstrap or Tailwind (3) · JavaScript fundamentals: types, functions, scope, closures (6) · DOM and events (4) · ES6+: modules, destructuring, spread (3) · Async JavaScript: promises, async/await, fetch (4) · JSON and calling a public REST API (2) | Responsive portfolio site; a page that consumes a public API. |
| React | 20 | Components, JSX, props (3) · State, events, hooks (useState, useEffect) (4) · Lists, forms, controlled inputs (3) · React Router (3) · API calls with loading and error states (3) · Context and custom hooks (2) · React Testing Library basics (2) | Task-manager front end against a mock API. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Spring Boot, JPA, REST, Security and microservices intro | 40 | Spring core: IoC, dependency injection, beans (4) · Spring Boot setup, configuration, profiles (2) · REST controllers, DTOs, validation, exception handling (7) · Spring Data JPA, Hibernate, entity relationships (7) · Transactions and pagination (2) · Spring Security: authentication, JWT, roles (6) · Testing with JUnit 5, Mockito, MockMvc (4) · OpenAPI / Swagger docs and Postman collections (2) · Microservices intro: splitting a service, REST between services, config (4) · Docker for Spring Boot (2) | REST API for the React app from Phase 1, secured with JWT, with tests and Swagger docs. |
| Cloud Deployment Essentials (Azure default) | 25 | Shared module: see Part A, A4. | See Part A, A4. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | TCS NQT / Digital, Cognizant GenC Next, Infosys SP / DSE, Accenture AASE patterns · AZ-900 or AWS Cloud Practitioner. |

**Agent work for this track (AI module, part 2, 3 h):** Generate and repair Spring Boot tests with an agent; refactor a controller layer; review the diff against the test suite.

**Assessments:** Java module test (MCQ + coding) and mini-project · React mini-project review · Spring Boot API practical: build and test an endpoint set in 3 hours · 90-minute cloud deployment practical · AI module practical · Capstone review and demo · Two AI-off mock coding rounds

**Capstone options:**

- Order management and e-commerce platform (React + Spring Boot + PostgreSQL)
- Campus placement portal with student, recruiter and admin roles
- Hospital appointment and billing system with role-based access

**By the end of the track, students can:**

- Solve easy–medium DSA problems in Java under test conditions
- Build a React front end and a secured Spring Boot REST API backed by a relational database
- Write unit and API tests for their own code
- Deploy, monitor and roll back the application on Azure or AWS
- Use agentic coding tools with review and tests, and explain every change in an interview

---

### T2 .NET Full Stack

*Tier 1 · Volume · 6% of the cohort*

| | |
|---|---|
| **Target roles** | .NET developer trainee, associate software engineer (.NET), full stack developer (.NET + Angular) |
| **Recruiters** | Microsoft / .NET practices of Capgemini, Accenture, Cognizant, Infosys, TCS, Wipro, HCLTech, LTIMindtree; .NET-based BFSI GCCs |
| **Entry** | Open. Placed by the Placement Core diagnostic. |
| **Cloud** | AWS (fixed) · 25 h |
| **Certification** | AWS Certified Cloud Practitioner (optional) |
| **Tools** | .NET 8 SDK, C#, Visual Studio / VS Code, xUnit, Moq, Entity Framework Core, SQL Server / PostgreSQL, Angular, TypeScript, Docker, GitHub Actions, AWS |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in C#) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| C# and .NET fundamentals | 45 | .NET platform, SDK, CLI, project structure (3) · C# syntax, types, control flow (5) · Classes, properties, constructors, encapsulation (5) · Inheritance, interfaces, abstract classes, polymorphism (5) · Exceptions and debugging (2) · Collections and generics (6) · Delegates, events, lambdas (3) · LINQ (6) · async / await and tasks (4) · File I/O and ADO.NET with SQL Server (4) · NuGet and xUnit basics (2) | Inventory console app using LINQ; ADO.NET CRUD app with xUnit tests. |
| HTML, CSS, JavaScript and TypeScript | 30 | HTML5 and forms (4) · CSS, flexbox, grid, responsive design (5) · JavaScript fundamentals (7) · DOM and events (3) · Async JavaScript and fetch (3) · TypeScript: types, interfaces, classes, generics (6) · npm and build tooling (2) | Responsive site rebuilt in TypeScript. |
| Angular | 20 | Architecture, components, templates, data binding (4) · Directives and pipes (3) · Services and dependency injection (2) · Routing and guards (2) · Template-driven and reactive forms (3) · HttpClient and RxJS basics (4) · Testing basics (2) | Angular front end for a product catalogue against a mock API. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| ASP.NET Core, Entity Framework Core, Identity / JWT and testing | 40 | ASP.NET Core fundamentals: middleware, DI, configuration (4) · Web API: controllers, routing, model binding, validation (7) · MVC and Razor basics (3) · Entity Framework Core: DbContext, migrations, relationships (7) · LINQ to Entities, querying and performance (2) · Identity, JWT authentication, role-based authorisation (6) · xUnit, Moq and integration tests (4) · Logging, error handling, Swagger (2) · Angular + API integration, CORS (3) · Docker for ASP.NET Core (2) | Web API for the Angular app with EF Core, JWT and tests. |
| Cloud Deployment Essentials on AWS | 25 | Shared module: see Part A, A4. | AWS specifics: Elastic Beanstalk .NET platform, .NET containers on ECS Fargate, Lambda .NET runtime, Angular build on S3, RDS (SQL Server Express or PostgreSQL), CloudWatch. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Services firms' .NET rounds (C#, OOP, LINQ, SQL, ASP.NET Core) · AWS Cloud Practitioner (optional). |

**Agent work for this track (AI module, part 2, 3 h):** Generate EF Core migrations and xUnit tests with an agent; add an API endpoint end to end and review the diff.

**Assessments:** C# and LINQ module test · Angular mini-project review · ASP.NET Core API practical · 90-minute AWS deployment practical · AI module practical · Capstone review and demo · Two AI-off mock coding rounds

**Capstone options:**

- Insurance claims portal (Angular + ASP.NET Core + SQL Server)
- Inventory and billing system with role-based access
- Banking transactions dashboard with audit logs

**By the end of the track, students can:**

- Solve easy–medium DSA problems in C#
- Build an Angular front end and an ASP.NET Core Web API with EF Core and JWT security
- Test with xUnit and Moq
- Deploy on AWS by VM, app platform, container and serverless, and debug from CloudWatch logs
- Use agentic coding tools with review and tests

---

### T3 JavaScript Full Stack (MERN + TypeScript)

*Tier 1 · Volume · 8% of the cohort*

| | |
|---|---|
| **Target roles** | Front-end, React and MERN full-stack developer trainee |
| **Recruiters** | Digital practices of services firms, product start-ups, GCC web teams |
| **Entry** | Open. Placed by the Placement Core diagnostic. |
| **Cloud** | Azure (default) · 25 h |
| **Certification** | AZ-900 or AWS Cloud Practitioner |
| **Tools** | Node.js LTS, TypeScript, React (Vite), Redux Toolkit, Express, MongoDB, PostgreSQL, Prisma, Vitest / Jest, Supertest, Playwright, Docker, GitHub Actions |

*Next.js is offered as an elective outside the 290 hours.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in JavaScript) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| JavaScript and TypeScript | 37 | Types, operators, control flow (4) · Functions, scope, closures, this (5) · Objects, prototypes, classes (4) · Arrays and higher-order functions (4) · ES6+ features and modules (3) · Async: event loop, promises, async/await (5) · DOM and events (3) · Error handling and debugging (2) · TypeScript: types, interfaces, generics, narrowing (5) · Tooling: npm, Vite, ESLint, Prettier (2) | Utility library with tests; interactive DOM app in TypeScript. |
| HTML and CSS | 12 | Semantic HTML, forms, accessibility (3) · Flexbox and grid (4) · Responsive design (3) · Tailwind CSS (2) | Accessible, responsive landing page. |
| React | 46 | Components, JSX, props (4) · State and events (4) · Hooks: useState, useEffect, useRef, useMemo (6) · Forms and validation (3) · React Router (3) · Data fetching, loading and error states (4) · State management: Context, Redux Toolkit (6) · React with TypeScript (3) · Performance basics (3) · Component libraries and styling (3) · Testing with Vitest and React Testing Library (4) · Accessibility and production builds (3) | Multi-page React + TypeScript app with Redux and tests. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Node.js and Express | 24 | Node runtime, modules, npm (3) · Express routing and middleware (4) · REST API design, validation, error handling (4) · Authentication: sessions, JWT, bcrypt (4) · File uploads and external APIs (3) · Real time with Socket.IO (2) · Security: CORS, helmet, rate limiting, secrets (2) · OpenAPI docs and Postman (2) | Authenticated REST API for the Phase 1 React app. |
| MongoDB and PostgreSQL | 12 | MongoDB modelling, CRUD, aggregation (4) · Mongoose (2) · PostgreSQL with Prisma ORM (4) · SQL vs NoSQL choice; indexes (2) | Same API on MongoDB and on PostgreSQL; a short note on the trade-offs. |
| Testing | 4 | Unit tests with Vitest / Jest (2) · API tests with Supertest (1) · End-to-end smoke test with Playwright (1) | Test suite running in CI. |
| Cloud Deployment Essentials (Azure default) | 25 | Shared module: see Part A, A4. | See Part A, A4. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Front-end and full-stack rounds: JavaScript, React, Node, SQL, take-home tasks · AZ-900 or AWS Cloud Practitioner. |

**Agent work for this track (AI module, part 2, 3 h):** Generate React component tests and API tests with an agent; implement a feature from a written spec and review the diff.

**Assessments:** JavaScript/TypeScript module test · React project review · Node API practical · 90-minute cloud deployment practical · AI module practical · Capstone review and demo · Two AI-off mock coding rounds

**Capstone options:**

- Real-time collaboration app (chat or task board) with Socket.IO
- Marketplace with payments sandbox and admin dashboard
- Event booking platform with seat locking

**By the end of the track, students can:**

- Solve easy–medium DSA problems in JavaScript
- Build typed React front ends with state management and tests
- Build secure Node/Express APIs on MongoDB or PostgreSQL
- Deploy and monitor the app on Azure or AWS
- Use agentic coding tools with review and tests

---

### T4 Software Testing & SDET with AI

*Tier 1 · Volume · 10% of the cohort*

| | |
|---|---|
| **Target roles** | SDET, QA automation engineer, test engineer trainee |
| **Recruiters** | Testing practices of services firms; product companies and GCCs |
| **Entry** | Open. Placed by the Placement Core diagnostic. |
| **Cloud** | Azure (default) · 12 h |
| **Certification** | ISTQB Certified Tester Foundation Level (CTFL) |
| **Tools** | Java, Maven, TestNG, JUnit 5, Selenium 4, Playwright, Cucumber, Postman / Newman, RestAssured, WireMock, JMeter, Appium (overview), Jira, Allure, Docker, GitHub Actions |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Java) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Java for testers | 28 | Java basics, types, control flow (4) · OOP for test code (5) · Strings and collections (5) · Exceptions (2) · Test data from Excel, CSV, JSON (Apache POI, Jackson) (3) · Maven and project structure (2) · JUnit 5 / TestNG basics (3) · Logging and debugging (2) · Git for test code (2) | Data-driven utility that reads test data and validates rules. |
| Testing fundamentals and agile | 12 | SDLC, STLC, test levels and types (3) · Test design: equivalence classes, boundary values, decision tables, state transitions (3) · Test cases, traceability, defect life cycle in Jira (2) · Agile and Scrum for testers, shift-left (2) · Mapping to the ISTQB Foundation syllabus (2) | Test plan and 40 designed test cases for a sample web app; defects logged in Jira. |
| Selenium and Playwright web automation | 55 | Web basics for testers: HTML, DOM, CSS and XPath locators (5) · Selenium WebDriver setup (3) · Interactions, waits and synchronisation (7) · Frames, windows, alerts, dropdowns (4) · TestNG: annotations, groups, data providers, parallel runs (6) · Data-driven tests from Excel / JSON (4) · Screenshots, logging, reports (Extent / Allure) (3) · Selenium Grid and cross-browser runs (3) · Playwright: locators, auto-waits, assertions (7) · Playwright fixtures, tracing, network interception (5) · Flaky tests: causes and fixes (3) · Regression suite for a demo e-commerce site (5) | Regression suite of ~60 tests in Selenium and a subset ported to Playwright. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Framework design | 25 | Page Object Model and page factory (5) · Framework layers: config, utilities, test data, reporting (5) · BDD with Cucumber: Gherkin, step definitions, hooks (7) · Reusable libraries and design patterns for tests (3) · Code review and maintainability of test suites (3) · Framework build-out lab (2) | A hybrid POM + BDD framework on GitHub. |
| API testing | 25 | HTTP, REST, status codes, JSON / XML (3) · Postman: collections, environments, scripts, Newman (6) · RestAssured: requests, validation, authentication (8) · JSON schema validation and contract-testing basics (2) · Testing OAuth2 and JWT flows (2) · Mocking with WireMock (2) · Database checks with SQL in tests (2) | API test suite for a public sample API, in Postman and RestAssured. |
| CI/CD and cloud test environments | 12 | Docker basics (2) · GitHub Actions test pipelines (3) · Deploying the app under test to a VM or the app platform (2) · Test reports to object storage (1) · Reading logs to triage failures (2) · Identity for CI (2) | Suite runs on every push against a cloud test environment. |
| Performance and mobile basics | 3 | JMeter load-test basics (2) · Appium mobile automation overview (1) | A small load test with a results summary. |
| AI-Assisted Engineering: AI test generation and maintenance | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | SDET rounds: Java coding, Selenium / API scenarios, test design · ISTQB Foundation exam. |

**Agent work for this track (AI module, part 2, 3 h):** Generate test cases and test data from requirements; repair broken locators with an agent; review AI-written tests for weak assertions.

**Assessments:** Test-design exercise (ISTQB style) · Selenium / Playwright suite review · API testing practical · CI pipeline practical · AI module practical · Capstone review and demo · ISTQB mock exam and mock interviews

**Capstone options:**

- End-to-end automation framework for an e-commerce app (UI + API + CI)
- API-first test suite with contract tests and a load-test report
- Test automation for a banking demo app with BDD scenarios

**By the end of the track, students can:**

- Design test cases with standard techniques and log defects clearly
- Build maintainable UI automation in Selenium and Playwright
- Automate API tests in Postman and RestAssured
- Run suites in CI against a cloud test environment
- Use AI to generate and maintain tests, and judge their quality

---

### T5 Data Analytics & Engineering

*Tier 1 · Volume · 14% of the cohort*

| | |
|---|---|
| **Target roles** | Analyst lane: business / data analyst, BI developer. Engineer lane: data engineer trainee |
| **Recruiters** | Mu Sigma, Fractal, Tiger Analytics, LatentView, ZS; Big 4 and GCC data teams |
| **Entry** | Open. Lane chosen at the phase gate. The analyst lane is open to non-CSE students. |
| **Cloud** | Engineer lane: Azure (default) · 8 h · analyst lane: none |
| **Certification** | Analyst: Microsoft PL-300 (Power BI Data Analyst). Engineer: Databricks Certified Data Engineer Associate |
| **Tools** | Python, Jupyter, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, PostgreSQL, Excel, Power BI, PySpark, Databricks, Delta Lake, Airflow, dbt |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Python) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Python for data | 29 | Python basics: types, control flow, functions (6) · Lists, dicts, sets, comprehensions (3) · Files, modules, virtual environments, Jupyter (2) · NumPy (3) · pandas: loading, selecting, filtering (5) · pandas: groupby, merge, pivot, time series (5) · Cleaning: missing values, types, outliers (3) · Matplotlib and Seaborn (2) | Clean and analyse a public sales dataset. |
| Advanced SQL | 25 | Complex joins and set operations (3) · Subqueries, CTEs, recursive CTEs (3) · Window functions: ranking, running totals, lag / lead (5) · Date, string and conditional functions (3) · Indexes and execution plans (3) · Star-schema basics for analytics (2) · SQL case studies on business questions (4) · Views and stored procedures (2) | 60 graded SQL problems; three business case studies. |
| Statistics | 12 | Descriptive statistics and distributions (3) · Probability basics (2) · Sampling and confidence intervals (2) · Hypothesis testing: t-test, chi-square (3) · Correlation and simple regression (2) | Statistical summary of an experiment dataset. |
| Excel and Power BI | 29 | Excel formulas, XLOOKUP, conditional logic (4) · Pivot tables, charts, what-if analysis (3) · Excel cleaning and Power Query (3) · Power BI: getting data, Power Query transformations (5) · Data modelling: relationships, star schema (4) · DAX basics: measures, calculated columns, CALCULATE (5) · Visuals, dashboards, interactions (3) · Publishing and sharing (2) | Sales dashboard in Excel and in Power BI. |

**Phase 2 · Analyst lane (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Power BI and DAX in depth | 25 | Advanced DAX: filter context, iterators (6) · Time intelligence (4) · Advanced modelling and performance (3) · Row-level security (2) · Drill-through, bookmarks, paginated and mobile reports (3) · Power BI service: workspaces, refresh, gateways (3) · Dashboard design principles (2) · PL-300 skills review lab (2) | Executive dashboard with row-level security. |
| Analytics cases and storytelling | 12 | Framing business problems and KPIs (2) · Cases: sales, marketing funnel, operations, HR (5) · Data storytelling and presenting insights (3) · Guesstimates and analytics interview cases (2) | Two case presentations to a panel. |
| Python analytics | 16 | Exploratory data analysis workflow (4) · Cohort, funnel and RFM analysis (4) · A/B test analysis (3) · Automating reports with Python (3) · APIs and web data (2) | Customer-segmentation notebook with recommendations. |
| Machine learning for analysts | 12 | ML workflow and scikit-learn (3) · Regression (2) · Classification (3) · Clustering and segmentation (2) · Evaluating and explaining results (2) | Churn model explained to a business audience. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Analytics firms' rounds: SQL, Excel, Power BI, case and guesstimate · PL-300. |

**Phase 2 · Engineer lane (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Data modelling and warehousing | 12 | OLTP vs OLAP (2) · Dimensional modelling: facts, dimensions, slowly changing dimensions (4) · Warehouse and lakehouse concepts; Parquet and Delta formats (3) · ETL vs ELT design and data-quality checks (3) | Dimensional model for a retail dataset. |
| Spark and PySpark | 25 | Spark architecture (3) · DataFrames: transformations and actions (6) · Spark SQL (4) · Joins, aggregations and window functions at scale (4) · Partitioning, caching, performance tuning (3) · Reading and writing formats (3) · Structured streaming basics (2) | Batch pipeline over a multi-million-row dataset. |
| Databricks with a cloud data lake | 16 | Workspace, clusters, notebooks (3) · Delta Lake: ACID, time travel, MERGE (4) · Medallion architecture: bronze, silver, gold (4) · Jobs and workflows (2) · Unity Catalog basics and cloud storage connection (3) | Bronze-silver-gold pipeline on Databricks. |
| Cloud for data pipelines | 8 | Object storage as the data lake (2) · Managed database as a source system (2) · Serverless function for event-triggered ingestion (2) · Identities for pipelines (1) · Alerts for pipeline failures (1) | Ingestion that lands files in the lake when they arrive. |
| Airflow and dbt | 4 | Airflow DAGs and scheduling (2) · dbt models and tests (2) | Scheduled pipeline with dbt tests. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Data engineering rounds: SQL, PySpark, modelling, pipeline design · Databricks DE Associate. |

**Agent work for this track (AI module, part 2, 3 h):** Use agents to write and check SQL, build notebooks and refactor pipeline code, with results validated against known figures.

**Assessments:** Advanced SQL test (AI-off) · Power BI dashboard review · Statistics test · Lane practical: case presentation (analyst) or pipeline build (engineer) · AI module practical · Capstone review and demo · Mock interviews with SQL and case rounds

**Capstone options:**

- Analyst: retail or e-commerce performance dashboard with a recommendations deck
- Analyst: marketing-funnel and cohort analysis for a subscription business
- Engineer: end-to-end lakehouse pipeline (ingest, transform, serve) with data-quality checks

**By the end of the track, students can:**

- Answer business questions with advanced SQL
- Build Power BI models and dashboards with DAX
- Analyst lane: run analyses in Python and present them as decisions
- Engineer lane: build Spark and Databricks pipelines on a cloud data lake
- Use AI tools for SQL and notebooks, and check their output

---

### T6 Enterprise Platforms & Solutions Consulting

*Tier 1 · Volume · 10% of the cohort*

| | |
|---|---|
| **Target roles** | Salesforce / ServiceNow developer or administrator, implementation engineer, associate consultant |
| **Recruiters** | Platform practices of Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4 |
| **Entry** | Open, including BCA and B.Sc students. Phase 2 lane chosen by the batch's recruiter pipeline. |
| **Cloud** | None (platforms are hosted SaaS) |
| **Certification** | Salesforce Administrator, then Salesforce Platform Developer I (Salesforce lane) or ServiceNow Certified System Administrator (ServiceNow lane) |
| **Tools** | Salesforce developer orgs, Trailhead, Flow Builder, Apex, LWC, Salesforce DX, VS Code; ServiceNow personal developer instance; Postman |

*SAP is offered only if a delivery partner provides system access.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Java) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Java and OOP | 28 | Java basics and control flow (5) · Classes, inheritance, interfaces, polymorphism (8) · Collections (5) · Exceptions (3) · Strings and file I/O (2) · Unit testing with JUnit (2) · From Java to Apex: syntax comparison (3) | Small OOP project that later becomes an Apex exercise. |
| Web and JavaScript basics | 16 | HTML and CSS essentials (4) · JavaScript fundamentals (6) · DOM, events, async and fetch (4) · JSON and REST concepts (2) | Simple web form that calls a REST API. |
| CRM, ITSM and business processes | 12 | CRM: sales, service and marketing processes (3) · ITSM and ITIL 4: incident, problem, change, request (3) · ERP overview: order-to-cash, procure-to-pay (2) · Requirements gathering and user stories (2) · Process mapping (2) | Process map and user stories for a sample client. |
| Salesforce administration and declarative build | 39 | Platform, orgs, Trailhead (2) · Data model: objects, fields, relationships (5) · Security: profiles, permission sets, roles, sharing (6) · Lightning App Builder, page layouts, record types (3) · Flow Builder: record-triggered, screen and scheduled flows (8) · Validation rules and formula fields (3) · Approval processes (2) · Data management: import, Data Loader, duplicates (3) · Reports and dashboards (3) · Sales Cloud and Service Cloud features (2) · Administrator exam review (2) | A configured org for a sample client, with flows and dashboards; Trailhead superbadges. |

**Phase 2 · Salesforce developer lane (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Salesforce development: Apex and LWC | 49 | Apex fundamentals: types, classes, collections (7) · SOQL and SOSL (5) · DML and governor limits (3) · Triggers and trigger frameworks (6) · Asynchronous Apex: future, queueable, batch, scheduled (5) · Apex testing and code coverage (4) · Lightning Web Components: basics, data binding, events (8) · LWC with Apex and Lightning Data Service (5) · Salesforce DX, scratch orgs, Git deployment (3) · Platform Developer I review (3) | Custom app with triggers, batch Apex, tests over 85% coverage and LWCs. |
| Integrations and APIs | 8 | REST APIs and OAuth 2.0 (3) · Platform REST APIs and outbound callouts (3) · Middleware concepts (MuleSoft) (2) | Integration with an external REST service. |
| Consulting and solutioning | 8 | Discovery and requirements workshops (2) · Solution design: declarative vs code, fit-gap (2) · Documentation and demos (2) · Client communication and case interviews (2) | Solution design document and client demo. |
| AI-Assisted Engineering, including Agentforce | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Platform practice rounds: admin scenarios, Apex / LWC, flows, case · Administrator and PD1. |

**Phase 2 · ServiceNow lane (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| ServiceNow administration and development | 49 | Platform overview and navigation (2) · Users, groups, roles, ACLs (5) · Tables, forms, lists, dictionary (4) · ITSM: incident, problem, change, CMDB (7) · Service Catalog and request fulfilment (5) · Flow Designer and workflows (6) · Client scripts and UI policies (5) · Business rules, script includes, GlideRecord (7) · Service Portal basics (2) · Update sets and instance management (2) · CSA exam review (4) | Configured ITSM process with a catalogue item, flows and scripts. |
| Integrations and APIs | 8 | REST APIs and OAuth 2.0 (3) · ServiceNow REST API and outbound REST messages (3) · IntegrationHub concepts (2) | Integration with an external REST service. |
| Consulting and solutioning | 8 | Discovery and requirements workshops (2) · Solution design: configure vs customise, fit-gap (2) · Documentation and demos (2) · Client communication and case interviews (2) | Solution design document and client demo. |
| AI-Assisted Engineering, including Now Assist | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Platform practice rounds: ITSM scenarios, scripting, flows, case · ServiceNow CSA. |

**Agent work for this track (AI module, part 2, 3 h):** Use agents to write Apex or ServiceNow scripts and flows, plus the platform's own AI (Agentforce or Now Assist); review against platform limits.

**Assessments:** Salesforce administrator practice exam · Org configuration practical · Lane practical: Apex / LWC build or ServiceNow scripting task · Solution-design presentation · AI module practical · Capstone review and demo · Certification mock exam and mock interviews

**Capstone options:**

- Salesforce: service-desk app for a sample client with flows, Apex, LWC and an integration
- ServiceNow: employee onboarding catalogue with approvals, flows and a portal
- Either lane: a consulting case taken from discovery to a working demo

**By the end of the track, students can:**

- Configure a Salesforce org securely with flows and reports
- Build on one platform: Apex and LWC, or ServiceNow scripting and flows
- Integrate a platform with an external API
- Run a client discovery and present a solution design
- Pass the platform administrator certification and attempt the developer / CSA exam

---

### T7 DSA, DevOps & Cloud

*Tier 2 · Specialist · 10% of the cohort*

| | |
|---|---|
| **Target roles** | DevOps / cloud engineer trainee, build and release engineer |
| **Recruiters** | Product companies, GCCs and services firms' cloud practices |
| **Entry** | Comfortable in one programming language (Python or Java). |
| **Cloud** | AWS (default) · ~53 h |
| **Certification** | AZ-900 or AWS Cloud Practitioner; stretch: AZ-204 or AWS Developer – Associate |
| **Tools** | Python or Java, Linux (Ubuntu), Bash, Git, GitHub Actions, Docker, Docker Compose, Nginx, AWS or Azure |

*Kubernetes and Terraform are electives outside the 290 hours. Cloud is deployment-focused: 53 h in Phase 2.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Language refresher (Python or Java) | 16 | Syntax, types, control flow (3) · Functions and modules (3) · OOP (4) · The language's data structures (4) · Exceptions and file I/O (2) | Warm-up problem set. |
| DSA, fundamentals to intermediate | 72 | Complexity, arrays and strings (8) · Recursion and backtracking (6) · Hashing, two pointers, sliding window (8) · Linked lists, stacks, queues (7) · Sorting and binary search (6) · Trees and BSTs (8) · Heaps (5) · Graphs: BFS, DFS, topological sort, shortest paths (9) · Greedy (5) · Dynamic programming introduction (5) · Contest practice (5) | ~190 graded problems; weekly AI-off contest. |
| SQL and CS fundamentals | 17 | SQL: queries, joins, aggregation, window functions (7) · DBMS: normalisation, indexes, transactions (3) · OS: processes, threads, memory, file systems (3) · Networks: TCP/IP, DNS, HTTP/S, ports, load balancing (4) | SQL problem set; networking lab. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Linux and shell scripting | 24 | Filesystem and commands (3) · Users, groups, permissions (2) · Processes, systemd services, logs (3) · Package management (2) · Networking commands: ip, ss, curl, dig (2) · Text processing: grep, sed, awk (3) · Bash scripting: variables, loops, functions (5) · cron and automation scripts (2) · SSH and key management (2) | Server set-up and log-rotation scripts. |
| Git and CI fundamentals | 8 | Branching, merging, rebasing (3) · Pull requests and code review (2) · GitHub Actions: workflows, jobs, runners (3) | CI pipeline that lints and tests a sample app. |
| Docker | 18 | Containers vs VMs (2) · Images, containers, Dockerfile (4) · Layers, caching, multi-stage builds (3) · Volumes and networks (2) · Docker Compose for multi-service apps (4) · Registries and tagging (1) · Container security: non-root, image scanning (2) | Three-tier app running under Docker Compose. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Advanced DSA and mock coding rounds | 12 | Dynamic-programming patterns (4) · Advanced graphs: union-find, MST (3) · Mock coding rounds, AI-off (5) | Company-pattern problem sets. |
| Cloud deployment foundations | 12 | Accounts, cost guardrails, identity and least privilege (3) · Default network, security groups, ports (2) · Virtual machines and Nginx (3) · Object storage (2) · Managed database (2) | App on a VM with storage and a managed database. |
| Container registry and hosting | 17 | Registry and image life cycle (ECR / ACR) (3) · Container hosting (ECS Fargate / Container Apps) (7) · Load balancing and ingress (3) · Scaling and rolling updates (2) · Secrets and configuration (2) | Containerised app behind a load balancer. |
| Managed app platform and serverless | 8 | Elastic Beanstalk / App Service with rollbacks or slots (4) · Lambda / Functions with triggers (4) | Same app on the app platform; event-driven function. |
| CI/CD to the cloud | 8 | Pipeline design: build, test, scan, deploy (3) · GitHub Actions to the cloud with OIDC (3) · Environments, approvals, rollback (2) | Push-to-deploy pipeline with an approval step. |
| Monitoring and release practices | 8 | Logs, metrics, dashboards (3) · Alerts and on-call basics (2) · Blue-green and canary releases (2) · Incident review and runbooks (1) | Dashboard, alerts and a runbook for the capstone. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | DevOps and SDE rounds: DSA (AI-off), Linux, networking, Docker, CI/CD scenarios · AZ-900 or AWS Cloud Practitioner. |

**Agent work for this track (AI module, part 2, 3 h):** Use agents to write and fix Dockerfiles, pipelines and shell scripts; review every change through the pipeline's tests and scans.

**Assessments:** Weekly AI-off DSA contests and two proctored DSA tests · Linux and scripting practical · Docker Compose practical · 90-minute cloud deployment practical · AI module practical · Capstone review and demo · Mock coding and DevOps interviews

**Capstone options:**

- Automated delivery pipeline for a microservice app: build, test, scan, deploy, monitor, roll back
- Blue-green deployment of a web app with alerts and an incident runbook
- Event-driven file-processing system on serverless functions

**By the end of the track, students can:**

- Solve medium DSA problems under test conditions
- Administer Linux servers and automate tasks in Bash
- Containerise multi-service apps with Docker
- Build CI/CD pipelines that deploy to Azure or AWS with monitoring and rollback
- Use agents on infrastructure code safely

---

### T8 Cybersecurity & Secure Cloud

*Tier 2 · Specialist · 7% of the cohort*

| | |
|---|---|
| **Target roles** | SOC analyst, VAPT associate, GRC analyst, cloud security trainee |
| **Recruiters** | Big 4 (Deloitte, PwC, EY, KPMG), managed security providers, security product firms |
| **Entry** | Open, with networking and Linux taught early. Placed by the diagnostic. |
| **Cloud** | Azure or AWS · 21 h |
| **Certification** | CompTIA Security+ |
| **Tools** | Kali Linux, Wireshark, Nmap, Burp Suite Community, OWASP ZAP, Metasploit, OpenVAS, Splunk or Microsoft Sentinel / Wazuh, Python, a cyber range |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Python) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Networking | 29 | OSI and TCP/IP models (3) · IP addressing and subnetting (4) · Routing, switching, VLANs (3) · TCP, UDP, ports, handshakes (3) · DNS, DHCP, HTTP/S, TLS (4) · Firewalls, proxies, VPNs, IDS / IPS (4) · Packet analysis with Wireshark (5) · Topologies and segmentation (3) | Subnetting drills; packet-capture investigations. |
| Linux and scripting | 16 | Commands and filesystem (3) · Permissions, users, processes, services (3) · Logs and journald (3) · Bash scripting (3) · Python for security automation (4) | Log-parsing script that flags suspicious logins. |
| Security fundamentals | 21 | CIA triad, threats, vulnerabilities, risk (3) · Cryptography: symmetric, asymmetric, hashing, PKI (4) · Authentication, MFA, access control (3) · Malware, attack types, MITRE ATT&CK (3) · OWASP Top 10 (5) · Windows and Active Directory security basics (3) | Threat model for a sample web app. |
| SOC operations and SIEM | 29 | SOC roles, tiers, workflows (3) · Log sources: Windows, Linux, firewall, web (3) · SIEM concepts and architecture (2) · Splunk or Sentinel / Wazuh searches and queries (7) · Detection rules and alert tuning (4) · Alert triage and investigation playbooks (4) · Threat intelligence and IOCs (2) · EDR basics (2) · SOC simulation exercise (2) | Triage of 20 simulated alerts with written findings. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Vulnerability assessment and penetration testing (VAPT) | 32 | Methodology and rules of engagement (2) · Reconnaissance and scanning with Nmap (4) · Vulnerability scanning and triage (3) · Web testing with Burp Suite (5) · OWASP exploitation: SQLi, XSS, broken authentication, IDOR (7) · Network exploitation basics with Metasploit (4) · Privilege escalation basics, Linux and Windows (3) · Password attacks and hardening (2) · Reporting and CVSS risk rating (2) | Full VAPT of a deliberately vulnerable lab with a client-ready report. |
| Securing cloud deployments | 21 | Identity and least privilege (5) · Network security groups and exposure (4) · Storage security and encryption (3) · Database access and encryption (3) · Securing containers and serverless: secrets, image scanning (3) · Logging and alerts for detection (CloudTrail / Activity Log) (3) | Review and fix a misconfigured cloud deployment. |
| GRC and incident response | 12 | Governance, risk management, controls (2) · ISO 27001, NIST CSF, CIS Controls (3) · India's DPDP Act and privacy basics (2) · Incident response life cycle and playbooks (3) · Tabletop exercise (2) | Risk register and an incident-response playbook. |
| AI-Assisted Engineering: AI log triage and the security of AI agents | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone (SOC lab or CTF) | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | SOC / VAPT / GRC rounds: networking, OWASP, log analysis scenarios · CompTIA Security+. |

**Agent work for this track (AI module, part 2, 3 h):** Use AI for log triage and detection-rule drafting, then verify; attack and defend an AI agent (prompt injection, tool misuse).

**Assessments:** Networking and subnetting test · SIEM investigation practical · VAPT report review · Cloud security review practical · AI module practical · Capstone review and demo · Security+ mock exam and mock interviews

**Capstone options:**

- Build a small SOC: log pipeline, SIEM rules, alert playbooks and a simulated incident
- VAPT engagement on a lab application with a client-ready report
- Secure-by-default cloud deployment with an audit and remediation report

**By the end of the track, students can:**

- Analyse network traffic and logs to investigate alerts
- Write and tune SIEM detections
- Run a basic VAPT and report findings with risk ratings
- Secure identity, storage and workloads on Azure or AWS
- Use AI for security work and defend against AI-specific attacks

---

### T9 Python Backend & AI Applications

*Tier 2 · Specialist · 7% of the cohort*

| | |
|---|---|
| **Target roles** | Python backend developer, AI application developer trainee |
| **Recruiters** | GCCs, product firms and analytics firms building data and AI features |
| **Entry** | Open. Placed by the Placement Core diagnostic. |
| **Cloud** | AWS (default) · 25 h |
| **Certification** | AWS Cloud Practitioner (or AZ-900 on Azure batches) |
| **Tools** | Python 3.12, pytest, FastAPI, Django, Django REST Framework, SQLAlchemy, Alembic, PostgreSQL, Redis, Celery, pgvector / Chroma, LLM APIs (Claude, OpenAI, Gemini), Docker, GitHub Actions |

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Python) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Python | 37 | Syntax, types, operators, control flow (5) · Strings and formatting (3) · Lists, tuples, dicts, sets, comprehensions (6) · Functions, arguments, lambdas, scope (5) · Modules, packages, venv, pip (3) · File I/O, JSON, CSV (3) · Exceptions (2) · Regular expressions (2) · Standard library: datetime, collections, itertools (3) · pytest basics (3) · Debugging and logging (2) | Command-line expense tracker with tests. |
| Advanced Python and OOP | 12 | Classes, inheritance, dunder methods (4) · Dataclasses and type hints (2) · Iterators, generators, decorators, context managers (4) · Threads vs asyncio (2) | Refactor the tracker into typed classes. |
| Web basics | 12 | HTTP, REST, JSON (3) · HTML and CSS essentials (3) · JavaScript and fetch basics (4) · Templates and forms (2) | Simple front end that calls an API. |
| FastAPI and Django | 34 | FastAPI routing, parameters, Pydantic models (6) · Dependency injection and middleware (3) · SQLAlchemy ORM and Alembic migrations (6) · CRUD API with PostgreSQL (4) · Django project structure, models, admin (5) · Django views, templates, forms (4) · Django REST Framework basics (4) · pytest for APIs (2) | CRUD API in FastAPI and an admin site in Django. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| REST, authentication and ORM in depth | 16 | API design: versioning, pagination, errors (3) · OAuth2, JWT, password hashing (4) · Authorisation and roles (2) · ORM relationships, query optimisation, N+1 (3) · Caching with Redis (2) · API security: rate limiting, input validation, CORS (2) | Secured, cached API with role-based access. |
| LLM API integration and RAG basics | 20 | LLM APIs: messages, parameters, streaming (3) · Structured output and tool calling (3) · Prompt templates in code (2) · Embeddings and vector search (pgvector / Chroma) (3) · RAG pipeline: chunking, retrieval, grounding (5) · Evaluating outputs and handling failures (2) · Cost, latency, rate limits (2) | Document Q&A service with citations and an evaluation set. |
| Async tasks and testing | 4 | Background tasks with Celery / RQ (2) · Integration tests and mocking LLM calls (2) | Async job queue with tests. |
| Cloud Deployment Essentials (AWS default) | 25 | Shared module: see Part A, A4. | See Part A, A4. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | Python backend rounds: Python, SQL, API design, DSA (AI-off) · AWS Cloud Practitioner. |

**Agent work for this track (AI module, part 2, 3 h):** Build API endpoints and LLM integrations with an agent from a spec; review the tests and the prompt-handling code.

**Assessments:** Python module test · FastAPI / Django practical · RAG service review with its evaluation results · 90-minute cloud deployment practical · AI module practical · Capstone review and demo · Two AI-off mock coding rounds

**Capstone options:**

- AI-powered support desk: FastAPI backend, RAG over help articles, ticket workflow
- Document intelligence service: upload, extract, search and summarise
- Recruitment assistant: job and resume matching with an LLM and a review dashboard

**By the end of the track, students can:**

- Write clean, typed, tested Python
- Build secure REST APIs with FastAPI or Django on PostgreSQL
- Integrate LLM APIs and build a basic RAG service with evaluation
- Deploy and monitor the service on AWS or Azure
- Use agentic coding tools with review and tests

---

### T10 Product Engineering (Advanced DSA + System Design)

*Tier 3 · Premium · 6% of the cohort*

| | |
|---|---|
| **Target roles** | SDE, SDE intern, engineer trainee |
| **Recruiters** | Amazon, Microsoft, Google, Bosch, Zscaler, other GCCs and product firms |
| **Entry** | By assessment: top ~5–8% of the cohort on the Placement Core diagnostic. |
| **Cloud** | None (optional self-paced deployment) |
| **Certification** | None required: competitive-programming record and a system-design project are the proof |
| **Tools** | C++ (STL) or Java, LeetCode / Codeforces / CodeChef, draw.io / Excalidraw, Git |

*Phase 1 replaces the standard Placement Core with a deeper version. No cloud module; students may deploy the capstone using the T1 lab guides, self-paced.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| C++ or Java | 20 | Syntax, types, control flow (3) · Functions, recursion, references and pointers (C++) (3) · OOP (4) · STL or Collections in depth (6) · Fast I/O and contest templates (2) · Debugging and testing (2) | Template library for contests. |
| DSA, fundamentals to advanced | 100 | Complexity and math basics (5) · Arrays, strings, prefix sums (9) · Two pointers, sliding window (6) · Hashing (4) · Recursion and backtracking (8) · Sorting and binary search on the answer (8) · Linked lists (5) · Stacks, queues, monotonic stack (6) · Trees, BSTs, traversals (10) · Heaps and priority queues (4) · Tries (3) · Graphs: BFS, DFS, topological sort (8) · Shortest paths, union-find, MST (7) · Greedy (4) · Dynamic programming: 1D, 2D, knapsack, LIS, LCS (9) · Weekly contests and upsolving (4) | ~300 graded problems; weekly rated contests. |
| CS fundamentals | 25 | OOP principles and SOLID (3) · OS: processes, threads, scheduling, synchronisation, deadlocks (6) · OS: memory, paging, virtual memory (3) · DBMS: normalisation, transactions, indexing, concurrency control (5) · Networks: OSI, TCP / UDP, HTTP, DNS (5) · Interview Q&A drills (3) | Weekly viva-style quizzes. |
| SQL | 10 | Queries, joins, aggregation (3) · Subqueries and window functions (3) · Indexes and query plans (1) · SQL interview problems (3) | 50 graded SQL problems. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Advanced DSA and competitive programming | 38 | Advanced DP: bitmask, trees, digit DP (8) · Advanced graphs: SCC, bridges, Dijkstra variants (6) · Segment trees and Fenwick trees (5) · String algorithms: KMP, Z, hashing (4) · Number theory and combinatorics (3) · Timed contests and upsolving (7) · Company-tagged problem sets (5) | Rated-contest targets set per student. |
| Low-level design (LLD / OOD) | 21 | SOLID and clean code (2) · UML and class diagrams (2) · Design patterns: creational, structural, behavioural (7) · Concurrency in design (2) · Case studies: parking lot, elevator, expense splitter, ticket booking (8) | Four LLD case studies coded and reviewed. |
| High-level design (HLD) basics | 16 | Scalability, latency, throughput (2) · Load balancing, caching, CDN (2) · SQL vs NoSQL, replication, sharding (3) · Queues and event-driven systems (2) · API design and rate limiting (2) · Case studies: URL shortener, news feed, chat (5) | Three HLD write-ups with diagrams. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 15 | Design review (2) · Build (8) · Testing (2) · Documentation and demo (3) | A system-design project built to its LLD, with tests. Shorter than other tracks to protect DSA time. |
| Mock interviews | 15 | DSA mock interviews, AI-off (6) · LLD / HLD mocks (4) · CS fundamentals and project rounds (3) · Resume and profiles: LeetCode, Codeforces, GitHub (2) | Mapped to product-company and GCC interview loops. |

**Agent work for this track (AI module, part 2, 3 h):** Use an agent to implement and refactor an LLD design under review; DSA practice and mocks stay AI-off.

**Assessments:** Weekly rated contests (AI-off) · Two proctored DSA tests per phase · CS fundamentals viva · LLD case-study reviews · HLD write-up reviews · AI module practical · Product-company mock interview loops

**Capstone options:**

- Rate-limited URL shortener with analytics, designed and built to its LLD
- Real-time chat service with presence and message history
- Ticket-booking service with concurrency-safe seat locking

**By the end of the track, students can:**

- Solve medium–hard DSA problems within interview time limits
- Explain OS, DBMS and networking concepts at interview depth
- Design classes and apply patterns in LLD rounds
- Reason about scale in HLD rounds
- Show a strong contest record and a well-designed project

---

### T11 Applied GenAI & Agentic AI Engineering

*Tier 3 · Premium · 3% of the cohort*

| | |
|---|---|
| **Target roles** | AI application engineer trainee: RAG, agents, evaluation, fine-tuning and LLMOps |
| **Recruiters** | GCCs and product firms with AI teams; services firms' AI practices |
| **Entry** | By assessment, with Python fluency required. |
| **Cloud** | AWS (default) · 10 h |
| **Certification** | None required: a deployed, evaluated AI application is the proof |
| **Tools** | Python, NumPy, pandas, scikit-learn, PyTorch, Hugging Face, LLM APIs (Claude, OpenAI, Gemini), LangChain / LlamaIndex, LangGraph, MCP, pgvector / Chroma, FastAPI, Docker |

*Shares about three-quarters of its content with T12 Forward Deployed Engineering: the Placement Core, the AI module, Python, ML, LLM APIs, RAG, agents and evaluation. T11 goes deeper into the models (Math for ML, deep learning, fine-tuning and LLMOps); T12 goes into customer delivery.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Python) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Advanced Python and data libraries | 21 | Python idioms, type hints, OOP review (3) · NumPy (3) · pandas (5) · Visualisation (2) · APIs, async and HTTP clients (3) · Packaging, testing, Git hygiene (3) · FastAPI for model serving (2) | Data-processing package with tests. |
| Math for ML | 12 | Linear algebra: vectors, matrices, dot products (4) · Calculus: derivatives and gradients (2) · Probability and statistics (4) · Optimisation and gradient descent (2) | Gradient descent implemented from scratch. |
| Machine learning fundamentals | 37 | ML workflow and problem framing (3) · Preprocessing and feature engineering (4) · Linear and logistic regression (5) · Decision trees and ensembles: random forest, XGBoost (6) · SVM and k-NN (3) · Clustering and dimensionality reduction: k-means, PCA (4) · Evaluation, cross-validation, metrics (4) · Bias, overfitting, regularisation (2) · scikit-learn pipelines (3) · End-to-end ML project (3) | End-to-end model with a written evaluation. |
| Deep learning and transformers | 25 | Neural networks and backpropagation (4) · PyTorch basics (5) · CNN overview (2) · Sequence models overview (2) · Attention and the transformer architecture (5) · Tokenisation and embeddings (2) · Pretrained models with Hugging Face (3) · Fine-tuning overview (LoRA) (2) | Text classifier with a pretrained transformer. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| LLM APIs and prompting | 8 | Messages API, parameters, streaming (2) · Structured outputs and tool calling (2) · Prompt engineering and context management (2) · Open-weight models and local inference (2) | Structured-extraction service. |
| RAG and vector databases | 17 | Embeddings and similarity (3) · Vector databases: pgvector, Chroma, Pinecone (3) · Chunking and document parsing (3) · Hybrid search and reranking (3) · RAG pipelines with LangChain / LlamaIndex (3) · RAG failure modes and fixes (2) | RAG over a real document set, measured against an evaluation set. |
| Agents and tool use | 17 | Agent patterns: ReAct, planner-executor (4) · Tool use and function calling (3) · MCP: servers, clients, tool connections (3) · Multi-step workflows and state with LangGraph (3) · Memory and multi-agent basics (2) · Human-in-the-loop and guardrails (2) | Agent that completes a multi-step task through MCP tools. |
| Evaluation and guardrails | 8 | Evaluation sets and metrics (2) · LLM-as-judge and regression testing (2) · Guardrails, prompt injection, safety (2) · Observability and tracing (2) | Evaluation harness run in CI. |
| Fine-tuning, open-weight models and LLMOps | 7 | When to prompt, retrieve or fine-tune (2) · Dataset preparation and LoRA / QLoRA fine-tuning (2) · Serving open-weight models (vLLM, Ollama) (1) · Prompt and model versioning, LLMOps and monitoring (2) | A LoRA-tuned small model compared with prompting and RAG on the same task. |
| Deploying AI applications | 8 | Packaging as a container or serverless function (3) · Documents in object storage (2) · Scoped identity (2) · Monitoring latency, errors and usage (1) | RAG or agent app deployed on AWS or Azure. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | AI engineer rounds: Python, ML concepts, RAG and agent design, a take-home build. |

**Agent work for this track (AI module, part 2, 3 h):** Connect agents to tools through MCP; build and test an MCP server for the capstone.

**Assessments:** ML fundamentals test · Deep-learning lab review · RAG evaluation review · Agent build practical · AI module practical · Capstone review and demo · Mock interviews with a take-home build

**Capstone options:**

- Domain RAG assistant (for example, policy or product documents) with evaluation and guardrails
- Agentic workflow that completes a business task through MCP tools with human approval
- Fine-tuned open-weight model for a domain task, served and compared with an API model on quality, cost and latency

**By the end of the track, students can:**

- Build and evaluate classical ML and transformer models
- Build RAG systems and measure their quality
- Build agents with tool use and MCP, with guardrails
- Deploy and monitor AI applications on AWS or Azure
- Fine-tune and serve open-weight models, and run LLM applications with versioning and monitoring

---

### T12 Forward Deployed Engineering (FDE)

*Tier 3 · Premium · 3% of the cohort*

| | |
|---|---|
| **Target roles** | Forward-deployed engineer, AI deployment / solutions engineer, customer engineer trainee |
| **Recruiters** | AI product companies and start-ups with forward-deployed or solutions roles; GCC AI-enablement teams; services firms' AI and consulting practices |
| **Entry** | By assessment: Python fluency plus a short problem-solving and communication interview. Shares its selection test with T11. |
| **Cloud** | AWS (default) · 10 h |
| **Certification** | None required: a customer-style engagement with a deployed, measured prototype is the proof |
| **Tools** | Python, pandas, scikit-learn, Hugging Face, FastAPI, React + TypeScript, PostgreSQL, LLM APIs (Claude, OpenAI, Gemini), LangChain / LlamaIndex, LangGraph, MCP, pgvector, Docker, Terraform (basics), GitHub Actions |

*Kept as a separate track at LPU's request. It shares about three-quarters of its content with T11 (Placement Core, AI module, Python, ML, LLM APIs, RAG, agents, evaluation, capstone format). In place of Math for ML, deep-learning depth and fine-tuning, T12 adds web front ends, data integration, forward-deployed practice and deployment into the customer's environment.*

**Phase 1 (170 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| Placement Core (DSA in Python) | 60 | Shared module: see Part A, A2. | See Part A, A2. |
| AI Literacy (AI module, part 1) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Advanced Python and data libraries | 21 | Python idioms, type hints, OOP review (3) · NumPy (3) · pandas (5) · Visualisation (2) · APIs, async and HTTP clients (3) · Packaging, testing, Git hygiene (3) · FastAPI for model serving (2) | Data-processing package with tests. |
| Machine learning fundamentals (applied) | 29 | ML workflow and problem framing (3) · Preprocessing and feature engineering (4) · Linear and logistic regression (3) · Decision trees and ensembles: random forest, XGBoost (4) · Clustering and dimensionality reduction (3) · Evaluation, cross-validation, metrics (4) · Bias, overfitting, regularisation (2) · scikit-learn pipelines (3) · End-to-end ML project (3) | End-to-end model on a business dataset, explained to a non-technical reader. |
| Deep learning and transformers (applied) | 16 | Neural networks and backpropagation (3) · PyTorch basics (2) · Attention and the transformer architecture (4) · Tokenisation and embeddings (2) · Pretrained models with Hugging Face (3) · Fine-tuning overview (LoRA) (2) | Text classifier with a pretrained transformer. |
| Web front ends for AI applications | 16 | HTML, CSS and responsive layout essentials (3) · JavaScript and TypeScript essentials (4) · React components, state and hooks (4) · Forms, tables and charts for business users (2) · Calling APIs and streaming responses into the UI (2) · Accessibility and usability basics (1) | A React front end for a model API, used by a non-technical tester. |
| Data integration: SQL, APIs and files | 13 | Working with a customer's database: SQL in practice (3) · REST and GraphQL APIs, webhooks, OAuth clients (3) · Spreadsheets, PDFs and messy files (3) · Small ETL pipelines and scheduling (2) · Data privacy: masking, minimisation and access (2) | Pipeline that pulls from an API and a spreadsheet into PostgreSQL. |

**Phase 2 (120 h)**

| Module | Hours | Topics (hours) | Labs / output |
|---|---|---|---|
| LLM APIs and prompting | 8 | Messages API, parameters, streaming (2) · Structured outputs and tool calling (2) · Prompt engineering and context management (2) · Open-weight models and local inference (2) | Structured-extraction service. |
| RAG and vector databases | 12 | Embeddings and similarity (2) · Vector databases: pgvector, Chroma, Pinecone (2) · Chunking and document parsing (2) · Hybrid search and reranking (2) · RAG pipelines with LangChain / LlamaIndex (2) · RAG failure modes and fixes (2) | RAG over a customer's documents, measured against an evaluation set. |
| Agents, tool use and integrations | 13 | Agent patterns: ReAct, planner-executor (3) · Tool use and function calling (3) · MCP: servers, clients, tool connections (3) · Multi-step workflows and state with LangGraph (2) · Human-in-the-loop and guardrails (2) | Agent that updates a CRM or ticketing sandbox through MCP tools, with approval. |
| Evaluation and guardrails | 8 | Evaluation sets and metrics (2) · LLM-as-judge and regression testing (2) · Guardrails, prompt injection, safety (2) · Observability and tracing (2) | Evaluation harness run in CI. |
| Forward-deployed engineering practice | 16 | Customer discovery, problem framing and success measures (3) · Working inside the customer's systems: access, data and security reviews (3) · Rapid prototyping and iteration with the customer's data (3) · Hardening a prototype: logging, error handling, cost and latency (3) · Solution design documents, ROI and trade-offs (2) · Demos, stakeholder updates, handover and training (2) | A three-day simulated customer engagement, from discovery call to handover. |
| Deploying into the customer's environment | 8 | Containers and serverless deployment (2) · Private networking, secrets and scoped identity (2) · Infrastructure as code basics (Terraform) (2) · Monitoring, alerts and usage reporting (2) | Prototype deployed into a separate 'customer' account on AWS or Azure. |
| AI-Assisted Engineering (AI module, part 2) | 15 | Shared module: see Part A, A3. | See Part A, A3. |
| Capstone | 25 | Shared module: see Part A, A5. | See Part A, A5. |
| Interview & certification readiness | 15 | Shared module: see Part A, A6. | FDE rounds: Python and SQL, a live build against an API, a customer case interview, and a take-home prototype. |

**Agent work for this track (AI module, part 2, 3 h):** Use an agent on an unfamiliar customer codebase: read it, plan an integration, make a reviewed change and connect it to an MCP tool.

**Assessments:** Python and ML test · Front-end and data-integration practical · RAG and agent build practical · Simulated customer engagement review: discovery, demo, handover · AI module practical · Capstone review and demo with the partner · Mock interviews: live build and customer case

**Capstone options:**

- Forward-deployed engagement with a partner organisation: discovery, prototype on their data, deployment and handover
- AI integration into an existing business system (CRM, ticketing or ERP sandbox) through APIs and MCP, with human approval
- Document-processing pipeline for a back office, with a business-user front end, measured against the manual process

**By the end of the track, students can:**

- Turn a vague customer problem into a scoped AI use case with success measures
- Build full-stack AI prototypes (React, FastAPI, LLM APIs, RAG, agents) on a customer's data
- Integrate securely with existing systems through APIs, webhooks and MCP
- Deploy, monitor and hand over the solution in the customer's cloud (AWS or Azure)
- Explain trade-offs, cost and results to technical and business stakeholders

---

## Appendix: hours by block

| Track | Core / DSA | AI | Foundation | Specialisation | Cloud | Capstone | Interview | Total |
|---|---|---|---|---|---|---|---|---|
| T1 | 60 | 30 | 95 | 40 | 25 | 25 | 15 | **290** |
| T2 | 60 | 30 | 95 | 40 | 25 | 25 | 15 | **290** |
| T3 | 60 | 30 | 95 | 40 | 25 | 25 | 15 | **290** |
| T4 | 60 | 30 | 95 | 53 | 12 | 25 | 15 | **290** |
| T5 (Analyst lane) | 60 | 30 | 95 | 65 | 0 | 25 | 15 | **290** |
| T5 (Engineer lane) | 60 | 30 | 95 | 57 | 8 | 25 | 15 | **290** |
| T6 (Salesforce developer lane) | 60 | 30 | 95 | 65 | 0 | 25 | 15 | **290** |
| T6 (ServiceNow lane) | 60 | 30 | 95 | 65 | 0 | 25 | 15 | **290** |
| T7 | 105 | 30 | 50 | 12 | 53 | 25 | 15 | **290** |
| T8 | 60 | 30 | 95 | 44 | 21 | 25 | 15 | **290** |
| T9 | 60 | 30 | 95 | 40 | 25 | 25 | 15 | **290** |
| T10 | 155 | 30 | 0 | 75 | 0 | 15 | 15 | **290** |
| T11 | 60 | 30 | 95 | 57 | 8 | 25 | 15 | **290** |
| T12 | 60 | 30 | 95 | 57 | 8 | 25 | 15 | **290** |

Cloud hours are counted separately from specialisation here. In T7 the Core column is the language refresher, DSA and SQL / CS fundamentals block; in T10 it is the deeper Phase 1 block that replaces the Core.
