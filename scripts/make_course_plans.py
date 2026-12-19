"""Generate the detailed course plans for the 12 finalised tracks.

Writes LPU_Track_Course_Plans.md and site-plans/index.html from the data below.
Every module's topic hours must add up to the module, every phase to 170 / 120,
and every track (and lane) to 290: the script stops if any total is off.

Usage: python3 scripts/make_course_plans.py
Then build the PDF with python3 scripts/build_pdfs.py.
"""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD_OUT = os.path.join(ROOT, "LPU_Track_Course_Plans.md")
HTML_OUT = os.path.join(ROOT, "site-plans", "index.html")

KIND = {  # block type: label, colour
    "core": ("Placement Core / DSA", "#14161B"), "ai": ("AI module", "#6A35E8"),
    "fnd": ("Track foundation", "#0A5CFF"), "spc": ("Specialisation", "#9DBBFF"),
    "cld": ("Cloud", "#0E8C8C"), "cap": ("Capstone", "#00804A"), "int": ("Interview & certification", "#B9BDC4"),
}
TIER = {1: ("Tier 1 · Volume", "#D42A1E"), 2: ("Tier 2 · Specialist", "#0A5CFF"), 3: ("Tier 3 · Premium", "#B87D00")}

# ---------------------------------------------------------------- shared modules (Part A)
SHARED = {
    "core": dict(title="Placement Core", hours=60, ref="A2", groups=[
        ("DSA in the track's language", 40, [
            ("Complexity analysis, arrays and strings", 6), ("Recursion and backtracking basics", 4),
            ("Hashing (maps, sets), two pointers, sliding window", 5), ("Linked lists, stacks and queues", 5),
            ("Sorting, searching and binary-search patterns", 5), ("Trees and binary search trees", 5),
            ("Heaps and priority queues", 3), ("Graphs: BFS, DFS, shortest-path basics", 4),
            ("Greedy and an introduction to dynamic programming", 3)],
         "A graded list of ~120 problems, easy to medium. About 1–2 hours of self-practice a day on a practice platform. Weekly AI-off contest."),
        ("SQL and DBMS", 12, [
            ("Relational model, keys, normalisation", 2), ("SELECT, filtering, sorting, aggregation", 3),
            ("Joins and subqueries", 3), ("Window functions and CTEs", 2),
            ("Transactions, indexes, ACID", 1), ("Schema design exercise", 1)],
         "30 graded SQL problems on a shared practice database."),
        ("CS fundamentals, Git and Linux", 8, [
            ("OOP concepts recap", 2), ("OS essentials: processes, threads, memory, scheduling", 1),
            ("Networks: TCP/IP, DNS, HTTP", 1), ("Git and GitHub: branches, pull requests", 2),
            ("Linux command line", 2)],
         "Every assignment from here on is submitted through a GitHub pull request."),
    ], note="Taught as a parallel strand through Phase 1, alongside the track foundation. DSA is taught in the track's own language. T7 and T10 replace it with a deeper DSA block, shown in their plans."),
    "ai1": dict(title="AI Literacy (AI module, part 1)", hours=15, ref="A3", groups=[
        ("AI Literacy", 15, [
            ("How LLMs work, and where they fail: tokens, context windows, hallucination", 3),
            ("Prompting and context for engineering work: specs, constraints, examples, acceptance criteria", 3),
            ("AI as a tutor, not a shortcut: explaining code, generating practice problems", 2),
            ("AI assistants in the IDE: completion, chat, inline edits; reading and testing what they write", 4),
            ("Responsible use: private data and secrets, licences, academic integrity, insecure code", 3)],
         "Weekly short labs inside the student's own track code. DSA practice and tests stay AI-off."),
    ], note="Phase 1, one hour a day on days 5–19, once students can write and run code in their track language."),
    "ai2": dict(title="AI-Assisted Engineering (AI module, part 2)", hours=15, ref="A3", groups=[
        ("AI-Assisted Engineering", 15, [
            ("Agentic coding tools: Claude Code, Codex, Google Antigravity; scoped permissions; AGENTS.md / CLAUDE.md", 3),
            ("Plan → build → verify: spec to agent, review the plan and diff, tests as the guardrail", 4),
            ("Git workflow with agents: branches, small commits, pull requests for AI-written changes", 2),
            ("Agent work for the track (see each track plan)", 3),
            ("Risks and limits: secrets, prompt injection, invented dependencies, cost, when not to use an agent", 2),
            ("Practical assessment: timed task on an unfamiliar repository", 1)],
         "Labs run on any of the three tools, so a batch is never blocked if one is unavailable."),
    ], note="Phase 2, just before and into the capstone, so students use agents on the capstone with review notes."),
    "cloud": dict(title="Cloud Deployment Essentials (Azure or AWS)", hours=25, ref="A4", groups=[
        ("Cloud Deployment Essentials", 25, [
            ("Account, cost guardrails and identity (IAM / Entra ID, budgets, MFA)", 2),
            ("Hosting on a virtual machine behind Nginx (EC2 / Virtual Machines)", 4),
            ("Static front end and file storage (S3 / Blob Storage)", 3),
            ("Managed database, backup and restore (RDS / Azure Database)", 2),
            ("Managed app platform, rolling update, rollback (Elastic Beanstalk / App Service)", 3),
            ("Containers: Docker, registry, hosting (ECR + ECS Fargate / ACR + Container Apps)", 5),
            ("Serverless functions with HTTP and storage triggers (Lambda / Functions)", 2),
            ("Monitoring and troubleshooting (CloudWatch / Azure Monitor)", 2),
            ("Continuous deployment with GitHub Actions and short-lived credentials", 2)],
         "Every lab deploys the student's own track application. Assessed by the 90-minute deployment practical."),
    ], note="Used in T1, T2 (on AWS), T3 and T9, in Phase 2 after the backend framework. Scope is deployment and hosting only."),
    "cap": dict(title="Capstone", hours=25, ref="A5", groups=[
        ("Capstone", 25, [
            ("Problem, scope and design review", 3), ("Build sprint 1", 7), ("Build sprint 2", 7),
            ("Testing and security review", 3), ("Deployment and monitoring", 2),
            ("Documentation, AI review notes and demo", 3)],
         "Teams of 3–4, one GitHub repository, deployed where the track uses cloud, reviewed by a trainer and a guest from industry."),
    ], note="Last two weeks of Phase 2 (days 15–23). Agents are used openly, with review notes on every AI-written change."),
    "int": dict(title="Interview & certification readiness", hours=15, ref="A6", groups=[
        ("Interview & certification readiness", 15, [
            ("Company-pattern online tests, AI-off", 4), ("Technical mock interviews", 5),
            ("Project walkthrough and resume review", 2), ("Certification preparation and practice exam", 4)],
         "Mapped to the anchor recruiters' tests for the track (see each plan)."),
    ], note="Final week of Phase 2 (days 20–24), ending just before the drive season. Aptitude and HR preparation sit outside the 290 hours."),
}

def S(key, label=None, extra=""):
    """A shared-module row inside a track plan."""
    m = SHARED[key]
    kind = {"core": "core", "ai1": "ai", "ai2": "ai", "cloud": "cld", "cap": "cap", "int": "int"}[key]
    units = [(f"{g[0]}", g[1]) for g in m["groups"]] if key == "core" else m["groups"][0][2]
    return dict(name=label or m["title"], hours=m["hours"], kind=kind, units=units,
                lab=extra or f"See Part A, {m['ref']}.", shared=m["ref"])

def M(name, hours, kind, units, lab):
    return dict(name=name, hours=hours, kind=kind, units=units, lab=lab, shared=None)

# ---------------------------------------------------------------- tracks (Part B)
T = []

T.append(dict(code="T1", name="Java Full Stack", tier=1, share=16, cloud="Azure (default) · 25 h",
  roles="Java / full-stack developer trainee: GenC, ASE, SE and their premium bands (GenC Next/Pro, AASE, DSE/SP, Digital/Prime)",
  recruiters="Cognizant, Capgemini, Accenture, Infosys, TCS, Wipro, HCLTech, LTIMindtree",
  entry="Open. Placed by the Placement Core diagnostic.",
  cert="AZ-900 (Azure batches) or AWS Cloud Practitioner (AWS batches)",
  tools="Java 21, IntelliJ IDEA / VS Code, Maven, JUnit 5, Mockito, React (Vite), Spring Boot 3, MySQL / PostgreSQL, Postman, Docker, GitHub Actions",
  p1=[S("core", "Placement Core (DSA in Java)"), S("ai1"),
      M("Core Java and OOP", 45, "fnd", [("Java basics, JVM, types, control flow", 5), ("Classes, objects, constructors, encapsulation", 5),
        ("Inheritance, polymorphism, abstraction, interfaces", 6), ("Exceptions", 2), ("Strings and wrapper classes", 2),
        ("Collections framework: List, Set, Map, iterators", 7), ("Generics", 2), ("Lambdas, functional interfaces, streams", 5),
        ("File I/O and JDBC with MySQL / PostgreSQL", 5), ("Multithreading basics and concurrency utilities", 3), ("Maven and JUnit 5 basics", 3)],
        "Library-management console app; JDBC CRUD app with unit tests."),
      M("HTML, CSS and JavaScript", 30, "fnd", [("HTML5, semantic markup, forms", 3), ("CSS box model, flexbox, grid", 5),
        ("Responsive design with Bootstrap or Tailwind", 3), ("JavaScript fundamentals: types, functions, scope, closures", 6),
        ("DOM and events", 4), ("ES6+: modules, destructuring, spread", 3), ("Async JavaScript: promises, async/await, fetch", 4),
        ("JSON and calling a public REST API", 2)], "Responsive portfolio site; a page that consumes a public API."),
      M("React", 20, "fnd", [("Components, JSX, props", 3), ("State, events, hooks (useState, useEffect)", 4),
        ("Lists, forms, controlled inputs", 3), ("React Router", 3), ("API calls with loading and error states", 3),
        ("Context and custom hooks", 2), ("React Testing Library basics", 2)], "Task-manager front end against a mock API.")],
  p2=[M("Spring Boot, JPA, REST, Security and microservices intro", 40, "spc", [("Spring core: IoC, dependency injection, beans", 4),
        ("Spring Boot setup, configuration, profiles", 2), ("REST controllers, DTOs, validation, exception handling", 7),
        ("Spring Data JPA, Hibernate, entity relationships", 7), ("Transactions and pagination", 2),
        ("Spring Security: authentication, JWT, roles", 6), ("Testing with JUnit 5, Mockito, MockMvc", 4),
        ("OpenAPI / Swagger docs and Postman collections", 2), ("Microservices intro: splitting a service, REST between services, config", 4),
        ("Docker for Spring Boot", 2)], "REST API for the React app from Phase 1, secured with JWT, with tests and Swagger docs."),
      S("cloud", "Cloud Deployment Essentials (Azure default)"), S("ai2"), S("cap"),
      S("int", extra="TCS NQT / Digital, Cognizant GenC Next, Infosys SP / DSE, Accenture AASE patterns · AZ-900 or AWS Cloud Practitioner.")],
  ai3="Generate and repair Spring Boot tests with an agent; refactor a controller layer; review the diff against the test suite.",
  capstones=["Order management and e-commerce platform (React + Spring Boot + PostgreSQL)", "Campus placement portal with student, recruiter and admin roles",
             "Hospital appointment and billing system with role-based access"],
  assess=["Java module test (MCQ + coding) and mini-project", "React mini-project review", "Spring Boot API practical: build and test an endpoint set in 3 hours",
          "90-minute cloud deployment practical", "AI module practical", "Capstone review and demo", "Two AI-off mock coding rounds"],
  outcomes=["Solve easy–medium DSA problems in Java under test conditions", "Build a React front end and a secured Spring Boot REST API backed by a relational database",
            "Write unit and API tests for their own code", "Deploy, monitor and roll back the application on Azure or AWS",
            "Use agentic coding tools with review and tests, and explain every change in an interview"]))

T.append(dict(code="T2", name=".NET Full Stack", tier=1, share=6, cloud="AWS (fixed) · 25 h",
  roles=".NET developer trainee, associate software engineer (.NET), full stack developer (.NET + Angular)",
  recruiters="Microsoft / .NET practices of Capgemini, Accenture, Cognizant, Infosys, TCS, Wipro, HCLTech, LTIMindtree; .NET-based BFSI GCCs",
  entry="Open. Placed by the Placement Core diagnostic.", cert="AWS Certified Cloud Practitioner (optional)",
  tools=".NET 8 SDK, C#, Visual Studio / VS Code, xUnit, Moq, Entity Framework Core, SQL Server / PostgreSQL, Angular, TypeScript, Docker, GitHub Actions, AWS",
  p1=[S("core", "Placement Core (DSA in C#)"), S("ai1"),
      M("C# and .NET fundamentals", 45, "fnd", [(".NET platform, SDK, CLI, project structure", 3), ("C# syntax, types, control flow", 5),
        ("Classes, properties, constructors, encapsulation", 5), ("Inheritance, interfaces, abstract classes, polymorphism", 5),
        ("Exceptions and debugging", 2), ("Collections and generics", 6), ("Delegates, events, lambdas", 3), ("LINQ", 6),
        ("async / await and tasks", 4), ("File I/O and ADO.NET with SQL Server", 4), ("NuGet and xUnit basics", 2)],
        "Inventory console app using LINQ; ADO.NET CRUD app with xUnit tests."),
      M("HTML, CSS, JavaScript and TypeScript", 30, "fnd", [("HTML5 and forms", 4), ("CSS, flexbox, grid, responsive design", 5),
        ("JavaScript fundamentals", 7), ("DOM and events", 3), ("Async JavaScript and fetch", 3),
        ("TypeScript: types, interfaces, classes, generics", 6), ("npm and build tooling", 2)], "Responsive site rebuilt in TypeScript."),
      M("Angular", 20, "fnd", [("Architecture, components, templates, data binding", 4), ("Directives and pipes", 3),
        ("Services and dependency injection", 2), ("Routing and guards", 2), ("Template-driven and reactive forms", 3),
        ("HttpClient and RxJS basics", 4), ("Testing basics", 2)], "Angular front end for a product catalogue against a mock API.")],
  p2=[M("ASP.NET Core, Entity Framework Core, Identity / JWT and testing", 40, "spc", [("ASP.NET Core fundamentals: middleware, DI, configuration", 4),
        ("Web API: controllers, routing, model binding, validation", 7), ("MVC and Razor basics", 3),
        ("Entity Framework Core: DbContext, migrations, relationships", 7), ("LINQ to Entities, querying and performance", 2),
        ("Identity, JWT authentication, role-based authorisation", 6), ("xUnit, Moq and integration tests", 4),
        ("Logging, error handling, Swagger", 2), ("Angular + API integration, CORS", 3), ("Docker for ASP.NET Core", 2)],
        "Web API for the Angular app with EF Core, JWT and tests."),
      S("cloud", "Cloud Deployment Essentials on AWS",
        "AWS specifics: Elastic Beanstalk .NET platform, .NET containers on ECS Fargate, Lambda .NET runtime, Angular build on S3, RDS (SQL Server Express or PostgreSQL), CloudWatch."),
      S("ai2"), S("cap"),
      S("int", extra="Services firms' .NET rounds (C#, OOP, LINQ, SQL, ASP.NET Core) · AWS Cloud Practitioner (optional).")],
  ai3="Generate EF Core migrations and xUnit tests with an agent; add an API endpoint end to end and review the diff.",
  capstones=["Insurance claims portal (Angular + ASP.NET Core + SQL Server)", "Inventory and billing system with role-based access",
             "Banking transactions dashboard with audit logs"],
  assess=["C# and LINQ module test", "Angular mini-project review", "ASP.NET Core API practical", "90-minute AWS deployment practical",
          "AI module practical", "Capstone review and demo", "Two AI-off mock coding rounds"],
  outcomes=["Solve easy–medium DSA problems in C#", "Build an Angular front end and an ASP.NET Core Web API with EF Core and JWT security",
            "Test with xUnit and Moq", "Deploy on AWS by VM, app platform, container and serverless, and debug from CloudWatch logs",
            "Use agentic coding tools with review and tests"]))

T.append(dict(code="T3", name="JavaScript Full Stack (MERN + TypeScript)", tier=1, share=8, cloud="Azure (default) · 25 h",
  roles="Front-end, React and MERN full-stack developer trainee", recruiters="Digital practices of services firms, product start-ups, GCC web teams",
  entry="Open. Placed by the Placement Core diagnostic.", cert="AZ-900 or AWS Cloud Practitioner",
  tools="Node.js LTS, TypeScript, React (Vite), Redux Toolkit, Express, MongoDB, PostgreSQL, Prisma, Vitest / Jest, Supertest, Playwright, Docker, GitHub Actions",
  p1=[S("core", "Placement Core (DSA in JavaScript)"), S("ai1"),
      M("JavaScript and TypeScript", 37, "fnd", [("Types, operators, control flow", 4), ("Functions, scope, closures, this", 5),
        ("Objects, prototypes, classes", 4), ("Arrays and higher-order functions", 4), ("ES6+ features and modules", 3),
        ("Async: event loop, promises, async/await", 5), ("DOM and events", 3), ("Error handling and debugging", 2),
        ("TypeScript: types, interfaces, generics, narrowing", 5), ("Tooling: npm, Vite, ESLint, Prettier", 2)],
        "Utility library with tests; interactive DOM app in TypeScript."),
      M("HTML and CSS", 12, "fnd", [("Semantic HTML, forms, accessibility", 3), ("Flexbox and grid", 4), ("Responsive design", 3), ("Tailwind CSS", 2)],
        "Accessible, responsive landing page."),
      M("React", 46, "fnd", [("Components, JSX, props", 4), ("State and events", 4), ("Hooks: useState, useEffect, useRef, useMemo", 6),
        ("Forms and validation", 3), ("React Router", 3), ("Data fetching, loading and error states", 4),
        ("State management: Context, Redux Toolkit", 6), ("React with TypeScript", 3), ("Performance basics", 3),
        ("Component libraries and styling", 3), ("Testing with Vitest and React Testing Library", 4), ("Accessibility and production builds", 3)],
        "Multi-page React + TypeScript app with Redux and tests.")],
  p2=[M("Node.js and Express", 24, "spc", [("Node runtime, modules, npm", 3), ("Express routing and middleware", 4),
        ("REST API design, validation, error handling", 4), ("Authentication: sessions, JWT, bcrypt", 4), ("File uploads and external APIs", 3),
        ("Real time with Socket.IO", 2), ("Security: CORS, helmet, rate limiting, secrets", 2), ("OpenAPI docs and Postman", 2)],
        "Authenticated REST API for the Phase 1 React app."),
      M("MongoDB and PostgreSQL", 12, "spc", [("MongoDB modelling, CRUD, aggregation", 4), ("Mongoose", 2), ("PostgreSQL with Prisma ORM", 4),
        ("SQL vs NoSQL choice; indexes", 2)], "Same API on MongoDB and on PostgreSQL; a short note on the trade-offs."),
      M("Testing", 4, "spc", [("Unit tests with Vitest / Jest", 2), ("API tests with Supertest", 1), ("End-to-end smoke test with Playwright", 1)],
        "Test suite running in CI."),
      S("cloud", "Cloud Deployment Essentials (Azure default)"), S("ai2"), S("cap"),
      S("int", extra="Front-end and full-stack rounds: JavaScript, React, Node, SQL, take-home tasks · AZ-900 or AWS Cloud Practitioner.")],
  ai3="Generate React component tests and API tests with an agent; implement a feature from a written spec and review the diff.",
  capstones=["Real-time collaboration app (chat or task board) with Socket.IO", "Marketplace with payments sandbox and admin dashboard",
             "Event booking platform with seat locking"],
  assess=["JavaScript/TypeScript module test", "React project review", "Node API practical", "90-minute cloud deployment practical",
          "AI module practical", "Capstone review and demo", "Two AI-off mock coding rounds"],
  outcomes=["Solve easy–medium DSA problems in JavaScript", "Build typed React front ends with state management and tests",
            "Build secure Node/Express APIs on MongoDB or PostgreSQL", "Deploy and monitor the app on Azure or AWS", "Use agentic coding tools with review and tests"],
  note="Next.js is offered as an elective outside the 290 hours."))

T.append(dict(code="T4", name="Software Testing & SDET with AI", tier=1, share=10, cloud="Azure (default) · 12 h",
  roles="SDET, QA automation engineer, test engineer trainee", recruiters="Testing practices of services firms; product companies and GCCs",
  entry="Open. Placed by the Placement Core diagnostic.", cert="ISTQB Certified Tester Foundation Level (CTFL)",
  tools="Java, Maven, TestNG, JUnit 5, Selenium 4, Playwright, Cucumber, Postman / Newman, RestAssured, WireMock, JMeter, Appium (overview), Jira, Allure, Docker, GitHub Actions",
  p1=[S("core", "Placement Core (DSA in Java)"), S("ai1"),
      M("Java for testers", 28, "fnd", [("Java basics, types, control flow", 4), ("OOP for test code", 5), ("Strings and collections", 5), ("Exceptions", 2),
        ("Test data from Excel, CSV, JSON (Apache POI, Jackson)", 3), ("Maven and project structure", 2), ("JUnit 5 / TestNG basics", 3),
        ("Logging and debugging", 2), ("Git for test code", 2)], "Data-driven utility that reads test data and validates rules."),
      M("Testing fundamentals and agile", 12, "fnd", [("SDLC, STLC, test levels and types", 3),
        ("Test design: equivalence classes, boundary values, decision tables, state transitions", 3),
        ("Test cases, traceability, defect life cycle in Jira", 2), ("Agile and Scrum for testers, shift-left", 2), ("Mapping to the ISTQB Foundation syllabus", 2)],
        "Test plan and 40 designed test cases for a sample web app; defects logged in Jira."),
      M("Selenium and Playwright web automation", 55, "fnd", [("Web basics for testers: HTML, DOM, CSS and XPath locators", 5),
        ("Selenium WebDriver setup", 3), ("Interactions, waits and synchronisation", 7), ("Frames, windows, alerts, dropdowns", 4),
        ("TestNG: annotations, groups, data providers, parallel runs", 6), ("Data-driven tests from Excel / JSON", 4),
        ("Screenshots, logging, reports (Extent / Allure)", 3), ("Selenium Grid and cross-browser runs", 3),
        ("Playwright: locators, auto-waits, assertions", 7), ("Playwright fixtures, tracing, network interception", 5),
        ("Flaky tests: causes and fixes", 3), ("Regression suite for a demo e-commerce site", 5)],
        "Regression suite of ~60 tests in Selenium and a subset ported to Playwright.")],
  p2=[M("Framework design", 25, "spc", [("Page Object Model and page factory", 5), ("Framework layers: config, utilities, test data, reporting", 5),
        ("BDD with Cucumber: Gherkin, step definitions, hooks", 7), ("Reusable libraries and design patterns for tests", 3),
        ("Code review and maintainability of test suites", 3), ("Framework build-out lab", 2)], "A hybrid POM + BDD framework on GitHub."),
      M("API testing", 25, "spc", [("HTTP, REST, status codes, JSON / XML", 3), ("Postman: collections, environments, scripts, Newman", 6),
        ("RestAssured: requests, validation, authentication", 8), ("JSON schema validation and contract-testing basics", 2),
        ("Testing OAuth2 and JWT flows", 2), ("Mocking with WireMock", 2), ("Database checks with SQL in tests", 2)],
        "API test suite for a public sample API, in Postman and RestAssured."),
      M("CI/CD and cloud test environments", 12, "cld", [("Docker basics", 2), ("GitHub Actions test pipelines", 3),
        ("Deploying the app under test to a VM or the app platform", 2), ("Test reports to object storage", 1),
        ("Reading logs to triage failures", 2), ("Identity for CI", 2)], "Suite runs on every push against a cloud test environment."),
      M("Performance and mobile basics", 3, "spc", [("JMeter load-test basics", 2), ("Appium mobile automation overview", 1)], "A small load test with a results summary."),
      S("ai2", "AI-Assisted Engineering: AI test generation and maintenance"), S("cap"),
      S("int", extra="SDET rounds: Java coding, Selenium / API scenarios, test design · ISTQB Foundation exam.")],
  ai3="Generate test cases and test data from requirements; repair broken locators with an agent; review AI-written tests for weak assertions.",
  capstones=["End-to-end automation framework for an e-commerce app (UI + API + CI)", "API-first test suite with contract tests and a load-test report",
             "Test automation for a banking demo app with BDD scenarios"],
  assess=["Test-design exercise (ISTQB style)", "Selenium / Playwright suite review", "API testing practical", "CI pipeline practical",
          "AI module practical", "Capstone review and demo", "ISTQB mock exam and mock interviews"],
  outcomes=["Design test cases with standard techniques and log defects clearly", "Build maintainable UI automation in Selenium and Playwright",
            "Automate API tests in Postman and RestAssured", "Run suites in CI against a cloud test environment",
            "Use AI to generate and maintain tests, and judge their quality"]))

T.append(dict(code="T5", name="Data Analytics & Engineering", tier=1, share=14, cloud="Engineer lane: Azure (default) · 8 h · analyst lane: none",
  roles="Analyst lane: business / data analyst, BI developer. Engineer lane: data engineer trainee",
  recruiters="Mu Sigma, Fractal, Tiger Analytics, LatentView, ZS; Big 4 and GCC data teams",
  entry="Open. Lane chosen at the phase gate. The analyst lane is open to non-CSE students.",
  cert="Analyst: Microsoft PL-300 (Power BI Data Analyst). Engineer: Databricks Certified Data Engineer Associate",
  tools="Python, Jupyter, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, PostgreSQL, Excel, Power BI, PySpark, Databricks, Delta Lake, Airflow, dbt",
  p1=[S("core", "Placement Core (DSA in Python)"), S("ai1"),
      M("Python for data", 29, "fnd", [("Python basics: types, control flow, functions", 6), ("Lists, dicts, sets, comprehensions", 3),
        ("Files, modules, virtual environments, Jupyter", 2), ("NumPy", 3), ("pandas: loading, selecting, filtering", 5),
        ("pandas: groupby, merge, pivot, time series", 5), ("Cleaning: missing values, types, outliers", 3), ("Matplotlib and Seaborn", 2)],
        "Clean and analyse a public sales dataset."),
      M("Advanced SQL", 25, "fnd", [("Complex joins and set operations", 3), ("Subqueries, CTEs, recursive CTEs", 3),
        ("Window functions: ranking, running totals, lag / lead", 5), ("Date, string and conditional functions", 3),
        ("Indexes and execution plans", 3), ("Star-schema basics for analytics", 2), ("SQL case studies on business questions", 4),
        ("Views and stored procedures", 2)], "60 graded SQL problems; three business case studies."),
      M("Statistics", 12, "fnd", [("Descriptive statistics and distributions", 3), ("Probability basics", 2), ("Sampling and confidence intervals", 2),
        ("Hypothesis testing: t-test, chi-square", 3), ("Correlation and simple regression", 2)], "Statistical summary of an experiment dataset."),
      M("Excel and Power BI", 29, "fnd", [("Excel formulas, XLOOKUP, conditional logic", 4), ("Pivot tables, charts, what-if analysis", 3),
        ("Excel cleaning and Power Query", 3), ("Power BI: getting data, Power Query transformations", 5),
        ("Data modelling: relationships, star schema", 4), ("DAX basics: measures, calculated columns, CALCULATE", 5),
        ("Visuals, dashboards, interactions", 3), ("Publishing and sharing", 2)], "Sales dashboard in Excel and in Power BI.")],
  lanes={"Analyst lane": [
      M("Power BI and DAX in depth", 25, "spc", [("Advanced DAX: filter context, iterators", 6), ("Time intelligence", 4),
        ("Advanced modelling and performance", 3), ("Row-level security", 2), ("Drill-through, bookmarks, paginated and mobile reports", 3),
        ("Power BI service: workspaces, refresh, gateways", 3), ("Dashboard design principles", 2), ("PL-300 skills review lab", 2)],
        "Executive dashboard with row-level security."),
      M("Analytics cases and storytelling", 12, "spc", [("Framing business problems and KPIs", 2), ("Cases: sales, marketing funnel, operations, HR", 5),
        ("Data storytelling and presenting insights", 3), ("Guesstimates and analytics interview cases", 2)], "Two case presentations to a panel."),
      M("Python analytics", 16, "spc", [("Exploratory data analysis workflow", 4), ("Cohort, funnel and RFM analysis", 4), ("A/B test analysis", 3),
        ("Automating reports with Python", 3), ("APIs and web data", 2)], "Customer-segmentation notebook with recommendations."),
      M("Machine learning for analysts", 12, "spc", [("ML workflow and scikit-learn", 3), ("Regression", 2), ("Classification", 3),
        ("Clustering and segmentation", 2), ("Evaluating and explaining results", 2)], "Churn model explained to a business audience."),
      S("ai2"), S("cap"), S("int", extra="Analytics firms' rounds: SQL, Excel, Power BI, case and guesstimate · PL-300.")],
    "Engineer lane": [
      M("Data modelling and warehousing", 12, "spc", [("OLTP vs OLAP", 2), ("Dimensional modelling: facts, dimensions, slowly changing dimensions", 4),
        ("Warehouse and lakehouse concepts; Parquet and Delta formats", 3), ("ETL vs ELT design and data-quality checks", 3)], "Dimensional model for a retail dataset."),
      M("Spark and PySpark", 25, "spc", [("Spark architecture", 3), ("DataFrames: transformations and actions", 6), ("Spark SQL", 4),
        ("Joins, aggregations and window functions at scale", 4), ("Partitioning, caching, performance tuning", 3),
        ("Reading and writing formats", 3), ("Structured streaming basics", 2)], "Batch pipeline over a multi-million-row dataset."),
      M("Databricks with a cloud data lake", 16, "spc", [("Workspace, clusters, notebooks", 3), ("Delta Lake: ACID, time travel, MERGE", 4),
        ("Medallion architecture: bronze, silver, gold", 4), ("Jobs and workflows", 2), ("Unity Catalog basics and cloud storage connection", 3)],
        "Bronze-silver-gold pipeline on Databricks."),
      M("Cloud for data pipelines", 8, "cld", [("Object storage as the data lake", 2), ("Managed database as a source system", 2),
        ("Serverless function for event-triggered ingestion", 2), ("Identities for pipelines", 1), ("Alerts for pipeline failures", 1)],
        "Ingestion that lands files in the lake when they arrive."),
      M("Airflow and dbt", 4, "spc", [("Airflow DAGs and scheduling", 2), ("dbt models and tests", 2)], "Scheduled pipeline with dbt tests."),
      S("ai2"), S("cap"), S("int", extra="Data engineering rounds: SQL, PySpark, modelling, pipeline design · Databricks DE Associate.")]},
  ai3="Use agents to write and check SQL, build notebooks and refactor pipeline code, with results validated against known figures.",
  capstones=["Analyst: retail or e-commerce performance dashboard with a recommendations deck", "Analyst: marketing-funnel and cohort analysis for a subscription business",
             "Engineer: end-to-end lakehouse pipeline (ingest, transform, serve) with data-quality checks"],
  assess=["Advanced SQL test (AI-off)", "Power BI dashboard review", "Statistics test", "Lane practical: case presentation (analyst) or pipeline build (engineer)",
          "AI module practical", "Capstone review and demo", "Mock interviews with SQL and case rounds"],
  outcomes=["Answer business questions with advanced SQL", "Build Power BI models and dashboards with DAX",
            "Analyst lane: run analyses in Python and present them as decisions", "Engineer lane: build Spark and Databricks pipelines on a cloud data lake",
            "Use AI tools for SQL and notebooks, and check their output"]))

T.append(dict(code="T6", name="Enterprise Platforms & Solutions Consulting", tier=1, share=10, cloud="None (platforms are hosted SaaS)",
  roles="Salesforce / ServiceNow developer or administrator, implementation engineer, associate consultant",
  recruiters="Platform practices of Accenture, Deloitte, Capgemini, Infosys, Cognizant and the Big 4",
  entry="Open, including BCA and B.Sc students. Phase 2 lane chosen by the batch's recruiter pipeline.",
  cert="Salesforce Administrator, then Salesforce Platform Developer I (Salesforce lane) or ServiceNow Certified System Administrator (ServiceNow lane)",
  tools="Salesforce developer orgs, Trailhead, Flow Builder, Apex, LWC, Salesforce DX, VS Code; ServiceNow personal developer instance; Postman",
  p1=[S("core", "Placement Core (DSA in Java)"), S("ai1"),
      M("Java and OOP", 28, "fnd", [("Java basics and control flow", 5), ("Classes, inheritance, interfaces, polymorphism", 8), ("Collections", 5),
        ("Exceptions", 3), ("Strings and file I/O", 2), ("Unit testing with JUnit", 2), ("From Java to Apex: syntax comparison", 3)],
        "Small OOP project that later becomes an Apex exercise."),
      M("Web and JavaScript basics", 16, "fnd", [("HTML and CSS essentials", 4), ("JavaScript fundamentals", 6), ("DOM, events, async and fetch", 4),
        ("JSON and REST concepts", 2)], "Simple web form that calls a REST API."),
      M("CRM, ITSM and business processes", 12, "fnd", [("CRM: sales, service and marketing processes", 3), ("ITSM and ITIL 4: incident, problem, change, request", 3),
        ("ERP overview: order-to-cash, procure-to-pay", 2), ("Requirements gathering and user stories", 2), ("Process mapping", 2)],
        "Process map and user stories for a sample client."),
      M("Salesforce administration and declarative build", 39, "fnd", [("Platform, orgs, Trailhead", 2), ("Data model: objects, fields, relationships", 5),
        ("Security: profiles, permission sets, roles, sharing", 6), ("Lightning App Builder, page layouts, record types", 3),
        ("Flow Builder: record-triggered, screen and scheduled flows", 8), ("Validation rules and formula fields", 3), ("Approval processes", 2),
        ("Data management: import, Data Loader, duplicates", 3), ("Reports and dashboards", 3), ("Sales Cloud and Service Cloud features", 2),
        ("Administrator exam review", 2)], "A configured org for a sample client, with flows and dashboards; Trailhead superbadges.")],
  lanes={"Salesforce developer lane": [
      M("Salesforce development: Apex and LWC", 49, "spc", [("Apex fundamentals: types, classes, collections", 7), ("SOQL and SOSL", 5),
        ("DML and governor limits", 3), ("Triggers and trigger frameworks", 6), ("Asynchronous Apex: future, queueable, batch, scheduled", 5),
        ("Apex testing and code coverage", 4), ("Lightning Web Components: basics, data binding, events", 8),
        ("LWC with Apex and Lightning Data Service", 5), ("Salesforce DX, scratch orgs, Git deployment", 3), ("Platform Developer I review", 3)],
        "Custom app with triggers, batch Apex, tests over 85% coverage and LWCs."),
      M("Integrations and APIs", 8, "spc", [("REST APIs and OAuth 2.0", 3), ("Platform REST APIs and outbound callouts", 3),
        ("Middleware concepts (MuleSoft)", 2)], "Integration with an external REST service."),
      M("Consulting and solutioning", 8, "spc", [("Discovery and requirements workshops", 2), ("Solution design: declarative vs code, fit-gap", 2),
        ("Documentation and demos", 2), ("Client communication and case interviews", 2)], "Solution design document and client demo."),
      S("ai2", "AI-Assisted Engineering, including Agentforce"), S("cap"),
      S("int", extra="Platform practice rounds: admin scenarios, Apex / LWC, flows, case · Administrator and PD1.")],
    "ServiceNow lane": [
      M("ServiceNow administration and development", 49, "spc", [("Platform overview and navigation", 2), ("Users, groups, roles, ACLs", 5),
        ("Tables, forms, lists, dictionary", 4), ("ITSM: incident, problem, change, CMDB", 7), ("Service Catalog and request fulfilment", 5),
        ("Flow Designer and workflows", 6), ("Client scripts and UI policies", 5), ("Business rules, script includes, GlideRecord", 7),
        ("Service Portal basics", 2), ("Update sets and instance management", 2), ("CSA exam review", 4)],
        "Configured ITSM process with a catalogue item, flows and scripts."),
      M("Integrations and APIs", 8, "spc", [("REST APIs and OAuth 2.0", 3), ("ServiceNow REST API and outbound REST messages", 3),
        ("IntegrationHub concepts", 2)], "Integration with an external REST service."),
      M("Consulting and solutioning", 8, "spc", [("Discovery and requirements workshops", 2), ("Solution design: configure vs customise, fit-gap", 2),
        ("Documentation and demos", 2), ("Client communication and case interviews", 2)], "Solution design document and client demo."),
      S("ai2", "AI-Assisted Engineering, including Now Assist"), S("cap"),
      S("int", extra="Platform practice rounds: ITSM scenarios, scripting, flows, case · ServiceNow CSA.")]},
  ai3="Use agents to write Apex or ServiceNow scripts and flows, plus the platform's own AI (Agentforce or Now Assist); review against platform limits.",
  capstones=["Salesforce: service-desk app for a sample client with flows, Apex, LWC and an integration",
             "ServiceNow: employee onboarding catalogue with approvals, flows and a portal", "Either lane: a consulting case taken from discovery to a working demo"],
  assess=["Salesforce administrator practice exam", "Org configuration practical", "Lane practical: Apex / LWC build or ServiceNow scripting task",
          "Solution-design presentation", "AI module practical", "Capstone review and demo", "Certification mock exam and mock interviews"],
  outcomes=["Configure a Salesforce org securely with flows and reports", "Build on one platform: Apex and LWC, or ServiceNow scripting and flows",
            "Integrate a platform with an external API", "Run a client discovery and present a solution design",
            "Pass the platform administrator certification and attempt the developer / CSA exam"],
  note="SAP is offered only if a delivery partner provides system access."))

T.append(dict(code="T7", name="DSA, DevOps & Cloud", tier=2, share=10, cloud="AWS (default) · ~53 h",
  roles="DevOps / cloud engineer trainee, build and release engineer", recruiters="Product companies, GCCs and services firms' cloud practices",
  entry="Comfortable in one programming language (Python or Java).", cert="AZ-900 or AWS Cloud Practitioner; stretch: AZ-204 or AWS Developer – Associate",
  tools="Python or Java, Linux (Ubuntu), Bash, Git, GitHub Actions, Docker, Docker Compose, Nginx, AWS or Azure",
  p1=[M("Language refresher (Python or Java)", 16, "core", [("Syntax, types, control flow", 3), ("Functions and modules", 3), ("OOP", 4),
        ("The language's data structures", 4), ("Exceptions and file I/O", 2)], "Warm-up problem set."),
      M("DSA, fundamentals to intermediate", 72, "core", [("Complexity, arrays and strings", 8), ("Recursion and backtracking", 6),
        ("Hashing, two pointers, sliding window", 8), ("Linked lists, stacks, queues", 7), ("Sorting and binary search", 6), ("Trees and BSTs", 8),
        ("Heaps", 5), ("Graphs: BFS, DFS, topological sort, shortest paths", 9), ("Greedy", 5), ("Dynamic programming introduction", 5),
        ("Contest practice", 5)], "~190 graded problems; weekly AI-off contest."),
      M("SQL and CS fundamentals", 17, "core", [("SQL: queries, joins, aggregation, window functions", 7), ("DBMS: normalisation, indexes, transactions", 3),
        ("OS: processes, threads, memory, file systems", 3), ("Networks: TCP/IP, DNS, HTTP/S, ports, load balancing", 4)], "SQL problem set; networking lab."),
      S("ai1"),
      M("Linux and shell scripting", 24, "fnd", [("Filesystem and commands", 3), ("Users, groups, permissions", 2), ("Processes, systemd services, logs", 3),
        ("Package management", 2), ("Networking commands: ip, ss, curl, dig", 2), ("Text processing: grep, sed, awk", 3),
        ("Bash scripting: variables, loops, functions", 5), ("cron and automation scripts", 2), ("SSH and key management", 2)],
        "Server set-up and log-rotation scripts."),
      M("Git and CI fundamentals", 8, "fnd", [("Branching, merging, rebasing", 3), ("Pull requests and code review", 2),
        ("GitHub Actions: workflows, jobs, runners", 3)], "CI pipeline that lints and tests a sample app."),
      M("Docker", 18, "fnd", [("Containers vs VMs", 2), ("Images, containers, Dockerfile", 4), ("Layers, caching, multi-stage builds", 3),
        ("Volumes and networks", 2), ("Docker Compose for multi-service apps", 4), ("Registries and tagging", 1),
        ("Container security: non-root, image scanning", 2)], "Three-tier app running under Docker Compose.")],
  p2=[M("Advanced DSA and mock coding rounds", 12, "spc", [("Dynamic-programming patterns", 4), ("Advanced graphs: union-find, MST", 3),
        ("Mock coding rounds, AI-off", 5)], "Company-pattern problem sets."),
      M("Cloud deployment foundations", 12, "cld", [("Accounts, cost guardrails, identity and least privilege", 3), ("Default network, security groups, ports", 2),
        ("Virtual machines and Nginx", 3), ("Object storage", 2), ("Managed database", 2)], "App on a VM with storage and a managed database."),
      M("Container registry and hosting", 17, "cld", [("Registry and image life cycle (ECR / ACR)", 3), ("Container hosting (ECS Fargate / Container Apps)", 7),
        ("Load balancing and ingress", 3), ("Scaling and rolling updates", 2), ("Secrets and configuration", 2)], "Containerised app behind a load balancer."),
      M("Managed app platform and serverless", 8, "cld", [("Elastic Beanstalk / App Service with rollbacks or slots", 4),
        ("Lambda / Functions with triggers", 4)], "Same app on the app platform; event-driven function."),
      M("CI/CD to the cloud", 8, "cld", [("Pipeline design: build, test, scan, deploy", 3), ("GitHub Actions to the cloud with OIDC", 3),
        ("Environments, approvals, rollback", 2)], "Push-to-deploy pipeline with an approval step."),
      M("Monitoring and release practices", 8, "cld", [("Logs, metrics, dashboards", 3), ("Alerts and on-call basics", 2),
        ("Blue-green and canary releases", 2), ("Incident review and runbooks", 1)], "Dashboard, alerts and a runbook for the capstone."),
      S("ai2"), S("cap"),
      S("int", extra="DevOps and SDE rounds: DSA (AI-off), Linux, networking, Docker, CI/CD scenarios · AZ-900 or AWS Cloud Practitioner.")],
  ai3="Use agents to write and fix Dockerfiles, pipelines and shell scripts; review every change through the pipeline's tests and scans.",
  capstones=["Automated delivery pipeline for a microservice app: build, test, scan, deploy, monitor, roll back",
             "Blue-green deployment of a web app with alerts and an incident runbook", "Event-driven file-processing system on serverless functions"],
  assess=["Weekly AI-off DSA contests and two proctored DSA tests", "Linux and scripting practical", "Docker Compose practical",
          "90-minute cloud deployment practical", "AI module practical", "Capstone review and demo", "Mock coding and DevOps interviews"],
  outcomes=["Solve medium DSA problems under test conditions", "Administer Linux servers and automate tasks in Bash",
            "Containerise multi-service apps with Docker", "Build CI/CD pipelines that deploy to Azure or AWS with monitoring and rollback",
            "Use agents on infrastructure code safely"],
  note="Kubernetes and Terraform are electives outside the 290 hours. Cloud is deployment-focused: 53 h in Phase 2."))

T.append(dict(code="T8", name="Cybersecurity & Secure Cloud", tier=2, share=7, cloud="Azure or AWS · 21 h",
  roles="SOC analyst, VAPT associate, GRC analyst, cloud security trainee", recruiters="Big 4 (Deloitte, PwC, EY, KPMG), managed security providers, security product firms",
  entry="Open, with networking and Linux taught early. Placed by the diagnostic.", cert="CompTIA Security+",
  tools="Kali Linux, Wireshark, Nmap, Burp Suite Community, OWASP ZAP, Metasploit, OpenVAS, Splunk or Microsoft Sentinel / Wazuh, Python, a cyber range",
  p1=[S("core", "Placement Core (DSA in Python)"), S("ai1"),
      M("Networking", 29, "fnd", [("OSI and TCP/IP models", 3), ("IP addressing and subnetting", 4), ("Routing, switching, VLANs", 3),
        ("TCP, UDP, ports, handshakes", 3), ("DNS, DHCP, HTTP/S, TLS", 4), ("Firewalls, proxies, VPNs, IDS / IPS", 4),
        ("Packet analysis with Wireshark", 5), ("Topologies and segmentation", 3)], "Subnetting drills; packet-capture investigations."),
      M("Linux and scripting", 16, "fnd", [("Commands and filesystem", 3), ("Permissions, users, processes, services", 3), ("Logs and journald", 3),
        ("Bash scripting", 3), ("Python for security automation", 4)], "Log-parsing script that flags suspicious logins."),
      M("Security fundamentals", 21, "fnd", [("CIA triad, threats, vulnerabilities, risk", 3), ("Cryptography: symmetric, asymmetric, hashing, PKI", 4),
        ("Authentication, MFA, access control", 3), ("Malware, attack types, MITRE ATT&CK", 3), ("OWASP Top 10", 5),
        ("Windows and Active Directory security basics", 3)], "Threat model for a sample web app."),
      M("SOC operations and SIEM", 29, "fnd", [("SOC roles, tiers, workflows", 3), ("Log sources: Windows, Linux, firewall, web", 3),
        ("SIEM concepts and architecture", 2), ("Splunk or Sentinel / Wazuh searches and queries", 7), ("Detection rules and alert tuning", 4),
        ("Alert triage and investigation playbooks", 4), ("Threat intelligence and IOCs", 2), ("EDR basics", 2), ("SOC simulation exercise", 2)],
        "Triage of 20 simulated alerts with written findings.")],
  p2=[M("Vulnerability assessment and penetration testing (VAPT)", 32, "spc", [("Methodology and rules of engagement", 2),
        ("Reconnaissance and scanning with Nmap", 4), ("Vulnerability scanning and triage", 3), ("Web testing with Burp Suite", 5),
        ("OWASP exploitation: SQLi, XSS, broken authentication, IDOR", 7), ("Network exploitation basics with Metasploit", 4),
        ("Privilege escalation basics, Linux and Windows", 3), ("Password attacks and hardening", 2), ("Reporting and CVSS risk rating", 2)],
        "Full VAPT of a deliberately vulnerable lab with a client-ready report."),
      M("Securing cloud deployments", 21, "cld", [("Identity and least privilege", 5), ("Network security groups and exposure", 4),
        ("Storage security and encryption", 3), ("Database access and encryption", 3), ("Securing containers and serverless: secrets, image scanning", 3),
        ("Logging and alerts for detection (CloudTrail / Activity Log)", 3)], "Review and fix a misconfigured cloud deployment."),
      M("GRC and incident response", 12, "spc", [("Governance, risk management, controls", 2), ("ISO 27001, NIST CSF, CIS Controls", 3),
        ("India's DPDP Act and privacy basics", 2), ("Incident response life cycle and playbooks", 3), ("Tabletop exercise", 2)],
        "Risk register and an incident-response playbook."),
      S("ai2", "AI-Assisted Engineering: AI log triage and the security of AI agents"), S("cap", "Capstone (SOC lab or CTF)"),
      S("int", extra="SOC / VAPT / GRC rounds: networking, OWASP, log analysis scenarios · CompTIA Security+.")],
  ai3="Use AI for log triage and detection-rule drafting, then verify; attack and defend an AI agent (prompt injection, tool misuse).",
  capstones=["Build a small SOC: log pipeline, SIEM rules, alert playbooks and a simulated incident", "VAPT engagement on a lab application with a client-ready report",
             "Secure-by-default cloud deployment with an audit and remediation report"],
  assess=["Networking and subnetting test", "SIEM investigation practical", "VAPT report review", "Cloud security review practical",
          "AI module practical", "Capstone review and demo", "Security+ mock exam and mock interviews"],
  outcomes=["Analyse network traffic and logs to investigate alerts", "Write and tune SIEM detections", "Run a basic VAPT and report findings with risk ratings",
            "Secure identity, storage and workloads on Azure or AWS", "Use AI for security work and defend against AI-specific attacks"]))

T.append(dict(code="T9", name="Python Backend & AI Applications", tier=2, share=7, cloud="AWS (default) · 25 h",
  roles="Python backend developer, AI application developer trainee", recruiters="GCCs, product firms and analytics firms building data and AI features",
  entry="Open. Placed by the Placement Core diagnostic.", cert="AWS Cloud Practitioner (or AZ-900 on Azure batches)",
  tools="Python 3.12, pytest, FastAPI, Django, Django REST Framework, SQLAlchemy, Alembic, PostgreSQL, Redis, Celery, pgvector / Chroma, LLM APIs (Claude, OpenAI, Gemini), Docker, GitHub Actions",
  p1=[S("core", "Placement Core (DSA in Python)"), S("ai1"),
      M("Python", 37, "fnd", [("Syntax, types, operators, control flow", 5), ("Strings and formatting", 3), ("Lists, tuples, dicts, sets, comprehensions", 6),
        ("Functions, arguments, lambdas, scope", 5), ("Modules, packages, venv, pip", 3), ("File I/O, JSON, CSV", 3), ("Exceptions", 2),
        ("Regular expressions", 2), ("Standard library: datetime, collections, itertools", 3), ("pytest basics", 3), ("Debugging and logging", 2)],
        "Command-line expense tracker with tests."),
      M("Advanced Python and OOP", 12, "fnd", [("Classes, inheritance, dunder methods", 4), ("Dataclasses and type hints", 2),
        ("Iterators, generators, decorators, context managers", 4), ("Threads vs asyncio", 2)], "Refactor the tracker into typed classes."),
      M("Web basics", 12, "fnd", [("HTTP, REST, JSON", 3), ("HTML and CSS essentials", 3), ("JavaScript and fetch basics", 4), ("Templates and forms", 2)],
        "Simple front end that calls an API."),
      M("FastAPI and Django", 34, "fnd", [("FastAPI routing, parameters, Pydantic models", 6), ("Dependency injection and middleware", 3),
        ("SQLAlchemy ORM and Alembic migrations", 6), ("CRUD API with PostgreSQL", 4), ("Django project structure, models, admin", 5),
        ("Django views, templates, forms", 4), ("Django REST Framework basics", 4), ("pytest for APIs", 2)], "CRUD API in FastAPI and an admin site in Django.")],
  p2=[M("REST, authentication and ORM in depth", 16, "spc", [("API design: versioning, pagination, errors", 3), ("OAuth2, JWT, password hashing", 4),
        ("Authorisation and roles", 2), ("ORM relationships, query optimisation, N+1", 3), ("Caching with Redis", 2),
        ("API security: rate limiting, input validation, CORS", 2)], "Secured, cached API with role-based access."),
      M("LLM API integration and RAG basics", 20, "spc", [("LLM APIs: messages, parameters, streaming", 3), ("Structured output and tool calling", 3),
        ("Prompt templates in code", 2), ("Embeddings and vector search (pgvector / Chroma)", 3), ("RAG pipeline: chunking, retrieval, grounding", 5),
        ("Evaluating outputs and handling failures", 2), ("Cost, latency, rate limits", 2)], "Document Q&A service with citations and an evaluation set."),
      M("Async tasks and testing", 4, "spc", [("Background tasks with Celery / RQ", 2), ("Integration tests and mocking LLM calls", 2)], "Async job queue with tests."),
      S("cloud", "Cloud Deployment Essentials (AWS default)"), S("ai2"), S("cap"),
      S("int", extra="Python backend rounds: Python, SQL, API design, DSA (AI-off) · AWS Cloud Practitioner.")],
  ai3="Build API endpoints and LLM integrations with an agent from a spec; review the tests and the prompt-handling code.",
  capstones=["AI-powered support desk: FastAPI backend, RAG over help articles, ticket workflow", "Document intelligence service: upload, extract, search and summarise",
             "Recruitment assistant: job and resume matching with an LLM and a review dashboard"],
  assess=["Python module test", "FastAPI / Django practical", "RAG service review with its evaluation results", "90-minute cloud deployment practical",
          "AI module practical", "Capstone review and demo", "Two AI-off mock coding rounds"],
  outcomes=["Write clean, typed, tested Python", "Build secure REST APIs with FastAPI or Django on PostgreSQL",
            "Integrate LLM APIs and build a basic RAG service with evaluation", "Deploy and monitor the service on AWS or Azure",
            "Use agentic coding tools with review and tests"]))

T.append(dict(code="T10", name="Product Engineering (Advanced DSA + System Design)", tier=3, share=6, cloud="None (optional self-paced deployment)",
  roles="SDE, SDE intern, engineer trainee", recruiters="Amazon, Microsoft, Google, Bosch, Zscaler, other GCCs and product firms",
  entry="By assessment: top ~5–8% of the cohort on the Placement Core diagnostic.", cert="None required: competitive-programming record and a system-design project are the proof",
  tools="C++ (STL) or Java, LeetCode / Codeforces / CodeChef, draw.io / Excalidraw, Git",
  p1=[M("C++ or Java", 20, "core", [("Syntax, types, control flow", 3), ("Functions, recursion, references and pointers (C++)", 3), ("OOP", 4),
        ("STL or Collections in depth", 6), ("Fast I/O and contest templates", 2), ("Debugging and testing", 2)], "Template library for contests."),
      M("DSA, fundamentals to advanced", 100, "core", [("Complexity and math basics", 5), ("Arrays, strings, prefix sums", 9), ("Two pointers, sliding window", 6),
        ("Hashing", 4), ("Recursion and backtracking", 8), ("Sorting and binary search on the answer", 8), ("Linked lists", 5),
        ("Stacks, queues, monotonic stack", 6), ("Trees, BSTs, traversals", 10), ("Heaps and priority queues", 4), ("Tries", 3),
        ("Graphs: BFS, DFS, topological sort", 8), ("Shortest paths, union-find, MST", 7), ("Greedy", 4),
        ("Dynamic programming: 1D, 2D, knapsack, LIS, LCS", 9), ("Weekly contests and upsolving", 4)], "~300 graded problems; weekly rated contests."),
      M("CS fundamentals", 25, "core", [("OOP principles and SOLID", 3), ("OS: processes, threads, scheduling, synchronisation, deadlocks", 6),
        ("OS: memory, paging, virtual memory", 3), ("DBMS: normalisation, transactions, indexing, concurrency control", 5),
        ("Networks: OSI, TCP / UDP, HTTP, DNS", 5), ("Interview Q&A drills", 3)], "Weekly viva-style quizzes."),
      M("SQL", 10, "core", [("Queries, joins, aggregation", 3), ("Subqueries and window functions", 3), ("Indexes and query plans", 1),
        ("SQL interview problems", 3)], "50 graded SQL problems."),
      S("ai1")],
  p2=[M("Advanced DSA and competitive programming", 38, "spc", [("Advanced DP: bitmask, trees, digit DP", 8), ("Advanced graphs: SCC, bridges, Dijkstra variants", 6),
        ("Segment trees and Fenwick trees", 5), ("String algorithms: KMP, Z, hashing", 4), ("Number theory and combinatorics", 3),
        ("Timed contests and upsolving", 7), ("Company-tagged problem sets", 5)], "Rated-contest targets set per student."),
      M("Low-level design (LLD / OOD)", 21, "spc", [("SOLID and clean code", 2), ("UML and class diagrams", 2),
        ("Design patterns: creational, structural, behavioural", 7), ("Concurrency in design", 2),
        ("Case studies: parking lot, elevator, expense splitter, ticket booking", 8)], "Four LLD case studies coded and reviewed."),
      M("High-level design (HLD) basics", 16, "spc", [("Scalability, latency, throughput", 2), ("Load balancing, caching, CDN", 2),
        ("SQL vs NoSQL, replication, sharding", 3), ("Queues and event-driven systems", 2), ("API design and rate limiting", 2),
        ("Case studies: URL shortener, news feed, chat", 5)], "Three HLD write-ups with diagrams."),
      S("ai2"),
      M("Capstone", 15, "cap", [("Design review", 2), ("Build", 8), ("Testing", 2), ("Documentation and demo", 3)],
        "A system-design project built to its LLD, with tests. Shorter than other tracks to protect DSA time."),
      M("Mock interviews", 15, "int", [("DSA mock interviews, AI-off", 6), ("LLD / HLD mocks", 4), ("CS fundamentals and project rounds", 3),
        ("Resume and profiles: LeetCode, Codeforces, GitHub", 2)], "Mapped to product-company and GCC interview loops.")],
  ai3="Use an agent to implement and refactor an LLD design under review; DSA practice and mocks stay AI-off.",
  capstones=["Rate-limited URL shortener with analytics, designed and built to its LLD", "Real-time chat service with presence and message history",
             "Ticket-booking service with concurrency-safe seat locking"],
  assess=["Weekly rated contests (AI-off)", "Two proctored DSA tests per phase", "CS fundamentals viva", "LLD case-study reviews",
          "HLD write-up reviews", "AI module practical", "Product-company mock interview loops"],
  outcomes=["Solve medium–hard DSA problems within interview time limits", "Explain OS, DBMS and networking concepts at interview depth",
            "Design classes and apply patterns in LLD rounds", "Reason about scale in HLD rounds", "Show a strong contest record and a well-designed project"],
  note="Phase 1 replaces the standard Placement Core with a deeper version. No cloud module; students may deploy the capstone using the T1 lab guides, self-paced."))

T.append(dict(code="T11", name="Applied GenAI & Agentic AI Engineering", tier=3, share=3, cloud="AWS (default) · 10 h",
  roles="AI application engineer trainee: RAG, agents, evaluation, fine-tuning and LLMOps", recruiters="GCCs and product firms with AI teams; services firms' AI practices",
  entry="By assessment, with Python fluency required.", cert="None required: a deployed, evaluated AI application is the proof",
  tools="Python, NumPy, pandas, scikit-learn, PyTorch, Hugging Face, LLM APIs (Claude, OpenAI, Gemini), LangChain / LlamaIndex, LangGraph, MCP, pgvector / Chroma, FastAPI, Docker",
  p1=[S("core", "Placement Core (DSA in Python)"), S("ai1"),
      M("Advanced Python and data libraries", 21, "fnd", [("Python idioms, type hints, OOP review", 3), ("NumPy", 3), ("pandas", 5), ("Visualisation", 2),
        ("APIs, async and HTTP clients", 3), ("Packaging, testing, Git hygiene", 3), ("FastAPI for model serving", 2)], "Data-processing package with tests."),
      M("Math for ML", 12, "fnd", [("Linear algebra: vectors, matrices, dot products", 4), ("Calculus: derivatives and gradients", 2),
        ("Probability and statistics", 4), ("Optimisation and gradient descent", 2)], "Gradient descent implemented from scratch."),
      M("Machine learning fundamentals", 37, "fnd", [("ML workflow and problem framing", 3), ("Preprocessing and feature engineering", 4),
        ("Linear and logistic regression", 5), ("Decision trees and ensembles: random forest, XGBoost", 6), ("SVM and k-NN", 3),
        ("Clustering and dimensionality reduction: k-means, PCA", 4), ("Evaluation, cross-validation, metrics", 4),
        ("Bias, overfitting, regularisation", 2), ("scikit-learn pipelines", 3), ("End-to-end ML project", 3)], "End-to-end model with a written evaluation."),
      M("Deep learning and transformers", 25, "fnd", [("Neural networks and backpropagation", 4), ("PyTorch basics", 5), ("CNN overview", 2),
        ("Sequence models overview", 2), ("Attention and the transformer architecture", 5), ("Tokenisation and embeddings", 2),
        ("Pretrained models with Hugging Face", 3), ("Fine-tuning overview (LoRA)", 2)], "Text classifier with a pretrained transformer.")],
  p2=[M("LLM APIs and prompting", 8, "spc", [("Messages API, parameters, streaming", 2), ("Structured outputs and tool calling", 2),
        ("Prompt engineering and context management", 2), ("Open-weight models and local inference", 2)], "Structured-extraction service."),
      M("RAG and vector databases", 17, "spc", [("Embeddings and similarity", 3), ("Vector databases: pgvector, Chroma, Pinecone", 3),
        ("Chunking and document parsing", 3), ("Hybrid search and reranking", 3), ("RAG pipelines with LangChain / LlamaIndex", 3),
        ("RAG failure modes and fixes", 2)], "RAG over a real document set, measured against an evaluation set."),
      M("Agents and tool use", 17, "spc", [("Agent patterns: ReAct, planner-executor", 4), ("Tool use and function calling", 3),
        ("MCP: servers, clients, tool connections", 3), ("Multi-step workflows and state with LangGraph", 3), ("Memory and multi-agent basics", 2),
        ("Human-in-the-loop and guardrails", 2)], "Agent that completes a multi-step task through MCP tools."),
      M("Evaluation and guardrails", 8, "spc", [("Evaluation sets and metrics", 2), ("LLM-as-judge and regression testing", 2),
        ("Guardrails, prompt injection, safety", 2), ("Observability and tracing", 2)], "Evaluation harness run in CI."),
      M("Fine-tuning, open-weight models and LLMOps", 7, "spc", [("When to prompt, retrieve or fine-tune", 2), ("Dataset preparation and LoRA / QLoRA fine-tuning", 2),
        ("Serving open-weight models (vLLM, Ollama)", 1), ("Prompt and model versioning, LLMOps and monitoring", 2)],
        "A LoRA-tuned small model compared with prompting and RAG on the same task."),
      M("Deploying AI applications", 8, "cld", [("Packaging as a container or serverless function", 3), ("Documents in object storage", 2),
        ("Scoped identity", 2), ("Monitoring latency, errors and usage", 1)], "RAG or agent app deployed on AWS or Azure."),
      S("ai2"), S("cap"), S("int", extra="AI engineer rounds: Python, ML concepts, RAG and agent design, a take-home build.")],
  ai3="Connect agents to tools through MCP; build and test an MCP server for the capstone.",
  capstones=["Domain RAG assistant (for example, policy or product documents) with evaluation and guardrails", "Agentic workflow that completes a business task through MCP tools with human approval",
             "Fine-tuned open-weight model for a domain task, served and compared with an API model on quality, cost and latency"],
  assess=["ML fundamentals test", "Deep-learning lab review", "RAG evaluation review", "Agent build practical", "AI module practical",
          "Capstone review and demo", "Mock interviews with a take-home build"],
  outcomes=["Build and evaluate classical ML and transformer models", "Build RAG systems and measure their quality",
            "Build agents with tool use and MCP, with guardrails", "Deploy and monitor AI applications on AWS or Azure",
            "Fine-tune and serve open-weight models, and run LLM applications with versioning and monitoring"],
  note="Shares about three-quarters of its content with T12 Forward Deployed Engineering: the Placement Core, the AI module, Python, ML, LLM APIs, RAG, "
       "agents and evaluation. T11 goes deeper into the models (Math for ML, deep learning, fine-tuning and LLMOps); T12 goes into customer delivery."))

T.append(dict(code="T12", name="Forward Deployed Engineering (FDE)", tier=3, share=3, cloud="AWS (default) · 10 h",
  roles="Forward-deployed engineer, AI deployment / solutions engineer, customer engineer trainee",
  recruiters="AI product companies and start-ups with forward-deployed or solutions roles; GCC AI-enablement teams; services firms' AI and consulting practices",
  entry="By assessment: Python fluency plus a short problem-solving and communication interview. Shares its selection test with T11.",
  cert="None required: a customer-style engagement with a deployed, measured prototype is the proof",
  tools="Python, pandas, scikit-learn, Hugging Face, FastAPI, React + TypeScript, PostgreSQL, LLM APIs (Claude, OpenAI, Gemini), LangChain / LlamaIndex, LangGraph, MCP, pgvector, Docker, Terraform (basics), GitHub Actions",
  p1=[S("core", "Placement Core (DSA in Python)"), S("ai1"),
      M("Advanced Python and data libraries", 21, "fnd", [("Python idioms, type hints, OOP review", 3), ("NumPy", 3), ("pandas", 5), ("Visualisation", 2),
        ("APIs, async and HTTP clients", 3), ("Packaging, testing, Git hygiene", 3), ("FastAPI for model serving", 2)], "Data-processing package with tests."),
      M("Machine learning fundamentals (applied)", 29, "fnd", [("ML workflow and problem framing", 3), ("Preprocessing and feature engineering", 4),
        ("Linear and logistic regression", 3), ("Decision trees and ensembles: random forest, XGBoost", 4), ("Clustering and dimensionality reduction", 3),
        ("Evaluation, cross-validation, metrics", 4), ("Bias, overfitting, regularisation", 2), ("scikit-learn pipelines", 3), ("End-to-end ML project", 3)],
        "End-to-end model on a business dataset, explained to a non-technical reader."),
      M("Deep learning and transformers (applied)", 16, "fnd", [("Neural networks and backpropagation", 3), ("PyTorch basics", 2),
        ("Attention and the transformer architecture", 4), ("Tokenisation and embeddings", 2), ("Pretrained models with Hugging Face", 3), ("Fine-tuning overview (LoRA)", 2)],
        "Text classifier with a pretrained transformer."),
      M("Web front ends for AI applications", 16, "fnd", [("HTML, CSS and responsive layout essentials", 3), ("JavaScript and TypeScript essentials", 4),
        ("React components, state and hooks", 4), ("Forms, tables and charts for business users", 2), ("Calling APIs and streaming responses into the UI", 2),
        ("Accessibility and usability basics", 1)], "A React front end for a model API, used by a non-technical tester."),
      M("Data integration: SQL, APIs and files", 13, "fnd", [("Working with a customer's database: SQL in practice", 3),
        ("REST and GraphQL APIs, webhooks, OAuth clients", 3), ("Spreadsheets, PDFs and messy files", 3), ("Small ETL pipelines and scheduling", 2),
        ("Data privacy: masking, minimisation and access", 2)], "Pipeline that pulls from an API and a spreadsheet into PostgreSQL.")],
  p2=[M("LLM APIs and prompting", 8, "spc", [("Messages API, parameters, streaming", 2), ("Structured outputs and tool calling", 2),
        ("Prompt engineering and context management", 2), ("Open-weight models and local inference", 2)], "Structured-extraction service."),
      M("RAG and vector databases", 12, "spc", [("Embeddings and similarity", 2), ("Vector databases: pgvector, Chroma, Pinecone", 2),
        ("Chunking and document parsing", 2), ("Hybrid search and reranking", 2), ("RAG pipelines with LangChain / LlamaIndex", 2),
        ("RAG failure modes and fixes", 2)], "RAG over a customer's documents, measured against an evaluation set."),
      M("Agents, tool use and integrations", 13, "spc", [("Agent patterns: ReAct, planner-executor", 3), ("Tool use and function calling", 3),
        ("MCP: servers, clients, tool connections", 3), ("Multi-step workflows and state with LangGraph", 2), ("Human-in-the-loop and guardrails", 2)],
        "Agent that updates a CRM or ticketing sandbox through MCP tools, with approval."),
      M("Evaluation and guardrails", 8, "spc", [("Evaluation sets and metrics", 2), ("LLM-as-judge and regression testing", 2),
        ("Guardrails, prompt injection, safety", 2), ("Observability and tracing", 2)], "Evaluation harness run in CI."),
      M("Forward-deployed engineering practice", 16, "spc", [("Customer discovery, problem framing and success measures", 3),
        ("Working inside the customer's systems: access, data and security reviews", 3), ("Rapid prototyping and iteration with the customer's data", 3),
        ("Hardening a prototype: logging, error handling, cost and latency", 3), ("Solution design documents, ROI and trade-offs", 2),
        ("Demos, stakeholder updates, handover and training", 2)], "A three-day simulated customer engagement, from discovery call to handover."),
      M("Deploying into the customer's environment", 8, "cld", [("Containers and serverless deployment", 2),
        ("Private networking, secrets and scoped identity", 2), ("Infrastructure as code basics (Terraform)", 2), ("Monitoring, alerts and usage reporting", 2)],
        "Prototype deployed into a separate 'customer' account on AWS or Azure."),
      S("ai2"), S("cap"),
      S("int", extra="FDE rounds: Python and SQL, a live build against an API, a customer case interview, and a take-home prototype.")],
  ai3="Use an agent on an unfamiliar customer codebase: read it, plan an integration, make a reviewed change and connect it to an MCP tool.",
  capstones=["Forward-deployed engagement with a partner organisation: discovery, prototype on their data, deployment and handover",
             "AI integration into an existing business system (CRM, ticketing or ERP sandbox) through APIs and MCP, with human approval",
             "Document-processing pipeline for a back office, with a business-user front end, measured against the manual process"],
  assess=["Python and ML test", "Front-end and data-integration practical", "RAG and agent build practical", "Simulated customer engagement review: discovery, demo, handover",
          "AI module practical", "Capstone review and demo with the partner", "Mock interviews: live build and customer case"],
  outcomes=["Turn a vague customer problem into a scoped AI use case with success measures", "Build full-stack AI prototypes (React, FastAPI, LLM APIs, RAG, agents) on a customer's data",
            "Integrate securely with existing systems through APIs, webhooks and MCP", "Deploy, monitor and hand over the solution in the customer's cloud (AWS or Azure)",
            "Explain trade-offs, cost and results to technical and business stakeholders"],
  note="Kept as a separate track at LPU's request. It shares about three-quarters of its content with T11 (Placement Core, AI module, Python, ML, LLM APIs, RAG, "
       "agents, evaluation, capstone format). In place of Math for ML, deep-learning depth and fine-tuning, T12 adds web front ends, data integration, "
       "forward-deployed practice and deployment into the customer's environment."))

# ---------------------------------------------------------------- checks
def check():
    for m in SHARED.values():
        for g in m["groups"]:
            assert sum(h for _, h in g[2]) == g[1], (m["title"], g[0])
        assert sum(g[1] for g in m["groups"]) == m["hours"], m["title"]
    for t in T:
        lanes = t.get("lanes") or {"": t["p2"]}
        for mods in [t["p1"], *lanes.values()]:
            for m in mods:
                assert sum(h for _, h in m["units"]) == m["hours"], (t["code"], m["name"], sum(h for _, h in m["units"]))
        assert sum(m["hours"] for m in t["p1"]) == 170, (t["code"], "P1", sum(m["hours"] for m in t["p1"]))
        for ln, mods in lanes.items():
            assert sum(m["hours"] for m in mods) == 120, (t["code"], ln, sum(m["hours"] for m in mods))
            ai = sum(m["hours"] for m in t["p1"] + mods if m["kind"] == "ai")
            assert ai == 30, (t["code"], ln, "AI hours", ai)
    assert len(T) == 12 and sum(t["share"] for t in T) == 100


def lanes_of(t):
    return t.get("lanes") or {"Phase 2": t["p2"]}


def kind_totals(mods):
    out = {}
    for m in mods:
        out[m["kind"]] = out.get(m["kind"], 0) + m["hours"]
    return out

# ---------------------------------------------------------------- Part A text
INTRO = ("This document turns the agreed track structure into course plans. Following LPU's revised hours, each of the 12 tracks runs for "
         "290 instructional hours: 170 in Phase 1 and 120 in Phase 2, at 5 hours a day. Every module is broken into topics with hours, and every "
         "total has been checked: modules add up to their topics, phases to 170 and 120, and each track (and each Phase 2 lane) to 290.")
DELIVERY = [
    ("Phase 1 (170 h)", "Run in the pre-final year: 34 teaching days of 5 hours, six days a week, so about six weeks. Two strands run side by side "
     "every day: the Placement Core (1–2 h a day) and the track foundation (2–4 h a day). AI Literacy takes one hour a day on days 5–19."),
    ("Phase gate", "Between the phases: an AI-off coding test, an SQL test and a track-foundation test. With the rest of Phase 1's assessments they place "
     "each student in a Higher or Lower performance bucket. Every student continues to Phase 2: a Higher-bucket student may sit the Tier 3 entry "
     "assessment, a student may move to a better-fit lane, and a Lower-bucket student gets an improvement plan and a re-check on day 12 of Phase 2."),
    ("Phase 2 (120 h)", "Run so it ends just before the final-year drive season: 24 teaching days of 5 hours, six days a week, so four weeks. "
     "Specialisation and cloud first (days 1–14), the AI-Assisted Engineering part just before and into the capstone (days 11–19), the capstone in "
     "the last two weeks (days 15–23) and interview readiness in the final week (days 20–24)."),
    ("Outside the 290 h", "Aptitude, verbal and soft skills; about 1–2 hours of self-practice a day for coding-heavy blocks; electives "
     "(Next.js, Kubernetes, Terraform); the ~40 h Tier-Upgrade Sprint before the drives."),
    ("Batch and labs", "60 students or fewer per batch. Labs: student cloud accounts with spending limits (Azure or AWS, per the track's default), "
     "Salesforce / ServiceNow developer instances (T6), a cyber range (T8), and accounts on the AI module's tools."),
]
ASSESS = [("Phase 1", "Weekly AI-off DSA contests 20% · module tests 30% · mini-projects 20% · phase-gate assessment 30%"),
          ("Phase 2", "Module practicals, including the cloud deployment practical where the track has cloud, 25% · AI module practical 10% · "
           "capstone 40% · mock interviews and company-pattern tests 25%"),
          ("Performance buckets", "After each phase, a composite of 70 or more out of 100 plus the phase's conditions puts a student in the Higher bucket; "
           "everyone else is in the Lower bucket, with an improvement plan. The rubric for each track and phase is in the evaluation rubrics document, "
           "and the Excel score sheets work out each student's bucket."),
          ("AI rules", "DSA practice, Core assessments and mock coding rounds are AI-off, as campus tests are. The capstone uses agents openly, with review notes "
           "on AI-written changes. Agent use is assessed separately in the AI module practical."),
          ("Certification", "Each track names one industry certification. Attempts are scheduled in the interview-readiness block; the exam fee sits outside "
           "the training budget unless LPU decides otherwise.")]

# ---------------------------------------------------------------- Markdown
def units_md(units):
    return " · ".join(f"{u} ({h})" for u, h in units)


def md():
    o = ["# LPU Technical Training Tracks: Detailed Course Plans", "",
         "**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)  ", "**Date:** December 2026  ",
         "**Scope:** Module-by-module plans for the 12 finalised tracks, each 290 hours (Phase 1: 170 h, Phase 2: 120 h, at 5 hours a day).", "", "---", "",
         "## How to read this document", "", INTRO, "",
         "- **Part A** sets out what all tracks share: the delivery model, the assessment framework and the shared modules (Placement Core, AI module, "
         "Cloud Deployment Essentials, capstone, interview readiness). They are defined once and referenced in each plan.",
         "- **Part B** has one plan per track: profile, hours by block, Phase 1 and Phase 2 module tables with topic hours and labs, assessments, "
         "capstone options and outcomes.", "- **Appendix** summarises the hours of every track by block.", "",
         "Hours in brackets are class hours. Self-practice is extra.", "", "---", "", "## Part A: Common elements", "",
         "### A1. Delivery model", "", "| Item | Plan |", "|---|---|"]
    o += [f"| **{a}** | {b} |" for a, b in DELIVERY]
    o += ["", "**Assessment framework (proposed weights)**", "", "| Item | Plan |", "|---|---|"]
    o += [f"| **{a}** | {b} |" for a, b in ASSESS]
    for key, num in [("core", "A2"), ("ai1", "A3"), ("ai2", "A3"), ("cloud", "A4"), ("cap", "A5"), ("int", "A6")]:
        m = SHARED[key]
        o += ["", f"### {num}. {m['title']} ({m['hours']} h)", "", m["note"], "", "| Block | Hours | Topics (hours) | Practice / output |", "|---|---|---|---|"]
        o += [f"| {g[0]} | {g[1]} | {units_md(g[2])} | {g[3]} |" for g in m["groups"]]
    o += ["", "---", "", "## Part B: Track plans"]
    for t in T:
        o += ["", f"### {t['code']} {t['name']}", "", f"*{TIER[t['tier']][0]} · {t['share']}% of the cohort*", "",
              "| | |", "|---|---|", f"| **Target roles** | {t['roles']} |", f"| **Recruiters** | {t['recruiters']} |",
              f"| **Entry** | {t['entry']} |", f"| **Cloud** | {t['cloud']} |", f"| **Certification** | {t['cert']} |", f"| **Tools** | {t['tools']} |", ""]
        if t.get("note"):
            o += [f"*{t['note']}*", ""]
        for title, mods in [("Phase 1 (170 h)", t["p1"]), *[(f"Phase 2 · {k} (120 h)" if k != "Phase 2" else "Phase 2 (120 h)", v) for k, v in lanes_of(t).items()]]:
            o += [f"**{title}**", "", "| Module | Hours | Topics (hours) | Labs / output |", "|---|---|---|---|"]
            for m in mods:
                if m["shared"]:
                    o.append(f"| {m['name']} | {m['hours']} | Shared module: see Part A, {m['shared']}. | {m['lab']} |")
                else:
                    o.append(f"| {m['name']} | {m['hours']} | {units_md(m['units'])} | {m['lab']} |")
            o.append("")
        o += [f"**Agent work for this track (AI module, part 2, 3 h):** {t['ai3']}", "", "**Assessments:** " + " · ".join(t["assess"]), "",
              "**Capstone options:**", ""] + [f"- {c}" for c in t["capstones"]] + ["", "**By the end of the track, students can:**", ""] + [f"- {x}" for x in t["outcomes"]] + ["", "---"]
    o += ["", "## Appendix: hours by block", "", "| Track | Core / DSA | AI | Foundation | Specialisation | Cloud | Capstone | Interview | Total |", "|---|---|---|---|---|---|---|---|---|"]
    for t in T:
        for ln, mods in lanes_of(t).items():
            k = kind_totals(t["p1"] + mods)
            label = t["code"] + ("" if ln == "Phase 2" else f" ({ln})")
            o.append(f"| {label} | " + " | ".join(str(k.get(x, 0)) for x in ["core", "ai", "fnd", "spc", "cld", "cap", "int"]) + f" | **{sum(k.values())}** |")
    o += ["", "Cloud hours are counted separately from specialisation here. In T7 the Core column is the language refresher, DSA and SQL / CS fundamentals block; "
          "in T10 it is the deeper Phase 1 block that replaces the Core.", ""]
    return "\n".join(o)

# ---------------------------------------------------------------- HTML
E = html.escape
CSS = """
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:Figtree,Arial,sans-serif;color:#14161B;background:#fff;font-size:14px;line-height:1.45}
.w{max-width:960px;margin:0 auto;padding:0 28px}
header{padding:40px 0 12px}
.stripe{display:flex;width:240px;height:8px;margin-bottom:22px}.stripe i{flex:1}
.eb{font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#0A5CFF;margin:0 0 6px}
h1{font-size:36px;line-height:1.1;margin:0 0 10px;font-weight:800}
h2{font-size:26px;margin:0 0 10px;font-weight:800;line-height:1.15}
h3{font-size:17px;margin:20px 0 8px;font-weight:800}
p{margin:0 0 8px}.lede{font-size:16px;color:#4A5160}
.mute{color:#4A5160}.small{font-size:12px;color:#6B7280}
section{padding:22px 0}
table{width:100%;border-collapse:collapse;margin:6px 0 10px}
th{font-size:11px;text-transform:uppercase;letter-spacing:.7px;color:#6B7280;text-align:left;padding:6px 8px;border-bottom:2px solid #14161B}
td{padding:7px 8px;border-bottom:1px solid #E6E4DC;vertical-align:top;font-size:13px}
td.h{font-weight:800;text-align:right;white-space:nowrap}
td.n{font-weight:700;width:22%}
td.l{color:#4A5160;width:24%}
.ul div{display:flex;justify-content:space-between;gap:12px;padding:1.5px 0;border-bottom:1px dotted #E2E0D8;font-size:12.5px;line-height:1.3}.ul div:last-child{border-bottom:0}.ul b{font-weight:800;color:#4A5160;white-space:nowrap}
tr.sh td{background:#F6F5F0}
tr.tot td{font-weight:800;border-bottom:2px solid #14161B}
.kd{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:6px;vertical-align:0}
.toc{columns:2;gap:28px;margin:8px 0 0;padding:0;list-style:none}
.toc li{padding:4px 0;border-bottom:1px solid #EFEDE6;font-size:13.5px;break-inside:avoid}
.toc b{display:inline-block;width:40px}
.facts{display:grid;grid-template-columns:150px 1fr;gap:0;border-top:1px solid #E6E4DC;margin:10px 0}
.facts div{padding:6px 8px;border-bottom:1px solid #E6E4DC;font-size:13px}
.facts .k{font-weight:800;color:#4A5160;font-size:11.5px;text-transform:uppercase;letter-spacing:.6px;padding-top:8px}
.thead{border-left:8px solid;padding:4px 0 4px 14px;margin-bottom:6px}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.chip{font-size:12px;border:1px solid #DCDAD2;border-radius:20px;padding:2px 10px;color:#4A5160}
.bar{display:flex;height:26px;border-radius:5px;overflow:hidden;margin:6px 0 4px;gap:2px}
.bar div{display:flex;align-items:center;justify-content:center;font-size:11.5px;font-weight:800;color:#fff;min-width:0}
.bar .spc,.bar .int{color:#14161B}
.blabel{font-size:12px;font-weight:700;margin-top:8px}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:11.5px;color:#4A5160;margin:4px 0 8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.box{background:#F6F5F0;border-radius:10px;padding:12px 14px}
.box h3{margin-top:0}
ul{margin:4px 0 0;padding-left:18px}li{margin:2px 0;font-size:13px}
.note{border-left:3px solid #B87D00;padding:4px 10px;background:#FFF8E6;font-size:13px;margin:8px 0}
"""
KC = {k: v[1] for k, v in KIND.items()}


def units_html(units):
    return "<div class='ul'>" + "".join(f"<div><span>{E(u)}</span><b>{h}</b></div>" for u, h in units) + "</div>"


def bar_html(mods, label):
    k = kind_totals(mods)
    order = list(dict.fromkeys(m["kind"] for m in mods))  # teaching order, same kinds merged
    cells = "".join(f"<div class='{x}' style='flex:{k[x]};background:{KC[x]}'>{k[x]}</div>" for x in order)
    return f"<p class='blabel'>{E(label)}</p><div class='bar'>{cells}</div>"


def mod_table(mods, title):
    rows = ""
    for m in mods:
        dot = f"<span class='kd' style='background:{KC[m['kind']]}'></span>"
        if m["shared"]:
            rows += (f"<tr class='sh'><td class='n'>{dot}{E(m['name'])}</td><td class='h'>{m['hours']}</td>"
                     f"<td>Shared module: see Part A, {m['shared']}.</td><td class='l'>{E(m['lab'])}</td></tr>")
        else:
            rows += (f"<tr><td class='n'>{dot}{E(m['name'])}</td><td class='h'>{m['hours']}</td><td>{units_html(m['units'])}</td>"
                     f"<td class='l'>{E(m['lab'])}</td></tr>")
    return (f"<h3>{E(title)}</h3><table><colgroup><col style='width:22%'><col style='width:6%'><col><col style='width:24%'></colgroup>"
            f"<thead><tr><th>Module</th><th style='text-align:right'>Hours</th><th>Topics (hours)</th><th>Labs / output</th></tr></thead><tbody>{rows}</tbody></table>")


def page():
    legend = "".join(f"<span><i class='kd' style='background:{c}'></i>{E(l)}</span>" for l, c in KIND.values())
    toc = "".join(f"<li><b>{t['code']}</b>{E(t['name'])}</li>" for t in T)
    h = [f"<header><div class='w'><div class='stripe'><i style='background:#D42A1E'></i><i style='background:#0A5CFF'></i>"
         f"<i style='background:#B87D00'></i><i style='background:#6A35E8'></i></div>"
         f"<p class='eb'>Hitbullseye × Lovely Professional University</p><h1>Technical training tracks: detailed course plans</h1>"
         f"<p class='lede'>Module-by-module plans for the 12 finalised tracks · 290 hours each (Phase 1: 170 h, Phase 2: 120 h, 5 hours a day) · December 2026</p></div></header>",
         f"<section id='intro'><div class='w'><h2>How to read this document</h2><p>{E(INTRO)}</p>"
         "<ul><li><b>Part A</b> sets out what all tracks share: the delivery model, the assessment framework and the shared modules, defined once.</li>"
         "<li><b>Part B</b> has one plan per track: profile, hours bar, Phase 1 and Phase 2 module tables with topic hours and labs, assessments, capstone options and outcomes.</li>"
         "<li>The <b>appendix</b> summarises every track's hours by block.</li></ul>"
         f"<p class='small'>Numbers after each topic are class hours. Self-practice is extra. Block colours:</p><div class='legend'>{legend}</div>"
         f"<h3>Tracks in Part B</h3><ul class='toc'>{toc}</ul></div></section>"]
    rows = "".join(f"<tr><td class='n'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in DELIVERY)
    arows = "".join(f"<tr><td class='n'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in ASSESS)
    h.append(f"<section id='partA'><div class='w'><p class='eb'>Part A</p><h2>Common elements</h2><h3>A1. Delivery model</h3><table>{rows}</table>"
             f"<h3>Assessment framework (proposed weights)</h3><table>{arows}</table></div></section>")
    for key, num in [("core", "A2"), ("ai1", "A3"), ("ai2", "A3"), ("cloud", "A4"), ("cap", "A5"), ("int", "A6")]:
        m = SHARED[key]
        r = "".join(f"<tr><td class='n'>{E(g[0])}</td><td class='h'>{g[1]}</td><td>{units_html(g[2])}</td><td class='l'>{E(g[3])}</td></tr>" for g in m["groups"])
        sid = f" id='sh-{key}'"
        h.append(f"<section{sid}><div class='w'><h3>{num}. {E(m['title'])} · {m['hours']} h</h3><p class='mute'>{E(m['note'])}</p>"
                 f"<table><colgroup><col style='width:20%'><col style='width:6%'><col><col style='width:26%'></colgroup>"
                 f"<tr><th>Block</th><th style='text-align:right'>Hours</th><th>Topics (hours)</th><th>Practice / output</th></tr>{r}</table></div></section>")
    for t in T:
        tl, tc = TIER[t["tier"]]
        facts = "".join(f"<div class='k'>{a}</div><div>{E(b)}</div>" for a, b in [("Target roles", t["roles"]), ("Recruiters", t["recruiters"]),
                        ("Entry", t["entry"]), ("Cloud", t["cloud"]), ("Certification", t["cert"]), ("Tools", t["tools"])])
        bars = bar_html(t["p1"], "Phase 1 · 170 h") + "".join(bar_html(v, f"Phase 2 · {k} · 120 h" if k != "Phase 2" else "Phase 2 · 120 h") for k, v in lanes_of(t).items())
        body = mod_table(t["p1"], "Phase 1 · 170 hours")
        for k, v in lanes_of(t).items():
            body += mod_table(v, f"Phase 2 · {k} · 120 hours" if k != "Phase 2" else "Phase 2 · 120 hours")
        note = f"<p class='note'>{E(t['note'])}</p>" if t.get("note") else ""
        h.append(f"<section id='{t['code'].lower()}'><div class='w'><div class='thead' style='border-color:{tc}'><p class='eb' style='color:{tc}'>Part B · {E(tl)}</p>"
                 f"<h2>{t['code']} {E(t['name'])}</h2><div class='chips'><span class='chip'>{t['share']}% of the cohort</span><span class='chip'>Cloud: {E(t['cloud'])}</span></div></div>"
                 f"<div class='facts'>{facts}</div>{note}{bars}<div class='legend'>{legend}</div>{body}"
                 f"<p><b>Agent work for this track</b> (AI module part 2, 3 h): {E(t['ai3'])}</p>"
                 f"<div class='two'><div class='box'><h3>Assessments</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['assess'])}</ul>"
                 f"<h3>Capstone options</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['capstones'])}</ul></div>"
                 f"<div class='box'><h3>By the end, students can</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['outcomes'])}</ul></div></div></div></section>")
    rows = ""
    for t in T:
        for ln, mods in lanes_of(t).items():
            k = kind_totals(t["p1"] + mods)
            label = t["code"] + ("" if ln == "Phase 2" else f" · {ln}")
            rows += f"<tr><td class='n'>{E(label)}</td>" + "".join(f"<td class='h'>{k.get(x, 0) or '–'}</td>" for x in ["core", "ai", "fnd", "spc", "cld", "cap", "int"]) + f"<td class='h'>{sum(k.values())}</td></tr>"
    heads = "".join(f"<th style='text-align:right'><i class='kd' style='background:{KC[x]}'></i>{E(KIND[x][0])}</th>" for x in ["core", "ai", "fnd", "spc", "cld", "cap", "int"])
    h.append(f"<section id='appendix'><div class='w'><p class='eb'>Appendix</p><h2>Hours by block, every track</h2><table><tr><th>Track</th>{heads}<th style='text-align:right'>Total</th></tr>{rows}</table>"
             "<p class='small'>Cloud hours are counted separately from specialisation here. In T7 the Core / DSA column is the language refresher, DSA and SQL / CS block; "
             "in T10 it is the deeper Phase 1 block that replaces the Core.</p></div></section>")
    return ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>LPU technical training tracks: detailed course plans</title>"
            "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap'>"
            f"<style>{CSS}</style></head><body>{''.join(h)}</body></html>")


if __name__ == "__main__":
    check()
    open(MD_OUT, "w", encoding="utf-8").write(md())
    os.makedirs(os.path.dirname(HTML_OUT), exist_ok=True)
    open(HTML_OUT, "w", encoding="utf-8").write(page())
    print("checks passed;", MD_OUT, HTML_OUT)
