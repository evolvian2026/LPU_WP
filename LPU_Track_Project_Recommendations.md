# Technical training tracks: project recommendations

Hitbullseye × Lovely Professional University · 20 projects per track, 240 in all, with problem statements, implementation guidelines and step-by-step instructions · December 2026

This catalogue gives Hitbullseye trainers and LPU faculty 20 ready-to-run projects for each of the 12 finalised tracks: 240 in all. Each project has a problem statement, implementation guidelines, the tech stack, step-by-step instructions, deliverables and stretch goals. The projects follow the course plans: Phase 1 projects use the Phase 1 modules, Phase 2 projects add the specialisation, the track's default cloud and AI-assisted engineering, and the capstone-grade projects are the capstone options from the course plans with one addition per track.

## How to use this catalogue

- **Order.** Projects are numbered in teaching order. Phase 1 projects come first (individual work), then Phase 2, then capstone-grade projects for teams of 3 to 4. In T5 and T6 the Phase 2 and capstone projects are split by lane.
- **Minimum load.** Each student completes at least 4 Phase 1 projects, 3 Phase 2 projects and 1 capstone-grade project. The rest are for faster learners, extra lab days, hackathons and portfolio building. Trainers choose; the catalogue is not a fixed sequence. Students in the Lower bucket after Phase 1 rebuild foundations with set 1 projects named in their improvement plan.
- **Effort.** The effort shown is the total for one student (or one team for capstones): lab hours in class plus self-practice. Phase 1 projects take 6 to 12 h, Phase 2 projects 12 to 20 h, capstone-grade projects 40 to 60 h per team.
- **Data.** Use public or synthetic data only. No real student, patient, customer or financial records. Where a project names a public dataset or API, any equivalent will do.
- **Cloud.** Phase 2 projects use the track's default cloud from the course plans. The table below gives the equivalent service on the other cloud for batches that chose it. Use free-tier or credit-backed student accounts, set a budget alert first, and delete resources after the review.

### Standards for every project

- A Git repository from day one, with small, meaningful commits; for team projects, feature branches and reviewed pull requests.
- A README with the problem, how to run it, screenshots, design decisions and known limits.
- Automated tests for the core logic, and a CI run on every push for Phase 2 and capstone projects.
- No secrets in code: environment variables locally, the cloud's secret store when deployed.
- Input validation and clear error messages; no stack traces shown to users.
- For Phase 2 and capstone projects: a 3-minute demo video and a live or recorded deployment.
- A viva: the student explains any line of the code and any design choice. Code the student cannot explain earns no credit.

### Use of AI

- **Phase 1 projects.** AI may explain concepts, errors and documentation. It does not write the project's code. This protects the fundamentals that the AI-off placement tests measure.
- **Phase 2 projects.** AI coding assistants (Claude Code, Codex, Google Antigravity or similar) are allowed. Keep an AI log: the prompt, what was accepted, what was changed and why, and how it was tested.
- **Capstone projects.** As Phase 2, plus a short AI-usage section in the report and a review of every AI-written change by a teammate.

### Cloud services: Azure and AWS equivalents

| Need | Azure | AWS |
|---|---|---|
| Virtual machines | Azure Virtual Machines | Amazon EC2 |
| Object storage | Azure Blob Storage | Amazon S3 |
| Managed SQL database | Azure Database for PostgreSQL / MySQL, Azure SQL | Amazon RDS |
| Container registry | Azure Container Registry (ACR) | Amazon ECR |
| Run containers | Azure Container Apps | Amazon ECS on Fargate |
| Managed web app platform | Azure App Service | AWS Elastic Beanstalk |
| Serverless functions | Azure Functions | AWS Lambda |
| Messaging and events | Azure Service Bus, Event Grid, Event Hubs | Amazon SQS, SNS, EventBridge, Kinesis |
| Identity and access | Microsoft Entra ID, Azure RBAC, managed identities | AWS IAM roles and policies |
| Secrets | Azure Key Vault | AWS Secrets Manager / SSM Parameter Store |
| Monitoring and logs | Azure Monitor, Application Insights | Amazon CloudWatch |
| CI/CD sign-in | GitHub Actions with OpenID Connect to Azure | GitHub Actions with OpenID Connect to AWS |

### Evaluation rubric (100 marks)

| Criterion | Marks | What earns them |
|---|---:|---|
| Working solution | 30 | Meets the problem statement; handles the edge cases named in the steps. |
| Code quality and design | 20 | Readable, structured, sensible names; design choices explained in the README. |
| Testing | 15 | Automated tests for the core logic; meaningful cases, not only the happy path. |
| Engineering practice | 15 | Git history, CI, documentation, secrets handled correctly, AI log where required. |
| Deployment and security | 10 | Runs where it should (local, container or cloud); least privilege, validated input. |
| Presentation and viva | 10 | Clear demo; the student can explain the code and the trade-offs. |

## T1 Java Full Stack

Cloud: Azure (default) · 30 h.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T1-01 | Library circulation manager (console) | Phase 1 · Core Java and OOP | Foundation | 8–10 h |
| T1-02 | Personal finance ledger with file persistence | Phase 1 · Core Java and OOP | Foundation | 8–10 h |
| T1-03 | Student results analytics with the Streams API | Phase 1 · Core Java and OOP | Foundation | 6–8 h |
| T1-04 | Multithreaded log analyser | Phase 1 · Core Java and OOP | Intermediate | 10–12 h |
| T1-05 | Responsive portfolio site with a validated contact form | Phase 1 · HTML, CSS and JavaScript | Foundation | 6–8 h |
| T1-06 | Expense splitter in vanilla JavaScript | Phase 1 · HTML, CSS and JavaScript | Foundation | 8–10 h |
| T1-07 | Movie explorer in React | Phase 1 · React | Foundation | 8–10 h |
| T1-08 | Kanban task board in React | Phase 1 · React | Intermediate | 10–12 h |
| T1-09 | Library REST API with Spring Boot and JPA | Phase 2 · Spring Boot, JPA, REST | Intermediate | 12–15 h |
| T1-10 | Secure the API: JWT authentication and roles | Phase 2 · Spring Security | Intermediate | 12–15 h |
| T1-11 | Product catalogue with search, paging and caching | Phase 2 · Spring Boot, JPA, REST | Intermediate | 12–15 h |
| T1-12 | File attachments with Azure Blob Storage | Phase 2 · Cloud Deployment Essentials (Azure) | Intermediate | 10–12 h |
| T1-13 | Order and inventory microservices | Phase 2 · Spring Boot microservices intro | Advanced | 15–20 h |
| T1-14 | Test suite with Testcontainers and a coverage gate | Phase 2 · Spring Boot testing | Intermediate | 10–12 h |
| T1-15 | Deploy a full-stack app to Azure with CI/CD | Phase 2 · Cloud Deployment Essentials (Azure) | Advanced | 15–18 h |
| T1-16 | AI-assisted feature delivery on an unfamiliar codebase | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 10–12 h |
| T1-17 | Order management and e-commerce platform | Capstone · Java Full Stack | Capstone | 50–60 h |
| T1-18 | Campus placement portal | Capstone · Java Full Stack | Capstone | 50–60 h |
| T1-19 | Hospital appointment and billing system | Capstone · Java Full Stack | Capstone | 50–60 h |
| T1-20 | Group expense-sharing and settlement app | Capstone · Java Full Stack | Capstone | 40–50 h |

### T1-01 Library circulation manager (console)

*Phase 1 · Core Java and OOP · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A college library tracks issues and returns in a register, so nobody knows which books are overdue, who holds them or what fines are owed. Build a console application that manages books, members and loans, enforces borrowing limits and calculates late fines.

**Implementation guidelines**

- Model Book, Member, Loan and Library as classes; keep fields private and expose behaviour, not setters.
- Use an interface (FinePolicy) so the fine rule can change without touching the loan code.
- Store data in collections: a Map from ISBN to Book and a List of loans; choose each collection deliberately and say why in the README.
- Throw custom checked exceptions (BookNotAvailableException, LimitExceededException) and handle them at the menu layer.

**Tech stack.** Java 21, Maven, JUnit 5, IntelliJ IDEA or VS Code

**Step-by-step**

1. Write the use cases first: add book, register member, issue, return, list overdue, show member history.
2. Create the Maven project and the domain classes with constructors, equals/hashCode and toString.
3. Implement issue and return in a LibraryService, enforcing a limit of 3 books per student and 5 per faculty member.
4. Implement FinePolicy as ₹2 per day after 14 days, capped at ₹200, and inject it into the service.
5. Build a menu-driven console UI with Scanner, validating every input and re-prompting on bad values.
6. Write JUnit 5 tests for issue, return, limit breaches and fine boundaries (day 14, day 15, cap).
7. Add a report that lists overdue loans sorted by days overdue, using a Comparator.

**Deliverables.** Source on GitHub, passing tests, a README with a class diagram and a sample session transcript.

**Stretch goals.** Persist data to a CSV file on exit and reload it on start; add a reservation queue for books that are out.

### T1-02 Personal finance ledger with file persistence

*Phase 1 · Core Java and OOP · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Students lose track of where their monthly allowance goes. Build a ledger that records income and expenses by category, saves them to disk, and produces a monthly summary showing totals, the biggest categories and the savings rate.

**Implementation guidelines**

- Represent a transaction as an immutable record with LocalDate, BigDecimal amount, enum Category and a note; never use double for money.
- Keep file handling in a separate repository class so the logic can be tested without touching the disk.
- Use try-with-resources for every file operation and report I/O errors in plain language.

**Tech stack.** Java 21 (records, enums, java.time, java.nio.file), Maven, JUnit 5

**Step-by-step**

1. Define the Transaction record and the Category enum (FOOD, TRAVEL, RENT, BOOKS, OTHER, INCOME).
2. Write a TransactionRepository interface with an in-memory version for tests and a CSV-file version for the app.
3. Implement add, delete by id and list by month in a LedgerService.
4. Implement the monthly summary: income, expense, savings rate and the top three expense categories.
5. Build a console menu and validate dates (dd-MM-yyyy) and positive amounts.
6. Write JUnit tests for the summary maths, including a month with no income and rounding to two decimals.
7. Test the CSV repository with a temporary directory (@TempDir) for save, load and a corrupted line.

**Deliverables.** Repository, tests, sample data file, README with a summary screenshot.

**Stretch goals.** Add budgets per category with a warning at 80% of the budget; export the summary as a formatted text report.

### T1-03 Student results analytics with the Streams API

*Phase 1 · Core Java and OOP · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** The examination cell receives marks as a CSV export and builds reports by hand. Build a tool that reads the file and produces topper lists, subject averages, grade distributions and a list of students at risk, using the Java Streams API throughout.

**Implementation guidelines**

- Parse each line into a record and skip bad lines with a logged warning instead of crashing.
- Express every report as a stream pipeline using groupingBy, averagingDouble, partitioningBy and sorted with comparators.
- Keep report methods pure (input list in, result out) so they are easy to test.

**Tech stack.** Java 21, Streams API, Collectors, Maven, JUnit 5

**Step-by-step**

1. Generate a synthetic CSV of 200 students across 4 sections and 5 subjects.
2. Write the parser and a Student record (roll number, name, section, Map of subject to marks).
3. Implement the top 5 overall and the top student per section.
4. Implement average marks per subject and per section, rounded to one decimal.
5. Implement the grade distribution (O, A+, A, B+, B, C, F) using a grading function.
6. Implement the at-risk list: students failing two or more subjects, sorted by total.
7. Write JUnit tests for each report using a small hand-made dataset with known answers.

**Deliverables.** Repository, tests, sample CSV and a printed report in the README.

**Stretch goals.** Rewrite one report with parallel streams and measure whether it is faster on 100,000 rows; explain the result.

### T1-04 Multithreaded log analyser

*Phase 1 · Core Java and OOP · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** An operations team has hundreds of server log files and needs a quick summary: error counts by type, the slowest endpoints and requests per minute. Reading them one by one is slow. Build a concurrent analyser that processes files in parallel and merges the results safely.

**Implementation guidelines**

- Process one file per task with a fixed thread pool sized from Runtime.availableProcessors().
- Use thread-safe structures (ConcurrentHashMap with merge, LongAdder) or merge per-file results at the end; never share an unsynchronised HashMap.
- Parse lines with a precompiled regular expression and count lines that do not match.

**Tech stack.** Java 21, ExecutorService, CompletableFuture, ConcurrentHashMap, java.nio.file, JUnit 5

**Step-by-step**

1. Write a generator that creates 50 log files of 100,000 lines in a fixed format (timestamp, level, endpoint, latency).
2. Implement a single-threaded analyser first and record its run time as the baseline.
3. Refactor so each file is analysed by a task submitted to an ExecutorService.
4. Merge the per-file results into totals: errors by level, the p95 latency per endpoint and requests per minute.
5. Shut the pool down cleanly and handle InterruptedException correctly.
6. Compare run times for 1, 2, 4 and 8 threads and chart them in the README.
7. Test the parser and the merge logic with JUnit, including malformed lines.

**Deliverables.** Repository, generator, benchmark table and a short note on why the speed-up stops growing.

**Stretch goals.** Use virtual threads (Java 21) and compare; add a watch mode that analyses new files as they arrive.

### T1-05 Responsive portfolio site with a validated contact form

*Phase 1 · HTML, CSS and JavaScript · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Recruiters look at a candidate's online presence before an interview. Build a personal portfolio site that works on phone and desktop, meets basic accessibility standards and has a contact form that validates input in the browser.

**Implementation guidelines**

- Use semantic elements (header, nav, main, section, footer) and one h1 per page.
- Design mobile first and add breakpoints at 768 px and 1024 px.
- Validate the form with JavaScript and show errors next to the field, not in alert boxes.

**Tech stack.** HTML5, CSS3 (Flexbox, Grid, media queries), vanilla JavaScript, Lighthouse, GitHub Pages

**Step-by-step**

1. Sketch the layout: hero, about, skills, projects, contact.
2. Build the HTML structure with semantic tags and alt text for every image.
3. Style with CSS variables for colours and spacing; lay out the project cards with CSS Grid.
4. Add a mobile navigation menu that toggles with a button and works with the keyboard.
5. Write form validation: required fields, email format and a message of at least 20 characters.
6. Run Lighthouse and fix issues until accessibility and best practices score 90 or more.
7. Publish on GitHub Pages and test on a real phone.

**Deliverables.** Live URL, repository and the Lighthouse report screenshot.

**Stretch goals.** Add a dark-mode toggle that remembers the choice; send the form to a free form-handling service.

### T1-06 Expense splitter in vanilla JavaScript

*Phase 1 · HTML, CSS and JavaScript · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Friends on a trip pay for different things and argue about who owes whom. Build a single-page app that records shared expenses and computes the smallest set of payments that settles everyone, without any framework.

**Implementation guidelines**

- Separate the settlement algorithm (a pure module) from DOM code so it can be tested.
- Store state in one object and re-render from it; do not read values back from the DOM.
- Work in paise (integers) to avoid floating-point errors.

**Tech stack.** HTML, CSS, JavaScript (ES modules), localStorage, Vitest for the settlement logic

**Step-by-step**

1. Define the data model: people, and expenses (payer, amount, who shares it).
2. Build forms to add people and expenses, with validation.
3. Compute each person's net balance from the expenses.
4. Implement the settlement: repeatedly match the largest debtor with the largest creditor.
5. Render balances and the settlement list, updating after every change.
6. Persist state to localStorage and restore it on load.
7. Test the settlement with Vitest, including uneven splits and a person who owes nothing.

**Deliverables.** Repository, live demo on GitHub Pages and tests.

**Stretch goals.** Support unequal shares (percentages); export the settlement as a shareable text summary.

### T1-07 Movie explorer in React

*Phase 1 · React · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a React app that searches a public movie API, shows results with posters, opens a details page and keeps a watch-list. It should handle slow networks, empty results and API errors gracefully, as production apps must.

**Implementation guidelines**

- Keep API calls in a service module and wrap them in a custom hook (useMovies) that returns data, loading and error.
- Debounce the search input (400 ms) so the API is not called on every keystroke.
- Keep the API key in a .env file that is not committed.

**Tech stack.** React 18 with Vite, React Router, fetch, CSS modules, a public movie API (for example TMDB with a free key) or a local JSON server

**Step-by-step**

1. Scaffold with Vite and set up routes: search, details (/movie/:id) and watch-list.
2. Build the search page with a controlled input and a debounced query.
3. Render results as cards with poster, title and year; show a skeleton while loading.
4. Build the details page that fetches by id and handles a 404.
5. Implement the watch-list with useContext and persist it to localStorage.
6. Add error and empty states with a retry button.
7. Write two component tests with Vitest and React Testing Library.

**Deliverables.** Repository, deployed demo and a README listing the components and hooks.

**Stretch goals.** Add infinite scroll with IntersectionObserver; add filters for year and genre.

### T1-08 Kanban task board in React

*Phase 1 · React · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Small teams need a lightweight board to move tasks from To do to Done. Build a Kanban board with drag and drop, task editing, filters and persistence, structured the way a real React codebase is.

**Implementation guidelines**

- Hold board state in a reducer with explicit actions (ADD_TASK, MOVE_TASK, EDIT_TASK, DELETE_TASK).
- Split the UI into Board, Column, TaskCard and TaskModal components, each with clear props.
- Make drag and drop keyboard-accessible, as dnd-kit supports.

**Tech stack.** React with Vite, useReducer and Context, a drag-and-drop library (dnd-kit), Vitest, React Testing Library

**Step-by-step**

1. Design the state shape: columns with ordered task ids and a tasks map.
2. Implement the reducer and test every action with Vitest.
3. Build the column and card components from the state.
4. Add drag and drop between and within columns.
5. Add a modal to create and edit tasks with title, description, priority and due date.
6. Add filters by priority and a search box.
7. Persist the board to localStorage and test one full user flow with React Testing Library.

**Deliverables.** Repository, live demo, reducer tests and a component-tree diagram in the README.

**Stretch goals.** Add multiple boards and undo/redo using a history stack in the reducer.

### T1-09 Library REST API with Spring Boot and JPA

*Phase 2 · Spring Boot, JPA, REST · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The console library from project T1-01 needs to become a service that a web front end and a mobile app can both use. Build a REST API for books, members and loans backed by PostgreSQL, with validation, consistent errors and API documentation.

**Implementation guidelines**

- Layer the code: controller, service, repository; controllers never touch repositories directly.
- Use DTOs for requests and responses; never expose JPA entities in the API.
- Return RFC 7807 problem details from a @RestControllerAdvice for validation and not-found errors.
- Manage the schema with Flyway migrations, not ddl-auto.

**Tech stack.** Spring Boot 3, Spring Web, Spring Data JPA, Bean Validation, PostgreSQL, Flyway, springdoc-openapi, JUnit 5, Postman

**Step-by-step**

1. Generate the project with Spring Initializr and run PostgreSQL in Docker.
2. Write Flyway migrations for books, members and loans with foreign keys and indexes.
3. Create entities and repositories; add a derived query for overdue loans.
4. Implement services for issue and return inside @Transactional methods.
5. Expose endpoints: CRUD for books and members, POST /loans, POST /loans/{id}/return, GET /loans/overdue.
6. Add validation annotations and the global exception handler.
7. Add paging and sorting to list endpoints and document everything with springdoc.
8. Write a Postman collection that exercises every endpoint, including error cases.

**Deliverables.** Repository, migrations, Swagger UI screenshot and the Postman collection.

**Stretch goals.** Add optimistic locking with @Version and show what happens when two librarians issue the last copy at once.

### T1-10 Secure the API: JWT authentication and roles

*Phase 2 · Spring Security · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The library API is open to anyone. Add sign-up and login, issue JSON Web Tokens and restrict endpoints by role: students may borrow and view their own loans, librarians manage the catalogue and admins manage users.

**Implementation guidelines**

- Hash passwords with BCrypt; never log or return them.
- Configure a stateless SecurityFilterChain and validate tokens in one filter.
- Use method security (@PreAuthorize) for ownership rules such as "a student can only see their own loans".
- Keep the signing key in an environment variable and use short token lifetimes.

**Tech stack.** Spring Boot 3, Spring Security 6, BCrypt, JJWT or Spring OAuth2 Resource Server, JUnit 5, MockMvc

**Step-by-step**

1. Add User and Role tables with a migration and seed an admin account.
2. Implement /auth/register and /auth/login returning an access token.
3. Configure the filter chain: public auth endpoints, everything else authenticated.
4. Map roles to endpoints and add ownership checks with @PreAuthorize.
5. Return 401 and 403 as problem-details JSON.
6. Add a refresh-token endpoint with token rotation.
7. Write MockMvc tests for each role against each protected endpoint.

**Deliverables.** Repository, a role-permission matrix in the README and security tests.

**Stretch goals.** Add account lockout after 5 failed logins and an audit log of logins.

### T1-11 Product catalogue with search, paging and caching

*Phase 2 · Spring Boot, JPA, REST · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An online store's catalogue of 50,000 products is slow to browse and search. Build a catalogue service with filtered search, pagination and caching, and prove the speed-up with measurements.

**Implementation guidelines**

- Build dynamic filters with JPA Specifications instead of a query per combination.
- Add database indexes for the filter and sort columns and check them with EXPLAIN ANALYZE.
- Cache read-heavy lookups (categories, product details) and evict on update.

**Tech stack.** Spring Boot 3, Spring Data JPA (Specifications), PostgreSQL, Spring Cache with Caffeine or Redis, Testcontainers, JMeter or k6

**Step-by-step**

1. Seed 50,000 products across 30 categories with a data generator.
2. Implement GET /products with filters (category, price range, brand, in stock), sort and page.
3. Measure response times with a load-testing tool before any tuning.
4. Add indexes, re-measure and record the query plans.
5. Add caching for categories and product details with eviction on update.
6. Re-measure and present before and after numbers in a table.
7. Write integration tests with Testcontainers PostgreSQL for the filter combinations.

**Deliverables.** Repository, a performance report and tests.

**Stretch goals.** Add full-text search with PostgreSQL tsvector and ranking.

### T1-12 File attachments with Azure Blob Storage

*Phase 2 · Cloud Deployment Essentials (Azure) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A placement portal must store resumes and offer letters. Files should not sit on the application server. Build an attachment service that uploads files to Azure Blob Storage, stores metadata in the database and gives time-limited download links.

**Implementation guidelines**

- Check file type and size (PDF only, 2 MB maximum) before uploading.
- Keep containers private and hand out short-lived SAS URLs for downloads.
- Authenticate with DefaultAzureCredential so the same code works locally and with a managed identity in Azure.

**Tech stack.** Spring Boot 3, Azure Storage Blob SDK for Java, Azure Blob Storage, PostgreSQL, Azure CLI

**Step-by-step**

1. Create a storage account and a private container with the Azure CLI; set a budget alert on the subscription.
2. Add the SDK and a StorageService with upload, delete and generateDownloadUrl.
3. Implement POST /students/{id}/resume (multipart) that stores the blob and saves metadata.
4. Implement GET /students/{id}/resume returning a SAS URL valid for 10 minutes.
5. Name blobs with UUIDs so uploads never overwrite each other.
6. Test with Azurite (the local storage emulator) in integration tests.
7. Clean up: delete the resource group after the review.

**Deliverables.** Repository, CLI commands in the README and a demo of an expired link being refused.

**Stretch goals.** Add a lifecycle rule that moves files older than a year to the cool tier.

### T1-13 Order and inventory microservices

*Phase 2 · Spring Boot microservices intro · Advanced · 15–20 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A single application handling orders and stock has become hard to change. Split it into an order service and an inventory service that talk over HTTP, fronted by an API gateway, and make the system cope when one service is down.

**Implementation guidelines**

- Each service owns its data; no service reads another's database.
- Make the order flow explicit: reserve stock, then confirm the order; release the stock if confirmation fails.
- Use timeouts, retries and a circuit breaker on every remote call.
- Add a correlation id header and include it in every log line.

**Tech stack.** Spring Boot 3, Spring Cloud Gateway, RestClient or OpenFeign, Resilience4j, PostgreSQL (one database per service), Docker Compose

**Step-by-step**

1. Draw the context diagram and the order-placement sequence diagram.
2. Build the inventory service: GET /stock/{sku}, POST /reservations, DELETE /reservations/{id}.
3. Build the order service that calls inventory to reserve before saving the order.
4. Add the gateway with routes for both services.
5. Add Resilience4j timeouts, retry and a circuit breaker with a fallback response.
6. Run everything with Docker Compose, then stop inventory and show the fallback.
7. Write contract-style tests for the inventory endpoints used by orders.

**Deliverables.** Repository with both services, compose file, diagrams and a failure demo recording.

**Stretch goals.** Replace the synchronous call with an event on a message broker (RabbitMQ) and compare the two designs.

### T1-14 Test suite with Testcontainers and a coverage gate

*Phase 2 · Spring Boot testing · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A team's Spring Boot service breaks every few releases because tests run against H2, not the real database. Build a proper test pyramid for the library API, run it in CI and fail the build if coverage drops.

**Implementation guidelines**

- Unit-test services with Mockito; slice-test controllers and repositories; keep only a few full integration tests.
- Run repository and integration tests against real PostgreSQL in Testcontainers.
- Name tests by behaviour (shouldRejectLoanWhenLimitReached).

**Tech stack.** JUnit 5, Mockito, Spring Boot Test (@WebMvcTest, @DataJpaTest), Testcontainers (PostgreSQL), JaCoCo, GitHub Actions

**Step-by-step**

1. List the behaviours worth testing for each class.
2. Write service unit tests with mocked repositories.
3. Write @WebMvcTest tests for status codes, validation errors and JSON shape.
4. Write @DataJpaTest tests with Testcontainers for custom queries.
5. Write two end-to-end @SpringBootTest tests for the issue-and-return flow.
6. Add JaCoCo with a minimum of 70% line coverage on the service layer.
7. Run the suite in GitHub Actions and publish the coverage report as an artefact.

**Deliverables.** Repository, green CI run and the coverage report.

**Stretch goals.** Add mutation testing with PIT and fix the weakest tests it finds.

### T1-15 Deploy a full-stack app to Azure with CI/CD

*Phase 2 · Cloud Deployment Essentials (Azure) · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The React front end and Spring Boot API work on a laptop but nobody else can use them. Containerise the API, deploy it with a managed PostgreSQL database and a static front end on Azure, and automate deployment from GitHub.

**Implementation guidelines**

- Build a small image with a multi-stage Dockerfile and run as a non-root user.
- Pass configuration through environment variables and keep the database password in Key Vault.
- Sign GitHub Actions in to Azure with OpenID Connect; no long-lived credentials in repository secrets.
- Set a budget alert before creating anything and use the smallest tiers.

**Tech stack.** Docker, Azure Container Registry, Azure Container Apps (or App Service), Azure Database for PostgreSQL Flexible Server, Azure Static Web Apps, Key Vault, Application Insights, GitHub Actions with OpenID Connect

**Step-by-step**

1. Write the Dockerfile and test the image locally against a Postgres container.
2. Create the resource group, registry, database and Container Apps environment with the Azure CLI.
3. Push the image and deploy the API to Container Apps with ingress enabled.
4. Deploy the React build to Static Web Apps and point it at the API URL; configure CORS.
5. Connect Application Insights and add a /actuator/health probe.
6. Write a GitHub Actions workflow: test, build, push, deploy on every merge to main.
7. Make a change, merge it and show it live within minutes.
8. Record the costs from Cost Management and delete the resources after the review.

**Deliverables.** Live URLs, workflow file, an architecture diagram and a cost note.

**Stretch goals.** Add a staging environment and a manual approval before production.

### T1-16 AI-assisted feature delivery on an unfamiliar codebase

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** New joiners must add features to code they did not write. Take an existing open-source Spring Boot sample application (for example Spring PetClinic), use an AI coding agent to understand it, then add a feature with tests while keeping control of the quality of every change.

**Implementation guidelines**

- Ask the agent to explain the architecture first and verify its answer against the code.
- Work in small steps: one prompt, one reviewed diff, one commit.
- Never accept code you cannot explain; reject and re-prompt when the agent invents APIs.
- Keep an AI log of each prompt, what was accepted, what was changed and why.

**Tech stack.** Claude Code, Codex or Google Antigravity; Spring PetClinic or a trainer-provided codebase; JUnit 5; Git

**Step-by-step**

1. Clone the codebase, build it and run its tests before changing anything.
2. Ask the agent for a module map and a request-flow walkthrough; correct any errors you find.
3. Pick a feature (for example, visit reminders or vet availability search) and write acceptance criteria.
4. Ask the agent for a plan, review it and cut it into small tasks.
5. Implement task by task, reviewing each diff and running tests after every step.
6. Ask the agent to write tests, then add the edge cases it missed yourself.
7. Ask the agent to review the final pull request and decide which comments to act on.

**Deliverables.** A pull request, the AI log and a one-page reflection on where the agent helped and where it was wrong.

**Stretch goals.** Repeat the feature without the agent and compare time taken and defects found.

### T1-17 Order management and e-commerce platform

*Capstone · Java Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A regional retailer wants to sell online: customers browse and order, staff fulfil orders and manage stock, and managers see sales. Build the platform end to end with React and Spring Boot on PostgreSQL, deployed on Azure, with the reliability a real store needs.

**Implementation guidelines**

- Split work by feature (catalogue, cart and checkout, fulfilment, reporting), not by front end and back end.
- Make checkout transactional: reserve stock, create the order and take payment, and roll back cleanly on failure.
- Verify payment webhooks by signature, and make them idempotent so a repeated webhook does no harm.
- Agree the API contract in OpenAPI before building screens.

**Tech stack.** React, Spring Boot 3, Spring Security (JWT), PostgreSQL, Flyway, a payment gateway sandbox (for example Razorpay test mode), Docker, Azure Container Apps, Azure Static Web Apps, GitHub Actions

**Step-by-step**

1. Write user stories for customer, staff and manager; prioritise a minimum viable product.
2. Design the database (products, inventory, carts, orders, order items, payments) and the API contract.
3. Build the catalogue with search and filters, then the cart.
4. Build checkout with stock reservation and sandbox payment, including the webhook.
5. Build the staff screens for order status (packed, shipped, delivered) and stock updates.
6. Build the manager dashboard: sales by day, top products, low-stock alerts.
7. Add tests at each layer and a CI pipeline; deploy to Azure.
8. Run a demo day with a scripted purchase and a failed-payment scenario.

**Deliverables.** Live deployment, repository, API documentation, test report, architecture diagram and a 10-minute demo.

**Stretch goals.** Add order emails, coupons and an admin audit trail.

### T1-18 Campus placement portal

*Capstone · Java Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** LPU's placement process runs on spreadsheets and email. Build a portal where students keep profiles and resumes, recruiters post drives with eligibility criteria, students apply only to drives they qualify for, and the placement office tracks every stage to the offer.

**Implementation guidelines**

- Model eligibility as rules (minimum CGPA, branch, no active backlogs, year of passing) evaluated by the server, never only in the browser.
- Keep an audit history of every status change, recording who made it and when.
- Use role-based access for student, recruiter and placement officer.

**Tech stack.** React, Spring Boot 3, Spring Security with roles, PostgreSQL, Azure Blob Storage for resumes, Docker, Azure, GitHub Actions

**Step-by-step**

1. Map the placement process from drive announcement to offer acceptance.
2. Design the schema: students, companies, drives, eligibility rules, applications, rounds, offers.
3. Build student profiles with resume upload and a placement-status view.
4. Build drive creation for recruiters with the eligibility rules and the round structure.
5. Build application with server-side eligibility checks and clear rejection reasons.
6. Build round-by-round shortlisting and offer recording for officers, with CSV export.
7. Add a dashboard: offers by branch, by company and by CTC band.
8. Test, deploy to Azure and run a mock drive with seeded data.

**Deliverables.** Live demo, repository, a role-permission matrix, test report and presentation.

**Stretch goals.** Enforce a one-offer policy (a student with an offer cannot apply to lower-band drives); send interview-slot notifications.

### T1-19 Hospital appointment and billing system

*Capstone · Java Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A multi-speciality clinic double-books doctors and bills by hand. Build a system where patients book slots by doctor and speciality, doctors manage schedules and consultation notes, and the front desk produces itemised bills, with strict access to medical data.

**Implementation guidelines**

- Prevent double booking at the database level with a unique constraint on doctor and slot, not only in code.
- Limit medical notes to the treating doctor and the patient; log every access.
- Use synthetic patient data only.

**Tech stack.** React, Spring Boot 3, Spring Security, PostgreSQL, Docker, Azure, GitHub Actions

**Step-by-step**

1. Model doctors, schedules, slots, patients, appointments, notes, bills and bill items.
2. Build schedule management: working hours, slot length, leave days.
3. Build booking with slot search and the double-booking guard; test it with concurrent requests.
4. Build the doctor's view: today's appointments, notes and prescriptions.
5. Build billing: consultation, tests and medicines with taxes, and generate a PDF bill.
6. Add cancellations and rescheduling with rules (no cancellation within 2 hours).
7. Add role tests, deploy and demo a day's workflow.

**Deliverables.** Live demo, repository, data-privacy note, tests and presentation.

**Stretch goals.** Add a waiting-list that offers cancelled slots to the next patient automatically.

### T1-20 Group expense-sharing and settlement app

*Capstone · Java Full Stack · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Hostel groups, trip groups and project teams share costs every week. Build a multi-user web app where users create groups, add expenses with flexible splits, see balances and settle up with the fewest payments, with every change recorded.

**Implementation guidelines**

- Store amounts as integers in paise and test every split type for rounding.
- Keep an immutable ledger of expense events; balances are derived, never edited by hand.
- Authorise every request by group membership.

**Tech stack.** React, Spring Boot 3, Spring Security, PostgreSQL, WebSocket (STOMP) for live updates, Docker, Azure, GitHub Actions

**Step-by-step**

1. Write stories for groups, invitations, expenses, balances and settlement.
2. Design the ledger schema and the balance calculation.
3. Implement splits: equal, exact amounts, percentages and shares.
4. Implement the minimal settlement algorithm and test it on 50 random cases against a brute-force check.
5. Build the React screens for groups, expense entry, balances and activity history.
6. Push live updates to group members over WebSocket.
7. Deploy and run a user test with 5 classmates; fix the top 3 issues found.

**Deliverables.** Live app, repository, algorithm write-up, tests and demo.

**Stretch goals.** Add multi-currency expenses with stored exchange rates; add monthly email statements.

## T2 .NET Full Stack

Cloud: AWS (fixed) · 30 h.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T2-01 | Stock room inventory tracker (console) | Phase 1 · C# and .NET fundamentals | Foundation | 8–10 h |
| T2-02 | Payroll calculator with inheritance and polymorphism | Phase 1 · C# and .NET fundamentals | Foundation | 8–10 h |
| T2-03 | Sales report generator with LINQ | Phase 1 · C# and .NET fundamentals | Foundation | 6–8 h |
| T2-04 | Concurrent file downloader with async/await | Phase 1 · C# and .NET fundamentals | Intermediate | 10–12 h |
| T2-05 | Quiz app in TypeScript | Phase 1 · HTML, CSS, JavaScript and TypeScript | Foundation | 6–8 h |
| T2-06 | Task manager in Angular | Phase 1 · Angular | Foundation | 8–10 h |
| T2-07 | Product catalogue consuming a REST API in Angular | Phase 1 · Angular | Intermediate | 10–12 h |
| T2-08 | Student registration wizard with reactive forms | Phase 1 · Angular | Intermediate | 8–10 h |
| T2-09 | Library Web API with ASP.NET Core and EF Core | Phase 2 · ASP.NET Core, EF Core | Intermediate | 12–15 h |
| T2-10 | Identity and JWT authentication with roles | Phase 2 · Identity / JWT | Intermediate | 12–15 h |
| T2-11 | Bank transfers with EF Core transactions and concurrency | Phase 2 · ASP.NET Core, EF Core | Advanced | 12–15 h |
| T2-12 | Test suite with xUnit, Moq and integration tests | Phase 2 · Testing | Intermediate | 10–12 h |
| T2-13 | Background jobs, email notifications and S3 uploads | Phase 2 · ASP.NET Core and AWS | Intermediate | 12–15 h |
| T2-14 | Deploy to AWS Elastic Beanstalk with RDS and CI/CD | Phase 2 · Cloud Deployment Essentials on AWS | Advanced | 15–18 h |
| T2-15 | Containerise and run on ECS Fargate | Phase 2 · Cloud Deployment Essentials on AWS | Advanced | 12–15 h |
| T2-16 | AI-assisted modernisation of a legacy C# module | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 10–12 h |
| T2-17 | Insurance claims portal | Capstone · .NET Full Stack | Capstone | 50–60 h |
| T2-18 | Inventory and billing system with role-based access | Capstone · .NET Full Stack | Capstone | 50–60 h |
| T2-19 | Banking transactions dashboard with audit logs | Capstone · .NET Full Stack | Capstone | 50–60 h |
| T2-20 | Campus hostel management system | Capstone · .NET Full Stack | Capstone | 40–50 h |

### T2-01 Stock room inventory tracker (console)

*Phase 1 · C# and .NET fundamentals · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A college stores department keeps stock in a ledger and runs out of items without warning. Build a console app that records items, stock movements and reorder levels, and lists what needs reordering.

**Implementation guidelines**

- Model Item, StockMovement and Inventory as classes; use an enum for movement type (Receipt, Issue, Adjustment).
- Hide the stock level behind methods so it can only change through a recorded movement.
- Define an IInventoryRepository interface with an in-memory implementation.

**Tech stack.** .NET 8 SDK, C# 12, xUnit, Visual Studio or VS Code

**Step-by-step**

1. List the operations: add item, receive stock, issue stock, adjust, view stock, reorder report.
2. Create a solution with a class library (domain) and a console project (UI).
3. Implement movements so issuing more than available throws InsufficientStockException.
4. Implement the reorder report: items at or below their reorder level, sorted by shortfall.
5. Build a menu loop with input validation using int.TryParse and decimal.TryParse.
6. Write xUnit tests for receipts, issues, the exception and the report.
7. Add a movement history view for one item.

**Deliverables.** Solution on GitHub, passing tests and a README with a class diagram.

**Stretch goals.** Save to and load from JSON with System.Text.Json; add a low-stock warning on every issue.

### T2-02 Payroll calculator with inheritance and polymorphism

*Phase 1 · C# and .NET fundamentals · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** An organisation pays full-time staff a monthly salary, contractors by the hour and interns a fixed stipend, each with different deductions. Build a payroll calculator that produces payslips for all three using a clean object-oriented design.

**Implementation guidelines**

- Use an abstract Employee with an abstract CalculatePay method and three subclasses.
- Keep deductions (PF, professional tax, TDS slab) in separate classes behind an IDeduction interface.
- Use decimal for money and round once, at the end.

**Tech stack.** .NET 8, C# (abstract classes, interfaces, records), xUnit

**Step-by-step**

1. Write the pay and deduction rules as a table in the README before coding.
2. Implement Employee and the three subclasses with their pay rules.
3. Implement the deductions and apply them in order.
4. Produce a payslip record: gross, each deduction, net.
5. Read employees and monthly hours from a JSON file.
6. Write xUnit tests for each employee type and the slab boundaries.
7. Print a payroll summary: total cost by employee type.

**Deliverables.** Repository, tests, sample input and payslip output.

**Stretch goals.** Add a new employee type (part-time) without changing existing classes, and explain how the design allowed it.

### T2-03 Sales report generator with LINQ

*Phase 1 · C# and .NET fundamentals · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** A distributor exports a year of sales as CSV and wants monthly trends, top products, top regions and slow movers. Build a report generator that answers these questions with LINQ.

**Implementation guidelines**

- Parse rows into an immutable record and report rows that fail to parse.
- Write each report as one LINQ query using GroupBy, OrderByDescending, Take and Sum.
- Keep queries in a static ReportService with pure methods.

**Tech stack.** .NET 8, LINQ, records, CsvHelper (or a hand-written parser), xUnit

**Step-by-step**

1. Generate a synthetic CSV of 20,000 sales across 12 months, 50 products and 6 regions.
2. Parse it into a list of Sale records.
3. Implement monthly revenue and month-on-month growth.
4. Implement the top 10 products and the top region per month.
5. Implement slow movers: products with no sale in the last 60 days.
6. Format the output as aligned console tables.
7. Test each query with a small dataset whose answers you know.

**Deliverables.** Repository, sample data, tests and report output in the README.

**Stretch goals.** Export the reports to an Excel file with ClosedXML.

### T2-04 Concurrent file downloader with async/await

*Phase 1 · C# and .NET fundamentals · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A research group downloads hundreds of public datasets and wants them fetched in parallel, with progress, retries on failure and the ability to cancel. Build a console downloader that uses async/await correctly.

**Implementation guidelines**

- Use a single HttpClient (via IHttpClientFactory or a static instance), not one per request.
- Limit concurrency with SemaphoreSlim (for example 4 downloads at a time).
- Pass a CancellationToken through every async method and stop on Ctrl+C.

**Tech stack.** .NET 8, HttpClient, async/await, Task.WhenAll, SemaphoreSlim, CancellationToken, xUnit

**Step-by-step**

1. Read a list of URLs from a text file.
2. Download one file asynchronously and stream it to disk.
3. Run many downloads with Task.WhenAll and a concurrency limit.
4. Report progress per file and overall with IProgress<T>.
5. Retry failures up to 3 times with exponential back-off; log permanent failures.
6. Support cancellation and delete partial files when cancelled.
7. Test the retry logic with a fake HttpMessageHandler.

**Deliverables.** Repository, tests and a run log showing retries and a cancellation.

**Stretch goals.** Resume interrupted downloads with HTTP range requests.

### T2-05 Quiz app in TypeScript

*Phase 1 · HTML, CSS, JavaScript and TypeScript · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Faculty want a quick browser quiz for revision with timed questions and a score summary. Build it in TypeScript without a framework, so the type system catches mistakes before the browser does.

**Implementation guidelines**

- Define interfaces for Question, Answer and QuizResult and turn on strict mode.
- Keep quiz logic (scoring, timing, shuffling) in a module with no DOM code.
- Load questions from a JSON file and validate their shape at load time.

**Tech stack.** TypeScript (strict mode), Vite, HTML, CSS, Vitest

**Step-by-step**

1. Set up Vite with the TypeScript template and strict settings.
2. Define the types and write a question bank of 20 questions in JSON.
3. Implement the quiz engine: shuffle, next question, record answer, score.
4. Build the UI: question, options, a 30-second timer and a progress bar.
5. Show a result screen with score, time taken and the questions answered wrongly.
6. Test the engine with Vitest.
7. Deploy to GitHub Pages.

**Deliverables.** Live quiz, repository and tests.

**Stretch goals.** Support multiple-answer and fill-in-the-blank questions using a discriminated union type.

### T2-06 Task manager in Angular

*Phase 1 · Angular · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a task manager in Angular with lists, due dates, priorities and filters. The aim is to learn how a real Angular app is organised: components, services, routing and forms.

**Implementation guidelines**

- Hold state in a TaskService using signals; components read from it and never keep their own copies.
- Keep components small: TaskList, TaskItem, TaskForm, FilterBar.
- Use template-driven or reactive forms consistently and show validation messages.

**Tech stack.** Angular (latest LTS), Angular CLI, TypeScript, standalone components, signals, Angular Router, Jasmine/Karma or Jest

**Step-by-step**

1. Generate the app with the Angular CLI and set up routes for all tasks, today and completed.
2. Create the Task model and TaskService with add, update, toggle and delete.
3. Build the list and item components with @Input and @Output.
4. Build the task form with validation (title required, due date not in the past).
5. Add filters by priority and a search box using computed signals.
6. Persist to localStorage through the service.
7. Write unit tests for the service and one component.

**Deliverables.** Repository, live demo and a component diagram.

**Stretch goals.** Add drag-and-drop reordering with the Angular CDK.

### T2-07 Product catalogue consuming a REST API in Angular

*Phase 1 · Angular · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build an Angular storefront that consumes a REST API: list, filter and page products, show details and manage a cart. Handle loading, errors and authentication headers the way enterprise Angular apps do.

**Implementation guidelines**

- Put all HTTP calls in services that return Observables; components subscribe with the async pipe.
- Use an interceptor to attach a token and another to handle errors centrally.
- Use RxJS operators (debounceTime, switchMap, catchError) for search.

**Tech stack.** Angular, HttpClient, RxJS, HTTP interceptors, json-server or a public demo API (for example DummyJSON)

**Step-by-step**

1. Run json-server with a products file, or use the demo API.
2. Build ProductService with list (with query parameters), get by id and search.
3. Build the list page with paging and category filters bound to the URL query string.
4. Build the search box with debounceTime and switchMap.
5. Build the details page and the cart service with totals.
6. Add the auth and error interceptors and show a toast on errors.
7. Test the service with HttpTestingController.

**Deliverables.** Repository, demo and tests.

**Stretch goals.** Add route guards and lazy-loaded feature routes.

### T2-08 Student registration wizard with reactive forms

*Phase 1 · Angular · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Admissions forms are long, and students lose data when they make a mistake. Build a multi-step registration wizard with reactive forms, cross-field validation, a review step and protection against losing unsaved work.

**Implementation guidelines**

- Use one FormGroup per step, combined in a parent FormGroup.
- Write custom validators for the phone number, a date of birth giving age 16–30, and matching passwords.
- Use a CanDeactivate guard to warn before leaving with unsaved changes.

**Tech stack.** Angular reactive forms, custom validators, route guards, Angular Material (optional)

**Step-by-step**

1. Design four steps: personal, academic, contact, review.
2. Build each step's FormGroup with built-in and custom validators.
3. Add a FormArray for a variable list of previous qualifications.
4. Show errors only after a field is touched, with accessible messages.
5. Build the review step showing all values, with edit links back to each step.
6. Save the draft to localStorage on every change and restore it on reload.
7. Test the custom validators.

**Deliverables.** Repository, demo and validator tests.

**Stretch goals.** Add async validation that checks whether an email is already registered (against a mock API).

### T2-09 Library Web API with ASP.NET Core and EF Core

*Phase 2 · ASP.NET Core, EF Core · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a REST API for a library (books, members and loans) on ASP.NET Core and EF Core with migrations, validation, consistent error responses and OpenAPI documentation, ready for an Angular front end.

**Implementation guidelines**

- Use controllers or minimal APIs consistently; keep logic in services, not endpoints.
- Use DTOs and map them explicitly; never return EF entities.
- Return ProblemDetails for errors through exception-handling middleware.
- Manage the schema with EF Core migrations.

**Tech stack.** ASP.NET Core 8 Web API, Entity Framework Core 8, SQL Server or PostgreSQL in Docker, FluentValidation, Swagger, Postman

**Step-by-step**

1. Create the solution with API, Application and Infrastructure projects.
2. Define entities and the DbContext with relationships and indexes.
3. Create and apply the initial migration against a Docker database.
4. Implement CRUD for books and members, and issue and return for loans in a transaction.
5. Add FluentValidation and the global exception handler.
6. Add paging, filtering and sorting on list endpoints.
7. Document with Swagger and build a Postman collection with error cases.

**Deliverables.** Repository, migrations, Swagger screenshot and the Postman collection.

**Stretch goals.** Add a concurrency token (rowversion) and show how a conflict is reported.

### T2-10 Identity and JWT authentication with roles

*Phase 2 · Identity / JWT · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The library API must know who is calling. Add registration and login with ASP.NET Core Identity, issue JWTs with refresh tokens, and enforce role-based and resource-based authorisation.

**Implementation guidelines**

- Let Identity handle password hashing and lockout; do not write your own.
- Use policies ("CanManageCatalogue", "IsLoanOwner") instead of scattering role names.
- Keep the signing key out of appsettings.json in source control; use user-secrets locally and Secrets Manager in AWS.

**Tech stack.** ASP.NET Core Identity, JWT bearer authentication, authorisation policies, xUnit, WebApplicationFactory

**Step-by-step**

1. Add Identity with EF Core stores and a migration.
2. Implement register, login and refresh endpoints returning access and refresh tokens.
3. Configure JWT bearer validation (issuer, audience, lifetime, key).
4. Define roles (Student, Librarian, Admin) and seed an admin.
5. Add policies and a resource-based handler for loan ownership.
6. Revoke refresh tokens on logout and rotate them on use.
7. Write integration tests for each role and endpoint with WebApplicationFactory.

**Deliverables.** Repository, permission matrix and tests.

**Stretch goals.** Add two-factor authentication with an authenticator app.

### T2-11 Bank transfers with EF Core transactions and concurrency

*Phase 2 · ASP.NET Core, EF Core · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** In a banking demo, two simultaneous transfers from the same account can overdraw it. Build a transfer API that is correct under concurrency, records an audit trail and can be retried safely.

**Implementation guidelines**

- Wrap a transfer (debit, credit, ledger entries) in one database transaction.
- Use optimistic concurrency (rowversion) on accounts and retry on conflict, or pessimistic locking; justify the choice.
- Require an Idempotency-Key header so a retried request does not transfer twice.

**Tech stack.** ASP.NET Core 8, EF Core 8, SQL Server or PostgreSQL, xUnit, a load tool (k6 or NBomber)

**Step-by-step**

1. Model Account, LedgerEntry and Transfer with a balance that cannot go negative.
2. Implement POST /transfers with validation and a transaction.
3. Add the concurrency token and a retry policy for conflicts.
4. Implement idempotency keys stored with the transfer result.
5. Write an audit log entry for every attempt, successful or not.
6. Fire 200 concurrent transfers from one account and prove the balance stays correct.
7. Write tests for insufficient funds, a duplicate key and a conflict.

**Deliverables.** Repository, a concurrency test report and a design note on the locking choice.

**Stretch goals.** Add a daily statement endpoint that reconciles ledger entries against balances.

### T2-12 Test suite with xUnit, Moq and integration tests

*Phase 2 · Testing · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Bring the library API to a professional testing standard: unit tests for services, integration tests that run the real HTTP pipeline against a real database, and a CI gate on coverage.

**Implementation guidelines**

- Mock only what crosses a boundary (repositories, clocks, external APIs).
- Use Testcontainers for integration tests so they match production behaviour.
- Inject a clock (TimeProvider) so date-dependent rules can be tested.

**Tech stack.** xUnit, Moq, FluentAssertions, WebApplicationFactory, Testcontainers for .NET, coverlet, GitHub Actions

**Step-by-step**

1. List the behaviours to test per service and endpoint.
2. Write service unit tests with Moq and FluentAssertions.
3. Create a custom WebApplicationFactory that starts a database container.
4. Write integration tests for the main flows and error responses.
5. Test time-based rules (overdue fines) with a fake TimeProvider.
6. Collect coverage with coverlet and fail CI below 70% on the service layer.
7. Run everything in GitHub Actions.

**Deliverables.** Repository, CI run and coverage report.

**Stretch goals.** Add Stryker.NET mutation testing and strengthen the weakest tests.

### T2-13 Background jobs, email notifications and S3 uploads

*Phase 2 · ASP.NET Core and AWS · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The library needs nightly overdue reminders and members want to upload ID proofs. Add a background worker that sends reminder emails and an upload endpoint that stores files in Amazon S3 with presigned download links.

**Implementation guidelines**

- Keep the job idempotent: record which reminders were sent so a restart does not send them twice.
- Validate uploads (type and size) and keep the bucket private with presigned URLs.
- Use the default AWS credential chain; never put keys in code.

**Tech stack.** ASP.NET Core BackgroundService, AWS SDK for .NET (S3), Amazon S3, an email sandbox (for example Mailtrap or Amazon SES sandbox), xUnit

**Step-by-step**

1. Create a private S3 bucket with encryption and block public access on; set an AWS budget alert first.
2. Implement an IFileStore with an S3 version and a local version for tests.
3. Add POST /members/{id}/documents and GET returning a presigned URL valid for 10 minutes.
4. Implement a BackgroundService that runs nightly, finds overdue loans and queues reminders.
5. Send emails through the sandbox provider and record each reminder.
6. Make the schedule configurable and log each run.
7. Test the job logic with a fake clock and fake email sender.

**Deliverables.** Repository, demo of an upload, a presigned link and a reminder email.

**Stretch goals.** Move reminders to an SQS queue processed by a separate worker.

### T2-14 Deploy to AWS Elastic Beanstalk with RDS and CI/CD

*Phase 2 · Cloud Deployment Essentials on AWS · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Put the library API and its Angular front end on AWS so others can use it, with a managed database, secrets out of the code and automatic deployment from GitHub.

**Implementation guidelines**

- Use the smallest instance classes, set a budget alert and tag every resource with the project name.
- Put RDS in a private subnet that only the Beanstalk security group can reach.
- Read the connection string from Secrets Manager or environment properties, never from appsettings in the repository.
- Use OpenID Connect for GitHub Actions instead of access keys.

**Tech stack.** AWS Elastic Beanstalk (.NET on Linux), Amazon RDS (SQL Server Express or PostgreSQL), Amazon S3 for the Angular build, AWS Secrets Manager, CloudWatch, GitHub Actions with OpenID Connect

**Step-by-step**

1. Create the RDS instance and security groups.
2. Create the Elastic Beanstalk application and environment for the API.
3. Apply EF Core migrations from a controlled step, not on application start.
4. Publish the API from the CLI once, then check health and logs in CloudWatch.
5. Host the Angular build in an S3 static website (or behind CloudFront) and set CORS on the API.
6. Write the GitHub Actions workflow: test, publish, deploy on merge to main.
7. Make a change and show it deployed end to end.
8. Record costs and delete the environment after the review.

**Deliverables.** Live URLs, workflow file, architecture diagram and cost note.

**Stretch goals.** Use a rolling deployment policy and show zero-downtime updates.

### T2-15 Containerise and run on ECS Fargate

*Phase 2 · Cloud Deployment Essentials on AWS · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The team wants the same artefact to run on a laptop and in the cloud. Containerise the API, push it to Amazon ECR and run it on ECS Fargate behind a load balancer, with logs and health checks.

**Implementation guidelines**

- Use the official .NET multi-stage images and run as a non-root user.
- Expose a /health endpoint and use it for load-balancer health checks.
- Give the task an IAM role with only the permissions it needs.

**Tech stack.** Docker, Amazon ECR, Amazon ECS (Fargate), Application Load Balancer, CloudWatch Logs, AWS CLI

**Step-by-step**

1. Write the Dockerfile and test the container locally with Docker Compose and a database.
2. Create the ECR repository and push the image tagged with the Git commit.
3. Create the ECS cluster, task definition (CPU, memory, environment, secrets) and service.
4. Put an Application Load Balancer in front with a health check.
5. Send container logs to CloudWatch and find a request in them.
6. Deploy a new image version and watch the rolling update.
7. Delete the service, load balancer and repository after the review.

**Deliverables.** Repository, task definition, screenshots of the running service and a teardown checklist.

**Stretch goals.** Add auto scaling on CPU and test it with a load tool.

### T2-16 AI-assisted modernisation of a legacy C# module

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Many .NET jobs involve old code: long methods, no tests, outdated patterns. Take a trainer-provided legacy C# module, use an AI coding agent to characterise it with tests, then refactor it safely to modern .NET, logging every AI contribution.

**Implementation guidelines**

- Write characterisation tests before any refactoring so behaviour cannot change silently.
- Refactor in small, separately committed steps and run the tests after each.
- Check every API the agent suggests against Microsoft documentation.
- Keep an AI log of prompts, accepted and rejected suggestions, and the reasons.

**Tech stack.** Claude Code, Codex or Google Antigravity; .NET 8; xUnit; a trainer-provided legacy module

**Step-by-step**

1. Build and run the legacy code; note its smells (long methods, duplication, static state).
2. Ask the agent to explain each class; correct anything it gets wrong.
3. Have the agent propose characterisation tests; review them and add missing cases.
4. Plan the refactoring: extract methods, introduce interfaces, inject dependencies.
5. Apply each step with the agent, review the diff, run the tests, commit.
6. Upgrade to modern C# features (records, pattern matching, nullable reference types) where they help.
7. Write a before-and-after comparison: complexity, lines of code, test coverage.

**Deliverables.** Pull request, tests, AI log and a reflection.

**Stretch goals.** Ask the agent to find a bug in the original code and prove it with a failing test.

### T2-17 Insurance claims portal

*Capstone · .NET Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An insurer handles motor claims by email and phone, and customers cannot see progress. Build a portal where policyholders file claims with photos, surveyors assess them, claims officers approve or reject within authority limits, and everyone sees the status.

**Implementation guidelines**

- Model the claim as a state machine (Filed, Under survey, Assessed, Approved, Rejected, Settled) with allowed transitions enforced by the server.
- Enforce authority limits: officers approve up to ₹1 lakh, managers above.
- Store documents in S3 with presigned access; keep an audit trail of every decision.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, SQL Server (RDS), Identity with JWT, Amazon S3, AWS Elastic Beanstalk or ECS, GitHub Actions

**Step-by-step**

1. Write stories for policyholder, surveyor, claims officer and manager.
2. Design the schema: policies, claims, documents, assessments, decisions, audit.
3. Build claim filing with policy validation and document upload.
4. Build the surveyor's assessment screen with estimate line items.
5. Build the approval workflow with authority limits and rejection reasons.
6. Build the status timeline for policyholders and a dashboard for managers.
7. Test the state machine thoroughly; deploy to AWS with CI/CD.
8. Demo a full claim, a rejection and an escalation.

**Deliverables.** Live demo, repository, state diagram, tests and presentation.

**Stretch goals.** Add simple fraud flags (claim within 30 days of the policy start, repeated claims).

### T2-18 Inventory and billing system with role-based access

*Capstone · .NET Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A chain of three stores manages stock in separate spreadsheets and bills by hand. Build a system with central inventory per store, transfers between stores, GST-compliant billing and role-based access for cashier, store manager and owner.

**Implementation guidelines**

- Record every stock change as a movement (purchase, sale, transfer, adjustment); never edit stock directly.
- Calculate GST per line (CGST and SGST, or IGST for interstate) and store tax amounts on the invoice.
- Make billing transactional so stock and invoice always agree.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, SQL Server or PostgreSQL on RDS, Identity, AWS, GitHub Actions

**Step-by-step**

1. Map the processes: purchase, sale, return, transfer, stock count.
2. Design the schema with stores, products, movements, invoices, invoice lines and users.
3. Build product and purchase entry with barcode search.
4. Build the billing screen with GST, discounts and a printable invoice.
5. Build transfers between stores with in-transit status.
6. Build reports: stock by store, sales by day, GST summary for filing.
7. Test billing maths and role permissions; deploy to AWS.

**Deliverables.** Live demo, repository, test report and presentation.

**Stretch goals.** Add low-stock alerts and suggested purchase orders.

### T2-19 Banking transactions dashboard with audit logs

*Capstone · .NET Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A cooperative bank's branch staff need one screen for customer accounts, transactions and alerts, and auditors need proof of who did what. Build a dashboard with account operations, transaction search, suspicious-activity flags and a tamper-evident audit log.

**Implementation guidelines**

- Make the audit log append-only and chain each entry to the previous one with a hash so tampering is detectable.
- Never delete a transaction; reverse it with a new entry.
- Mask account numbers in the UI except for authorised roles.

**Tech stack.** Angular with charts (ng2-charts or ngx-charts), ASP.NET Core 8, EF Core, SQL Server or PostgreSQL, Identity, AWS (ECS or Elastic Beanstalk, RDS, CloudWatch), GitHub Actions

**Step-by-step**

1. Define roles: teller, branch manager, auditor.
2. Build account opening and deposit, withdrawal and transfer operations with limits.
3. Build transaction search with filters and export.
4. Implement flags: large cash transactions, many transfers in an hour, dormant-account activity.
5. Implement the hash-chained audit log and a verification endpoint.
6. Build the dashboard: daily volumes, flagged items and branch totals.
7. Test the rules and the audit chain; deploy with CI/CD and monitoring.

**Deliverables.** Live demo, repository, audit-chain explanation and presentation.

**Stretch goals.** Add maker-checker approval for transactions above a threshold.

### T2-20 Campus hostel management system

*Capstone · .NET Full Stack · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Hostel offices allocate rooms on paper, track fees in spreadsheets and lose complaints. Build a system for room allocation by preference and rules, fee tracking, complaint tickets with escalation and a warden dashboard.

**Implementation guidelines**

- Encode allocation rules (year, gender block, capacity, preferences) in a testable service.
- Give complaints an SLA by category and escalate automatically when it is breached.
- Keep the student, warden and admin roles separate.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, PostgreSQL, Identity, Amazon S3 for complaint photos, AWS, GitHub Actions

**Step-by-step**

1. Model hostels, blocks, rooms, beds, students, allocations, fees and complaints.
2. Build the allocation run with preferences and rules; test it with 500 synthetic students.
3. Build fee schedules, payments and a dues report.
4. Build complaint filing with photos, assignment and status updates.
5. Add SLA timers and escalation with a background job.
6. Build the warden dashboard: occupancy, dues and open complaints.
7. Deploy to AWS and demo an allocation run and an escalation.

**Deliverables.** Live demo, repository, tests and presentation.

**Stretch goals.** Add room-swap requests that both students must accept.

## T3 JavaScript Full Stack (MERN + TypeScript)

Cloud: Azure (default) · 30 h.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T3-01 | Typing speed trainer | Phase 1 · JavaScript and TypeScript | Foundation | 6–8 h |
| T3-02 | Weather dashboard with async/await | Phase 1 · JavaScript and TypeScript | Foundation | 6–8 h |
| T3-03 | Typed validation library in TypeScript | Phase 1 · JavaScript and TypeScript | Intermediate | 10–12 h |
| T3-04 | Accessible responsive landing page | Phase 1 · HTML and CSS | Foundation | 6–8 h |
| T3-05 | Recipe finder in React | Phase 1 · React | Foundation | 8–10 h |
| T3-06 | Budget planner with Redux Toolkit and charts | Phase 1 · React | Intermediate | 10–12 h |
| T3-07 | Dynamic form builder | Phase 1 · React | Intermediate | 10–12 h |
| T3-08 | Accessible UI component library | Phase 1 · React | Intermediate | 10–12 h |
| T3-09 | Notes REST API with Express and MongoDB | Phase 2 · Node.js and Express | Intermediate | 12–15 h |
| T3-10 | Authentication service with JWT and refresh tokens | Phase 2 · Node.js and Express | Intermediate | 12–15 h |
| T3-11 | E-commerce data layer with PostgreSQL and Prisma | Phase 2 · MongoDB and PostgreSQL | Intermediate | 12–15 h |
| T3-12 | Real-time chat with Socket.IO | Phase 2 · Node.js and Express | Intermediate | 12–15 h |
| T3-13 | Testing pyramid: Vitest, Supertest and Playwright | Phase 2 · Testing | Intermediate | 10–12 h |
| T3-14 | Image uploads with Azure Blob Storage and Azure Functions | Phase 2 · Cloud Deployment Essentials (Azure) | Intermediate | 12–15 h |
| T3-15 | Deploy a MERN app to Azure with CI/CD | Phase 2 · Cloud Deployment Essentials (Azure) | Advanced | 15–18 h |
| T3-16 | AI-assisted feature work on an open-source JavaScript app | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 10–12 h |
| T3-17 | Real-time collaboration task board | Capstone · JavaScript Full Stack | Capstone | 50–60 h |
| T3-18 | Marketplace with payments sandbox and admin dashboard | Capstone · JavaScript Full Stack | Capstone | 50–60 h |
| T3-19 | Event booking platform with seat locking | Capstone · JavaScript Full Stack | Capstone | 50–60 h |
| T3-20 | Learning management system | Capstone · JavaScript Full Stack | Capstone | 40–50 h |

### T3-01 Typing speed trainer

*Phase 1 · JavaScript and TypeScript · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Typing speed matters in coding tests and interviews. Build a browser typing trainer that shows a passage, highlights correct and wrong characters as the user types, and reports words per minute, accuracy and the most-missed keys.

**Implementation guidelines**

- Keep the scoring logic (WPM, accuracy, missed keys) in a pure module and test it.
- Handle keyboard events carefully: backspace, paste blocked, focus loss pauses the timer.
- Render character spans from state; do not patch the DOM ad hoc.

**Tech stack.** HTML, CSS, JavaScript (ES modules), localStorage, Vitest

**Step-by-step**

1. Prepare 20 passages of different difficulty in a JSON file.
2. Build the layout: passage, input area, timer and stats panel.
3. Track each keystroke against the expected character and colour the spans.
4. Start the timer on the first key; stop it at the end of the passage or after 60 seconds.
5. Compute WPM (characters ÷ 5 per minute) and accuracy; list the top 5 missed keys.
6. Save best scores in localStorage and show a history chart.
7. Test the scoring module with Vitest.

**Deliverables.** Live demo, repository and tests.

**Stretch goals.** Add a code-typing mode with JavaScript snippets.

### T3-02 Weather dashboard with async/await

*Phase 1 · JavaScript and TypeScript · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a weather dashboard that searches cities, shows current conditions and a 7-day forecast, remembers recent searches and copes with slow or failing networks, using only browser APIs.

**Implementation guidelines**

- Wrap fetch in a helper that checks response.ok, times out with AbortController and throws meaningful errors.
- Show loading, error and empty states explicitly.
- Cache responses for 10 minutes to avoid repeated calls.

**Tech stack.** HTML, CSS, JavaScript, fetch with async/await, Open-Meteo (free, no key) geocoding and forecast APIs, Geolocation API

**Step-by-step**

1. Build the search box and call the geocoding API to resolve a city name.
2. Fetch current weather and the 7-day forecast for the chosen coordinates.
3. Render forecast cards with icons mapped from weather codes.
4. Add a "use my location" button with the Geolocation API and permission handling.
5. Store the last 5 searches and show them as quick links.
6. Add a timeout and retry button for network errors.
7. Make it responsive and deploy.

**Deliverables.** Live demo and repository.

**Stretch goals.** Add an hourly temperature chart with a canvas library such as Chart.js.

### T3-03 Typed validation library in TypeScript

*Phase 1 · JavaScript and TypeScript · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Every form and API needs input validation. Build a small, fully typed validation library (in the spirit of zod) where a schema both validates data at run time and gives its TypeScript type at compile time.

**Implementation guidelines**

- Design the API first: string().min(3), number().int(), object({...}), array(...), optional().
- Use generics and type inference so Infer<typeof schema> gives the right type.
- Return errors with a path (for example user.address.pin) and a message.

**Tech stack.** TypeScript (strict), generics, conditional types, Vitest, npm packaging

**Step-by-step**

1. Write example usage in the README before coding.
2. Implement primitive schemas with their checks.
3. Implement object and array schemas that validate nested data and collect all errors.
4. Implement optional and nullable modifiers.
5. Implement the Infer type helper and check it with type-level tests.
6. Write Vitest tests for valid data, invalid data and nested error paths.
7. Build and publish the package locally with npm pack and use it in a demo.

**Deliverables.** Repository, tests and a demo project.

**Stretch goals.** Add transforms (trim, toLowerCase) and custom refinements.

### T3-04 Accessible responsive landing page

*Phase 1 · HTML and CSS · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** A college club needs a landing page for its fest that looks good on every screen and works for people using screen readers and keyboards. Build it from a provided design brief and verify accessibility with tools, not guesswork.

**Implementation guidelines**

- Use semantic landmarks and a logical heading order.
- Meet WCAG AA colour contrast and visible focus styles.
- Use fluid typography with clamp() and only a few breakpoints.

**Tech stack.** HTML5, CSS3 (Grid, Flexbox, custom properties, clamp()), Lighthouse, axe DevTools, a screen reader (NVDA or VoiceOver)

**Step-by-step**

1. Turn the brief into a wireframe: hero, schedule, speakers, venue map, register.
2. Build the HTML with landmarks, alt text and labelled form controls.
3. Style mobile first with CSS Grid for the schedule and speakers.
4. Add a skip-to-content link and test the whole page with the keyboard only.
5. Run axe and Lighthouse and fix every issue.
6. Test with a screen reader and note what you changed.
7. Deploy and test on two real phones.

**Deliverables.** Live page, repository and an accessibility checklist with before and after scores.

**Stretch goals.** Add a reduced-motion version of the animations with prefers-reduced-motion.

### T3-05 Recipe finder in React

*Phase 1 · React · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a React app that finds recipes by ingredient, shows details with steps and lets users save favourites and build a shopping list. Use routing and custom hooks the way production apps do.

**Implementation guidelines**

- Wrap data fetching in custom hooks that return data, loading and error.
- Type API responses with TypeScript interfaces.
- Keep favourites and the shopping list in context with a reducer.

**Tech stack.** React with Vite and TypeScript, React Router, a free recipe API (for example TheMealDB), Vitest, React Testing Library

**Step-by-step**

1. Set up routes: search, recipe details, favourites, shopping list.
2. Build ingredient search with debounced input.
3. Build recipe cards and the details page with ingredients and steps.
4. Add favourites with persistence in localStorage.
5. Generate a shopping list from selected recipes, merging duplicate ingredients.
6. Add loading skeletons and error states.
7. Write component tests for search and favourites.

**Deliverables.** Live demo, repository and tests.

**Stretch goals.** Add a meal planner for a week with drag and drop.

### T3-06 Budget planner with Redux Toolkit and charts

*Phase 1 · React · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Students want to plan a monthly budget, track spending against it and see where money goes. Build a budget planner with Redux Toolkit for state, charts for insight and CSV import of bank statements.

**Implementation guidelines**

- Model state with slices (budgets, transactions, settings) and derive totals with memoised selectors.
- Normalise transactions by id.
- Validate imported CSV rows and show the rejected ones.

**Tech stack.** React, TypeScript, Redux Toolkit, RTK Query (optional), Recharts, Papa Parse, Vitest

**Step-by-step**

1. Design the state and write the slices with reducers and actions.
2. Build budget setup per category.
3. Build transaction entry and the list with filters.
4. Import a CSV statement, map its columns and categorise rows by keyword rules.
5. Build charts: budget versus actual by category, and a daily spending trend.
6. Persist the store and add a monthly rollover.
7. Test reducers and selectors.

**Deliverables.** Live demo, repository and tests.

**Stretch goals.** Add alerts when a category reaches 80% of its budget.

### T3-07 Dynamic form builder

*Phase 1 · React · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Teams keep building one-off forms for surveys and registrations. Build a form builder where a user designs a form from field types, sets validation rules, previews it and exports a JSON definition that renders the same form anywhere.

**Implementation guidelines**

- Define the form as a JSON schema (fields, types, rules) and render from it.
- Generate validation from the same schema so the rules are stated only once.
- Keep builder state and preview state separate.

**Tech stack.** React, TypeScript, React Hook Form, zod, dnd-kit

**Step-by-step**

1. Define TypeScript types for field definitions (text, number, select, checkbox, date).
2. Build the palette and canvas; add, reorder and delete fields with drag and drop.
3. Build a property panel to edit labels, required flags and rules.
4. Render a live preview from the schema with React Hook Form.
5. Generate a zod schema from the definition for validation.
6. Export and import the JSON definition.
7. Test the schema-to-validation conversion.

**Deliverables.** Live demo, repository, example form definitions and tests.

**Stretch goals.** Add conditional fields (show B only if A is "Yes").

### T3-08 Accessible UI component library

*Phase 1 · React · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Design systems are central to front-end teams. Build a small React component library (Button, Modal, Tabs, Toast, Dropdown) that is accessible, themeable and tested, and document it so other developers can use it.

**Implementation guidelines**

- Follow the WAI-ARIA authoring practices for each component (focus trap in Modal, arrow keys in Tabs).
- Theme with CSS custom properties.
- Test behaviour as a user would: by role and label, not by class name.

**Tech stack.** React, TypeScript, CSS modules or Tailwind, Storybook, Vitest, React Testing Library, axe

**Step-by-step**

1. Set up the library project with Storybook.
2. Build Button with variants, sizes and a loading state.
3. Build Modal with a focus trap, Escape to close and return of focus.
4. Build Tabs with keyboard navigation and correct ARIA roles.
5. Build Toast with a queue and a live region for screen readers.
6. Write a Storybook story per state and run axe checks.
7. Write behaviour tests for each component.

**Deliverables.** Repository, published Storybook and tests.

**Stretch goals.** Publish to npm under a scoped test name and use it in another project.

### T3-09 Notes REST API with Express and MongoDB

*Phase 2 · Node.js and Express · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build the back end for a notes app: users' notes with tags, search and pinning, exposed as a clean REST API with validation, error handling, logging and documentation.

**Implementation guidelines**

- Structure by layers: routes, controllers, services, models.
- Validate every request body and query with zod middleware.
- Use one error-handling middleware that returns consistent JSON errors.

**Tech stack.** Node.js LTS, Express, TypeScript, MongoDB with Mongoose, zod, pino, Swagger (OpenAPI), Docker Compose

**Step-by-step**

1. Set up the project with TypeScript, ESLint and a Docker Compose MongoDB.
2. Define the Note model with indexes on owner, tags and a text index.
3. Implement CRUD endpoints with pagination and sorting.
4. Implement search (text index) and tag filters.
5. Add validation middleware and the error handler.
6. Add structured logging with request ids.
7. Document the API with OpenAPI and test it with Postman.

**Deliverables.** Repository, OpenAPI file and Postman collection.

**Stretch goals.** Add soft delete with a trash folder and restore.

### T3-10 Authentication service with JWT and refresh tokens

*Phase 2 · Node.js and Express · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Add secure authentication to the notes API: sign-up, login, refresh tokens in HTTP-only cookies, password reset and rate limiting, following the OWASP authentication guidance.

**Implementation guidelines**

- Hash passwords with bcrypt (cost 12) or argon2.
- Keep access tokens short-lived (15 minutes) and refresh tokens in HTTP-only, Secure, SameSite cookies, rotated on use.
- Rate-limit login and reset endpoints and return generic error messages.

**Tech stack.** Express, bcrypt or argon2, jsonwebtoken, cookie-parser, express-rate-limit, helmet, MongoDB or PostgreSQL

**Step-by-step**

1. Implement sign-up with password rules and hashing.
2. Implement login returning an access token and setting the refresh cookie.
3. Implement refresh with rotation and reuse detection.
4. Implement logout that revokes the refresh token.
5. Implement password reset with a single-use, expiring token.
6. Add helmet, CORS rules and rate limiting.
7. Write tests for each flow, including a reused refresh token.

**Deliverables.** Repository, a sequence diagram of the token flow and tests.

**Stretch goals.** Add sign-in with Google using OAuth 2.0 and PKCE.

### T3-11 E-commerce data layer with PostgreSQL and Prisma

*Phase 2 · MongoDB and PostgreSQL · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Some data needs relational guarantees. Model an e-commerce back end in PostgreSQL with Prisma (products, variants, carts, orders and payments) and implement checkout as a transaction that cannot oversell.

**Implementation guidelines**

- Design the schema with proper relations, unique constraints and indexes.
- Run checkout in a Prisma interactive transaction with a conditional stock update.
- Explain in the README when you would choose MongoDB instead, and why.

**Tech stack.** PostgreSQL, Prisma ORM and migrations, Express, TypeScript, Vitest

**Step-by-step**

1. Design the ER diagram and write the Prisma schema.
2. Create migrations and a seed script with 1,000 products.
3. Implement product listing with filters and cursor pagination.
4. Implement the cart endpoints.
5. Implement checkout: verify stock, decrement it with a conditional update, create the order, all in one transaction.
6. Fire concurrent checkouts for the last unit and prove only one succeeds.
7. Write integration tests against a test database.

**Deliverables.** Repository, ER diagram, concurrency test output and tests.

**Stretch goals.** Add an order-history report with raw SQL and window functions.

### T3-12 Real-time chat with Socket.IO

*Phase 2 · Node.js and Express · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a chat app with rooms, typing indicators, online presence, message history and read receipts, with a server that authenticates socket connections and stores messages.

**Implementation guidelines**

- Authenticate the socket handshake with the JWT and reject unauthenticated sockets.
- Persist messages before broadcasting and acknowledge to the sender.
- Paginate history so long rooms load quickly.

**Tech stack.** Node.js, Express, Socket.IO, React, MongoDB, JWT

**Step-by-step**

1. Set up the Express server with Socket.IO and JWT handshake checks.
2. Implement join and leave room events and presence lists.
3. Implement message send with persistence and acknowledgement.
4. Implement typing indicators with throttling.
5. Implement history loading with cursor pagination.
6. Build the React client with reconnection handling.
7. Test socket events with a Socket.IO client in Vitest.

**Deliverables.** Repository, demo video with two browsers and tests.

**Stretch goals.** Scale to two server instances with the Socket.IO Redis adapter.

### T3-13 Testing pyramid: Vitest, Supertest and Playwright

*Phase 2 · Testing · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Bring a MERN app (for example the notes app) to production testing standards: unit tests for logic, API tests for every endpoint, end-to-end browser tests for the main journeys, all running in CI.

**Implementation guidelines**

- Test the API through HTTP with Supertest against an isolated database.
- Keep end-to-end tests few and focused on critical journeys.
- Use test ids or accessible roles in Playwright, not brittle CSS selectors.

**Tech stack.** Vitest, Supertest, mongodb-memory-server or Testcontainers, Playwright, GitHub Actions

**Step-by-step**

1. List the critical journeys: sign-up, create note, search, delete.
2. Write unit tests for services and utilities.
3. Write Supertest API tests for success and error cases.
4. Write Playwright tests for the journeys with fixtures for logged-in users.
5. Capture traces and screenshots on failure.
6. Run all suites in GitHub Actions with a matrix for two Node versions.
7. Add a coverage threshold for the service layer.

**Deliverables.** Repository, CI run, coverage report and a Playwright trace from a deliberately failing test.

**Stretch goals.** Add visual regression checks for two pages.

### T3-14 Image uploads with Azure Blob Storage and Azure Functions

*Phase 2 · Cloud Deployment Essentials (Azure) · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A marketplace lets sellers upload product photos that must be resized into thumbnails. Build uploads that go straight from the browser to Azure Blob Storage with a SAS token, and an Azure Function that makes thumbnails when a file arrives.

**Implementation guidelines**

- Issue short-lived, write-only SAS tokens for one blob from the API; never expose the account key.
- Validate type and size on the server before issuing the token, and check again in the function.
- Make the function idempotent so a retry does not create duplicates.

**Tech stack.** Azure Blob Storage, Azure Functions (Node.js, blob trigger), sharp, Express, React, Azure CLI

**Step-by-step**

1. Create the storage account and containers (uploads, thumbnails); set a budget alert.
2. Add an API endpoint that returns a SAS URL for a new blob name.
3. Upload from React directly to the SAS URL with a progress bar.
4. Write a blob-triggered function that creates 200 px and 800 px versions with sharp.
5. Record thumbnail URLs against the product in the database.
6. Test locally with Azurite and the Functions Core Tools.
7. Deploy the function and delete resources after the review.

**Deliverables.** Repository, a demo of upload and thumbnails, and an architecture diagram.

**Stretch goals.** Add a blocklist check that rejects images with EXIF location data unless the seller opts in.

### T3-15 Deploy a MERN app to Azure with CI/CD

*Phase 2 · Cloud Deployment Essentials (Azure) · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Ship the notes app (or your own) to Azure: a containerised API, the React front end on a static host, a managed database, secrets in Key Vault, monitoring, and deployment on every merge.

**Implementation guidelines**

- Use a multi-stage Dockerfile and a non-root user.
- Read secrets from Key Vault through a managed identity.
- Use OpenID Connect from GitHub Actions; no stored Azure credentials.

**Tech stack.** Docker, Azure Container Registry, Azure Container Apps or App Service, Azure Static Web Apps, MongoDB Atlas or Azure Cosmos DB for MongoDB, Key Vault, Application Insights, GitHub Actions with OpenID Connect

**Step-by-step**

1. Containerise the API and test locally with Docker Compose.
2. Create the registry, database and Container Apps environment.
3. Deploy the API and set environment variables and secrets.
4. Deploy the React app to Static Web Apps with the API URL and CORS.
5. Add Application Insights and a health probe.
6. Write the CI/CD workflow: lint, test, build, push, deploy.
7. Show a change going live; record costs and clean up.

**Deliverables.** Live URLs, workflow file, architecture diagram and cost note.

**Stretch goals.** Add preview environments for pull requests with Static Web Apps.

### T3-16 AI-assisted feature work on an open-source JavaScript app

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Contribute a feature to an unfamiliar JavaScript codebase (a trainer-chosen open-source app or the batch's shared project) using an AI coding agent, while keeping every change understood, tested and reviewed.

**Implementation guidelines**

- Make the agent explain the architecture first, then check its answer against the code.
- One small task per prompt, one reviewed diff per commit.
- Run tests after every change; never commit code you cannot explain.
- Keep an AI log: prompt, outcome, edits, verification.

**Tech stack.** Claude Code, Codex or Google Antigravity; Git; the project's own test tools

**Step-by-step**

1. Set up the project and run its tests.
2. Ask the agent for a module map and data-flow walkthrough; correct its mistakes.
3. Choose an issue and write acceptance criteria.
4. Ask for an implementation plan; revise it.
5. Implement step by step with reviews and tests.
6. Have the agent draft tests; add the edge cases it missed.
7. Open a pull request with a clear description and respond to review.

**Deliverables.** Pull request, AI log and a one-page reflection.

**Stretch goals.** Ask the agent to find a performance issue, then measure before and after.

### T3-17 Real-time collaboration task board

*Capstone · JavaScript Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Student project teams need a shared board where changes appear instantly for everyone. Build a multi-user task board with workspaces, live updates, comments, mentions and activity history, deployed on Azure.

**Implementation guidelines**

- Make the server the source of truth; clients apply optimistic updates and reconcile with the server's answer.
- Handle conflicts when two users move the same card (last write wins with a version check, or reject and refresh).
- Authorise every socket event by workspace membership.

**Tech stack.** React, TypeScript, Redux Toolkit, Node.js, Express, Socket.IO, PostgreSQL with Prisma or MongoDB, Azure, GitHub Actions, Playwright

**Step-by-step**

1. Write stories and agree the data model and event protocol.
2. Build workspaces, boards, lists and cards with the REST API.
3. Add Socket.IO rooms per board with live create, move and edit events.
4. Add comments with @mentions and notifications.
5. Add an activity log and undo for the last action.
6. Test concurrency with two browsers in Playwright.
7. Deploy to Azure with CI/CD and monitoring.

**Deliverables.** Live demo, repository, protocol document, tests and presentation.

**Stretch goals.** Add offline support that syncs queued changes on reconnect.

### T3-18 Marketplace with payments sandbox and admin dashboard

*Capstone · JavaScript Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Build a campus marketplace where students list items, buyers search and pay through a payment gateway in test mode, sellers manage orders, and admins moderate listings and see platform metrics.

**Implementation guidelines**

- Create orders on the server and verify payment webhooks by signature; never trust the client for amounts.
- Make webhook handling idempotent.
- Moderate listings before they go live, and allow users to report listings.

**Tech stack.** React, TypeScript, Node.js, Express, PostgreSQL with Prisma, a payment gateway sandbox (for example Razorpay or Stripe test mode), Azure Blob Storage, Azure, GitHub Actions

**Step-by-step**

1. Write stories for buyer, seller and admin.
2. Build listings with photos, categories and search.
3. Build the cart and checkout with server-created orders.
4. Integrate the gateway in test mode with webhook verification.
5. Build seller order management and buyer order history.
6. Build the admin dashboard: moderation queue, reports, revenue charts.
7. Test the payment flows (success, failure, duplicate webhook); deploy.

**Deliverables.** Live demo, repository, payment sequence diagram, tests and presentation.

**Stretch goals.** Add seller ratings and a dispute flow.

### T3-19 Event booking platform with seat locking

*Capstone · JavaScript Full Stack · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** When popular campus events open for booking, hundreds of students try to grab seats at once. Build a booking platform with a seat map, temporary seat holds during checkout, and guarantees that no seat is ever sold twice.

**Implementation guidelines**

- Hold seats for 5 minutes with Redis keys that expire; confirm with a database transaction and a unique constraint.
- Push seat-status changes to all viewers in real time.
- Load-test the booking path before demo day.

**Tech stack.** React, TypeScript, Node.js, Express, PostgreSQL, Redis, Socket.IO, Azure, GitHub Actions, k6

**Step-by-step**

1. Model venues, seat maps, events, holds and bookings.
2. Build event listing and an interactive seat map.
3. Implement holds in Redis with expiry and release on timeout.
4. Implement confirmation with the database guarantee.
5. Broadcast seat changes with Socket.IO.
6. Generate QR-code tickets and a check-in scanner page.
7. Load-test 500 concurrent users with k6 and fix bottlenecks; deploy.

**Deliverables.** Live demo, repository, load-test report and presentation.

**Stretch goals.** Add a waiting room that admits users in batches during peaks.

### T3-20 Learning management system

*Capstone · JavaScript Full Stack · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Faculty need a simple way to publish courses with lessons and quizzes and see how students progress. Build an LMS with course authoring, enrolment, auto-graded quizzes, progress tracking and an instructor dashboard.

**Implementation guidelines**

- Grade quizzes on the server; never send answers to the client before submission.
- Track progress per lesson and compute course completion on the server.
- Separate instructor and student roles at the API layer.

**Tech stack.** React, TypeScript, Node.js, Express, PostgreSQL with Prisma, Azure Blob Storage for files, Azure, GitHub Actions

**Step-by-step**

1. Write stories for instructor and student.
2. Build course and lesson authoring with rich text and attachments.
3. Build enrolment and the student course view.
4. Build quizzes with question banks, randomisation and time limits.
5. Build progress tracking and completion certificates as PDFs.
6. Build the instructor dashboard: completion rates and hardest questions.
7. Test grading and access rules; deploy.

**Deliverables.** Live demo, repository, tests and presentation.

**Stretch goals.** Add a discussion forum per lesson.

## T4 Software Testing & SDET with AI

Cloud: Azure (default) · 15 h.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T4-01 | Test data generator and validator utility | Phase 1 · Java for testers | Foundation | 8–10 h |
| T4-02 | Test design for login and checkout | Phase 1 · Testing fundamentals and agile | Foundation | 8–10 h |
| T4-03 | Exploratory testing and defect reporting | Phase 1 · Testing fundamentals and agile | Foundation | 6–8 h |
| T4-04 | First Selenium WebDriver suite | Phase 1 · Selenium and Playwright web automation | Foundation | 8–10 h |
| T4-05 | Page Object Model framework with TestNG | Phase 1 · Selenium and Playwright web automation | Intermediate | 10–12 h |
| T4-06 | Playwright suite with tracing and cross-browser runs | Phase 1 · Selenium and Playwright web automation | Intermediate | 8–10 h |
| T4-07 | Data-driven tests from Excel and CSV | Phase 1 · Java for testers | Intermediate | 8–10 h |
| T4-08 | Unit testing a Java library with JUnit 5 and Mockito | Phase 1 · Java for testers | Intermediate | 8–10 h |
| T4-09 | Hybrid automation framework with Allure reporting | Phase 2 · Framework design | Advanced | 15–18 h |
| T4-10 | BDD scenarios with Cucumber for a banking app | Phase 2 · Framework design | Intermediate | 12–15 h |
| T4-11 | REST API automation with RestAssured | Phase 2 · API testing | Intermediate | 12–15 h |
| T4-12 | Postman and Newman collections in CI | Phase 2 · API testing | Foundation | 8–10 h |
| T4-13 | Service virtualisation and contract testing with WireMock | Phase 2 · API testing | Advanced | 12–15 h |
| T4-14 | Performance testing with JMeter | Phase 2 · Performance and mobile basics | Intermediate | 12–15 h |
| T4-15 | CI/CD test pipeline with a cloud test environment | Phase 2 · CI/CD and cloud test environments | Advanced | 15–18 h |
| T4-16 | AI-assisted test generation and maintenance | Phase 2 · AI-Assisted Engineering: AI test generation and maintenance | Intermediate | 10–12 h |
| T4-17 | End-to-end automation framework for an e-commerce app | Capstone · SDET | Capstone | 50–60 h |
| T4-18 | API-first test suite with contract tests and a load-test report | Capstone · SDET | Capstone | 50–60 h |
| T4-19 | BDD test automation for a banking demo app | Capstone · SDET | Capstone | 50–60 h |
| T4-20 | Cross-platform regression suite: web, mobile and accessibility | Capstone · SDET | Capstone | 40–50 h |

### T4-01 Test data generator and validator utility

*Phase 1 · Java for testers · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Testers spend hours creating realistic test data by hand. Build a Java utility that generates valid and deliberately invalid records (names, emails, Indian phone numbers, PAN, PIN codes, dates) and validates existing data files against the same rules.

**Implementation guidelines**

- Define each field type as a class implementing a Generator and a Validator interface.
- Generate invalid data on purpose (boundary and format errors) and label each record with why it is invalid.
- Use a seed so the same data can be generated again.

**Tech stack.** Java 21, Maven, JUnit 5, java.util.regex, Datafaker (optional)

**Step-by-step**

1. List field rules: email format, 10-digit mobile starting 6–9, PAN pattern, 6-digit PIN, age 18–60.
2. Implement generators for valid values per field.
3. Implement mutators that break one rule at a time for invalid values.
4. Implement validators with regular expressions and range checks.
5. Write CSV and JSON output with a column for expected validity.
6. Write JUnit tests that every generated valid value passes and every invalid one fails.
7. Add a command-line interface: field list, count, seed, output format.

**Deliverables.** Repository, tests and sample data files.

**Stretch goals.** Add a schema file (JSON) so new record types need no code change.

### T4-02 Test design for login and checkout

*Phase 1 · Testing fundamentals and agile · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Before automation comes good test design. For the login and checkout flows of a demo shop, derive test cases with formal techniques, prioritise them by risk and trace each one to a requirement.

**Implementation guidelines**

- Apply equivalence partitioning, boundary value analysis, decision tables and state transitions, and name the technique on each case.
- Write cases that a new tester could run without asking questions: preconditions, steps, data, expected result.
- Rank by risk (impact × likelihood) so the most important cases run first.

**Tech stack.** A demo e-commerce site (for example the Sauce Labs demo or a trainer-hosted app), Jira or a spreadsheet test-management template, draw.io

**Step-by-step**

1. Write the requirements as numbered user stories with acceptance criteria.
2. Partition the inputs (username, password, quantity, coupon codes) and find boundaries.
3. Build a decision table for checkout rules (coupon, minimum order, stock).
4. Draw a state-transition diagram for the order (cart, address, payment, confirmed, failed).
5. Write 40 test cases from these models.
6. Build a traceability matrix from requirements to test cases.
7. Run the top 15 by risk and record results.

**Deliverables.** Test plan, test cases, traceability matrix and execution report.

**Stretch goals.** Use pairwise testing (PICT) to reduce the browser, payment and coupon combinations.

### T4-03 Exploratory testing and defect reporting

*Phase 1 · Testing fundamentals and agile · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Scripted tests miss many bugs. Run time-boxed exploratory sessions on a deliberately buggy demo app, log defects that developers can reproduce at once, and manage them through a Jira workflow.

**Implementation guidelines**

- Use charters ("Explore checkout with invalid coupons to find pricing errors") and time-box sessions to 45 minutes.
- Write bug reports with title, environment, steps, expected, actual, severity, priority and evidence.
- Separate severity (impact) from priority (urgency) and justify both.

**Tech stack.** A buggy practice app (trainer-provided or a public practice site), Jira Software (free plan), browser DevTools, a screen recorder

**Step-by-step**

1. Set up a Jira project with a bug workflow (Open, In progress, Fixed, Retest, Closed, Reopened).
2. Write 4 session charters covering different risk areas.
3. Run each session, taking notes in a session sheet.
4. Log every defect with screenshots, console errors and network evidence from DevTools.
5. Triage the defects with the trainer acting as product owner.
6. Retest fixes (or simulated fixes) and close or reopen.
7. Write a session report: coverage, defects found and areas still risky.

**Deliverables.** Jira project export, session sheets and the summary report.

**Stretch goals.** Write a bug-advocacy note for the most serious defect, explaining its business impact.

### T4-04 First Selenium WebDriver suite

*Phase 1 · Selenium and Playwright web automation · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Automate the smoke tests of a demo e-commerce site with Selenium WebDriver in Java: login, search, add to cart and checkout, using robust locators and proper waits.

**Implementation guidelines**

- Prefer stable locators: id, name, data-test attributes, then CSS; avoid absolute XPath.
- Use explicit waits (WebDriverWait with ExpectedConditions); never Thread.sleep.
- Make each test independent: it sets up and cleans up its own state.

**Tech stack.** Java, Selenium 4, TestNG or JUnit 5, Maven, Chrome and Firefox

**Step-by-step**

1. Set up the Maven project with Selenium and the test framework.
2. Write a login test with valid and invalid credentials.
3. Write search and add-to-cart tests with assertions on cart contents.
4. Write a checkout test through to order confirmation.
5. Add screenshots on failure with a listener.
6. Run the suite on Chrome and Firefox.
7. Document locator choices for each page.

**Deliverables.** Repository, test run report and failure screenshots.

**Stretch goals.** Run headless in GitHub Actions.

### T4-05 Page Object Model framework with TestNG

*Phase 1 · Selenium and Playwright web automation · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** The first Selenium suite duplicates locators in every test, so one UI change breaks many tests. Restructure it into a Page Object Model framework with configuration, data providers, groups and parallel runs.

**Implementation guidelines**

- One class per page or component; tests call page methods, never driver calls.
- Page methods return the next page object to make flows readable.
- Use a thread-safe driver factory (ThreadLocal) for parallel execution.

**Tech stack.** Java, Selenium 4, TestNG, Maven, Owner or properties files for configuration, ExtentReports or Allure

**Step-by-step**

1. Create the packages: pages, components, tests, utils, config.
2. Write a DriverFactory for browser choice and ThreadLocal drivers.
3. Convert each page into a page object with private locators and public actions.
4. Rewrite the tests using page objects and TestNG data providers.
5. Add groups (smoke, regression) and a testng.xml for each.
6. Run in parallel with 3 threads and fix any shared-state problems.
7. Generate an HTML report.

**Deliverables.** Repository, framework diagram and reports from smoke and regression runs.

**Stretch goals.** Add retry of failed tests with an IRetryAnalyzer, and report flaky tests separately.

### T4-06 Playwright suite with tracing and cross-browser runs

*Phase 1 · Selenium and Playwright web automation · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Many teams are moving from Selenium to Playwright. Automate the same demo-shop journeys in Playwright, use its auto-waiting, fixtures and tracing, run across Chromium, Firefox and WebKit, and compare the experience with Selenium.

**Implementation guidelines**

- Use role- and label-based locators (getByRole, getByLabel).
- Use fixtures for a logged-in state (storageState) instead of logging in through the UI every time.
- Turn on traces for retries only, so runs stay fast.

**Tech stack.** Playwright Test (TypeScript) or Playwright for Java, VS Code, Playwright Trace Viewer

**Step-by-step**

1. Install Playwright and configure three browser projects.
2. Write login, search, cart and checkout tests.
3. Save an authenticated storage state in a global setup.
4. Add network interception to test an out-of-stock API response.
5. Run across all three browsers and fix browser-specific failures.
6. Open a trace of a failing test and diagnose it.
7. Write a comparison of Playwright and Selenium for this suite.

**Deliverables.** Repository, HTML report, a trace file and the comparison note.

**Stretch goals.** Add visual comparisons for the product page.

### T4-07 Data-driven tests from Excel and CSV

*Phase 1 · Java for testers · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Business analysts keep test data in Excel and want to add cases without touching code. Build a data-driven layer that reads test data from Excel and CSV and feeds it to the automation suite.

**Implementation guidelines**

- Keep one sheet per test with headers matching parameter names.
- Skip rows marked "N" in a Run column, and report which rows ran.
- Fail clearly when a sheet or column is missing.

**Tech stack.** Java, Apache POI, OpenCSV, TestNG data providers, Selenium or Playwright for Java

**Step-by-step**

1. Design the Excel layout with a test id, a Run flag, inputs and expected results.
2. Write an ExcelReader with Apache POI that returns rows as maps.
3. Write a CSV reader with the same interface.
4. Connect both to TestNG data providers.
5. Convert the login and registration tests to data-driven tests with 20 rows each.
6. Write results back to a copy of the sheet (Pass or Fail, with a message).
7. Test the readers with sample files.

**Deliverables.** Repository, sample workbooks and a results workbook.

**Stretch goals.** Support environment-specific sheets (QA, staging) chosen by configuration.

### T4-08 Unit testing a Java library with JUnit 5 and Mockito

*Phase 1 · Java for testers · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** SDETs are expected to write unit tests, not only UI tests. Take a small trainer-provided Java library (for example a pricing and discount engine) and test it thoroughly with JUnit 5 and Mockito, measuring coverage.

**Implementation guidelines**

- Use parameterised tests for rules with many input combinations.
- Mock external dependencies (tax service, clock), never the class under test.
- Aim for meaningful coverage of branches, not a number for its own sake.

**Tech stack.** Java, JUnit 5 (parameterised tests), Mockito, AssertJ, JaCoCo

**Step-by-step**

1. Read the library and list its rules and branches.
2. Write tests for normal cases, then boundaries, then invalid inputs.
3. Use @ParameterizedTest with CSV sources for discount tiers.
4. Mock the tax service and verify the interactions.
5. Measure coverage with JaCoCo and find untested branches.
6. Write tests for those branches and report any bugs found.
7. Present the coverage before and after.

**Deliverables.** Repository, tests, coverage report and a bug list.

**Stretch goals.** Run PIT mutation testing and improve the tests that let mutants survive.

### T4-09 Hybrid automation framework with Allure reporting

*Phase 2 · Framework design · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Combine the page objects, data-driven layer and configuration into one maintainable hybrid framework that new tests can be added to quickly, with rich reports that managers and developers can read.

**Implementation guidelines**

- Keep the framework layers separate: core (driver, config, waits), pages, data, tests, reporting.
- Add Allure steps, attachments (screenshots, logs) and links to Jira issues.
- Make the environment and browser configurable from the command line.

**Tech stack.** Java, Selenium 4, TestNG, Maven, Apache POI, Allure, Log4j2, Docker (Selenium Grid)

**Step-by-step**

1. Design the framework architecture and folder structure.
2. Build the core: driver factory, configuration loader, wait utilities, logging.
3. Integrate the page objects and data readers.
4. Add Allure annotations, steps and failure attachments.
5. Run on a Dockerised Selenium Grid with 2 browsers in parallel.
6. Write a contributor guide: how to add a page and a test.
7. Run the full regression and publish the Allure report.

**Deliverables.** Repository, framework diagram, contributor guide and Allure report.

**Stretch goals.** Add a keyword-driven layer so simple tests can be written in a spreadsheet.

### T4-10 BDD scenarios with Cucumber for a banking app

*Phase 2 · Framework design · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** In a banking team, business analysts want to read and approve tests. Write Gherkin scenarios for account login, fund transfer and beneficiary management on a demo bank app, and automate them with Cucumber.

**Implementation guidelines**

- Write scenarios in business language without UI details ("When she transfers ₹500 to Savings").
- Use Scenario Outlines with Examples for data variations.
- Share state between steps with dependency injection (PicoContainer), not static fields.

**Tech stack.** Java, Cucumber JVM, Selenium or Playwright for Java, JUnit Platform, a demo bank app (for example ParaBank)

**Step-by-step**

1. Write feature files with the trainer acting as business analyst and agree them.
2. Generate step definitions and connect them to page objects.
3. Add hooks for setup, teardown and screenshots.
4. Use tags (@smoke, @regression) and run subsets.
5. Use Scenario Outlines for transfer limits and invalid accounts.
6. Produce Cucumber HTML reports.
7. Review the feature files with a non-technical reader and improve them.

**Deliverables.** Repository, feature files, reports and the review notes.

**Stretch goals.** Generate living documentation from the features.

### T4-11 REST API automation with RestAssured

*Phase 2 · API testing · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Most defects are cheaper to catch at the API layer. Build an API test suite for a public demo API (for example Restful-Booker) covering CRUD operations, authentication, schema validation, negative cases and chained requests.

**Implementation guidelines**

- Build requests from specification objects and model payloads as POJOs.
- Validate status, headers, body fields and JSON schema for every response.
- Make tests independent: create the data a test needs and clean up after it.

**Tech stack.** Java, RestAssured, TestNG or JUnit 5, Jackson, JSON Schema Validator, Allure

**Step-by-step**

1. Read the API documentation and list endpoints and rules.
2. Set up base specifications for the URL, headers and logging.
3. Write CRUD tests with POJOs for request and response bodies.
4. Implement token authentication and test unauthorised access.
5. Add JSON schema validation for each response type.
6. Write negative tests: missing fields, wrong types, invalid ids.
7. Chain requests (create, then read, update, delete) and report with Allure.

**Deliverables.** Repository, schemas, Allure report and an API coverage table.

**Stretch goals.** Add response-time assertions and a report of the slowest endpoints.

### T4-12 Postman and Newman collections in CI

*Phase 2 · API testing · Foundation · 8–10 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Developers and manual testers use Postman every day. Build a well-organised Postman collection with environments, variables, pre-request scripts and tests, and run it automatically with Newman in CI.

**Implementation guidelines**

- Use environments (local, QA) and collection variables instead of hard-coded URLs and tokens.
- Write tests in each request's Tests tab with pm.expect.
- Order requests into folders by flow and chain them with variables.

**Tech stack.** Postman, Newman, newman-reporter-htmlextra, GitHub Actions

**Step-by-step**

1. Create the collection and folders for each resource.
2. Add environments and a pre-request script that fetches a token.
3. Write tests for status, body and response time.
4. Add a data file (CSV) for data-driven runs with the Collection Runner.
5. Export and run with Newman locally.
6. Add a GitHub Actions workflow that runs Newman and publishes the HTML report.
7. Break an endpoint deliberately and show the failing run.

**Deliverables.** Exported collection and environments, workflow file and reports.

**Stretch goals.** Add mock servers in Postman for an endpoint that is not ready yet.

### T4-13 Service virtualisation and contract testing with WireMock

*Phase 2 · API testing · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The checkout service depends on a payment API that is slow, costs money and is often down in test. Use WireMock to simulate it, including failures, and add consumer contract tests so the simulation stays true to the real API.

**Implementation guidelines**

- Stub happy paths, error codes, timeouts and malformed responses.
- Use request matching on body and headers, and verify calls were made.
- Keep stubs in JSON files that are version-controlled.

**Tech stack.** Java, WireMock, RestAssured, JUnit 5, Pact JVM (introduction)

**Step-by-step**

1. Build a small checkout service (or use a trainer-provided one) that calls a payment API.
2. Start WireMock in tests and stub the payment API.
3. Test success, decline, 500 errors and a 5-second delay.
4. Verify the service retries and times out as specified.
5. Record real traffic once (if a sandbox exists) and turn it into stubs.
6. Write a Pact consumer test and publish the contract file.
7. Explain how the provider team would verify the contract.

**Deliverables.** Repository, stub files, contract file and a test report.

**Stretch goals.** Use WireMock's stateful scenarios to simulate a payment that succeeds on retry.

### T4-14 Performance testing with JMeter

*Phase 2 · Performance and mobile basics · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Before a sale, an online store must know how many users it can handle. Design and run load, stress and spike tests on a demo application with JMeter, analyse the results and recommend fixes.

**Implementation guidelines**

- Never load-test a site you do not own or have permission to test; use the local demo app.
- Model realistic user journeys with think times and correlation of dynamic values.
- Run JMeter in non-GUI mode for real tests.

**Tech stack.** Apache JMeter, a demo app run locally in Docker, the JMeter HTML dashboard report, Excel or Python for analysis

**Step-by-step**

1. Agree performance goals (for example 95% of requests under 800 ms at 200 users).
2. Record the browse-and-checkout journey and parameterise it with CSV data.
3. Correlate session tokens with extractors.
4. Run a baseline at 10 users, then a load test, a stress test and a spike test.
5. Generate the HTML dashboard and find the bottleneck (CPU, database, slow endpoint).
6. Apply a fix (for example an index or cache) and re-test.
7. Write a report with charts, findings and recommendations.

**Deliverables.** JMeter test plan, raw results, dashboards and the report.

**Stretch goals.** Repeat one test with k6 and compare the tools.

### T4-15 CI/CD test pipeline with a cloud test environment

*Phase 2 · CI/CD and cloud test environments · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Tests that only run on a laptop protect nobody. Build a pipeline that deploys the application under test to a temporary Azure environment, runs the UI and API suites in parallel against it, publishes reports and tears the environment down.

**Implementation guidelines**

- Run the fast suites (unit, API) first and stop the pipeline early if they fail.
- Create the test environment from scripts so it is identical every run, and always tear it down.
- Publish reports as artefacts and post a summary on the pull request.

**Tech stack.** GitHub Actions, Docker, Azure Container Apps or App Service, Selenium Grid or Playwright in containers, Allure, Azure CLI with OpenID Connect

**Step-by-step**

1. Containerise the demo application.
2. Write scripts to create and delete the Azure test environment.
3. Build the workflow: build, unit tests, deploy to Azure, API tests, UI tests in parallel.
4. Run UI tests in a matrix (browser × shard).
5. Collect Allure results from all jobs into one report.
6. Add a teardown job that always runs.
7. Show a failing pull request blocked by the pipeline.

**Deliverables.** Workflow files, scripts, an Allure report and a pipeline diagram.

**Stretch goals.** Add a nightly scheduled full regression with a trend history.

### T4-16 AI-assisted test generation and maintenance

*Phase 2 · AI-Assisted Engineering: AI test generation and maintenance · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** AI tools can draft test cases and automation code quickly, but they also produce wrong assertions and brittle locators. Use an AI coding agent to generate tests from user stories, fix broken locators after a UI change, and measure how much of its output was usable.

**Implementation guidelines**

- Give the agent the framework's conventions (page objects, naming) as context before asking for code.
- Review every generated assertion against the requirement; reject guesses.
- Keep an AI log and count accepted, edited and rejected outputs.

**Tech stack.** Claude Code, Codex or Google Antigravity; the project's Playwright or Selenium framework; Jira user stories

**Step-by-step**

1. Give the agent 5 user stories and ask for test cases with techniques named; review them.
2. Ask the agent to automate 10 of them in the framework's style.
3. Run them and fix failures, recording which were the agent's errors.
4. Change the demo app's UI (rename ids, move elements) to break tests.
5. Ask the agent to diagnose and repair the failures from traces and logs.
6. Compare the time taken with manual repair on 3 tests.
7. Write findings: where AI helped, where it misled and the rules you would set for a team.

**Deliverables.** Generated tests (reviewed), AI log with acceptance rates and a findings report.

**Stretch goals.** Build a prompt template library for the team's common test tasks.

### T4-17 End-to-end automation framework for an e-commerce app

*Capstone · SDET · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A product company wants one automation framework that covers its e-commerce app at the UI and API layers, runs in CI on every change and gives reliable, readable results. Build it and prove it on a realistic regression suite.

**Implementation guidelines**

- Agree the framework architecture and coding standards before writing tests.
- Use the API to set up test data quickly, and the UI only for the behaviour under test.
- Track flaky tests and fix their root causes; do not hide them with retries.

**Tech stack.** Java or TypeScript, Playwright or Selenium 4, RestAssured or Playwright API testing, TestNG or JUnit 5, Allure, Docker, GitHub Actions, Azure test environment

**Step-by-step**

1. Analyse the app and write a risk-based test strategy.
2. Build the framework core, page objects and API clients.
3. Write 60 or more tests across smoke and regression, UI and API.
4. Add data management: factories, API-based setup and clean-up.
5. Build the CI pipeline with parallel runs and Allure reporting.
6. Measure flakiness over 10 runs and fix the causes.
7. Present the strategy, framework, coverage and results.

**Deliverables.** Repository, strategy document, CI runs, flakiness report and presentation.

**Stretch goals.** Add accessibility checks with axe to key pages.

### T4-18 API-first test suite with contract tests and a load-test report

*Capstone · SDET · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A team building microservices wants confidence at the API layer: functional tests, contract tests between services and performance evidence before release. Deliver all three for a small microservice system.

**Implementation guidelines**

- Start from the OpenAPI specifications; generate clients where possible.
- Run contract tests in each service's pipeline.
- Set performance goals before testing and report against them.

**Tech stack.** RestAssured or Postman/Newman, Pact, WireMock, JMeter or k6, Docker Compose, GitHub Actions

**Step-by-step**

1. Run the system locally with Docker Compose (trainer-provided or the batch's own).
2. Write functional API tests for every endpoint, positive and negative.
3. Write consumer contracts and provider verification.
4. Virtualise external dependencies with WireMock.
5. Write load and stress tests for the two busiest endpoints.
6. Put everything in CI with quality gates.
7. Present results with recommendations.

**Deliverables.** Repository, contracts, reports and presentation.

**Stretch goals.** Add security checks for the OWASP API Top 10 basics (broken authorisation, excessive data).

### T4-19 BDD test automation for a banking demo app

*Capstone · SDET · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A bank's regulators require traceable tests for every business rule. Build a BDD suite for a demo banking app covering accounts, transfers, bill payments and statements, readable by business analysts and traceable to requirements.

**Implementation guidelines**

- Run three amigos sessions (business, developer, tester) to write each feature.
- Tag each scenario with its requirement id for traceability.
- Mix UI and API steps: set up through the API, verify in the UI.

**Tech stack.** Cucumber JVM, Selenium or Playwright for Java, RestAssured, Allure, Jira, GitHub Actions

**Step-by-step**

1. Write the requirements and acceptance criteria with the trainer as product owner.
2. Write the features in Gherkin and review them in three amigos sessions.
3. Implement the step definitions over page objects and API clients.
4. Generate a traceability report from tags to requirements.
5. Run in CI with reports published.
6. Track defects in Jira with links to failing scenarios.
7. Present to a business audience.

**Deliverables.** Repository, features, traceability report and presentation.

**Stretch goals.** Add database checks for transaction integrity.

### T4-20 Cross-platform regression suite: web, mobile and accessibility

*Capstone · SDET · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Customers use a service on desktop browsers and an Android app. Build one regression suite that covers the web app with Playwright, the Android app with Appium on an emulator, and accessibility checks, with combined reporting.

**Implementation guidelines**

- Share test data and business-level steps across web and mobile; keep platform locators separate.
- Run mobile tests on an emulator; real devices are optional.
- Treat accessibility failures as defects with severity.

**Tech stack.** Playwright, Appium 2 with UiAutomator2, Android emulator, axe-core, Allure, GitHub Actions

**Step-by-step**

1. Choose a demo app with both web and Android versions (trainer-provided).
2. Build the web suite for the main journeys.
3. Set up Appium and an emulator; automate the same journeys on Android.
4. Add axe checks to the web journeys.
5. Combine results in one Allure report.
6. Run the web suite in CI and the mobile suite on a schedule.
7. Present coverage by platform and the defects found.

**Deliverables.** Repository, combined report, defect list and presentation.

**Stretch goals.** Add visual regression on the web pages.

## T5 Data Analytics & Engineering

Cloud: Engineer lane: Azure (default) · 10 h · analyst lane: none.

> Projects 1–6 are shared Phase 1 work. Projects 7–11 and 17–18 are for the analyst lane; projects 12–16 and 19–20 are for the engineer lane, which uses Azure by default. The analyst lane needs no cloud.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T5-01 | Cleaning a messy sales dataset with pandas | Phase 1 · Python for data | Foundation | 6–8 h |
| T5-02 | Exploratory data analysis of a public dataset | Phase 1 · Python for data | Foundation | 8–10 h |
| T5-03 | Advanced SQL case study: e-commerce orders | Phase 1 · Advanced SQL | Intermediate | 10–12 h |
| T5-04 | A/B test analysis for a website change | Phase 1 · Statistics | Intermediate | 8–10 h |
| T5-05 | Excel management dashboard | Phase 1 · Excel and Power BI | Foundation | 6–8 h |
| T5-06 | Power BI sales dashboard | Phase 1 · Excel and Power BI | Foundation | 8–10 h |
| T5-07 | Finance P&L report with advanced DAX and row-level security | Phase 2 · Analyst lane · Power BI and DAX in depth | Intermediate | 12–15 h |
| T5-08 | HR attrition analysis and storytelling deck | Phase 2 · Analyst lane · Analytics cases and storytelling | Intermediate | 10–12 h |
| T5-09 | Customer segmentation with RFM and k-means | Phase 2 · Analyst lane · Machine learning for analysts | Intermediate | 12–15 h |
| T5-10 | Sales forecasting with time series | Phase 2 · Analyst lane · Python analytics | Intermediate | 12–15 h |
| T5-11 | Churn prediction explained to the business | Phase 2 · Analyst lane · Machine learning for analysts | Advanced | 12–15 h |
| T5-12 | Retail star schema with slowly changing dimensions | Phase 2 · Engineer lane · Data modelling and warehousing | Intermediate | 12–15 h |
| T5-13 | Batch ETL with PySpark | Phase 2 · Engineer lane · Spark and PySpark | Intermediate | 12–15 h |
| T5-14 | Medallion lakehouse on Databricks with Azure Data Lake | Phase 2 · Engineer lane · Databricks with a cloud data lake | Advanced | 15–18 h |
| T5-15 | Orchestrated pipeline with Airflow and dbt | Phase 2 · Engineer lane · Airflow and dbt | Advanced | 15–18 h |
| T5-16 | Serverless ingestion into Azure Data Lake with incremental loads | Phase 2 · Engineer lane · Cloud for data pipelines | Intermediate | 12–15 h |
| T5-17 | Retail performance dashboard with a recommendations deck | Capstone · Analyst lane | Capstone | 40–50 h |
| T5-18 | Marketing funnel and cohort analysis for a subscription business | Capstone · Analyst lane | Capstone | 40–50 h |
| T5-19 | End-to-end lakehouse pipeline with data-quality checks | Capstone · Engineer lane | Capstone | 50–60 h |
| T5-20 | Streaming-style clickstream pipeline with micro-batches | Capstone · Engineer lane | Capstone | 40–50 h |

### T5-01 Cleaning a messy sales dataset with pandas

*Phase 1 · Python for data · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Real data is messy: duplicates, mixed date formats, missing values, inconsistent city names and outliers. Take a deliberately messy retail sales file and turn it into a clean, documented dataset that analysts can trust.

**Implementation guidelines**

- Never edit the raw file; write a repeatable cleaning script that produces a new file.
- Record every cleaning decision and how many rows it affected.
- Check data types, ranges and uniqueness after each step.

**Tech stack.** Python, Jupyter, pandas, NumPy, a trainer-provided messy CSV (or a public dataset with injected errors)

**Step-by-step**

1. Profile the data: shape, types, missing values per column, duplicates, value counts.
2. Standardise dates to one format and city and state names to one spelling.
3. Handle missing values per column with a stated rule (drop, fill or flag).
4. Remove exact duplicates and investigate near-duplicates.
5. Detect outliers in price and quantity with the IQR rule and decide what to do with each type.
6. Validate the result with assertions (no negative quantities, valid dates, unique order ids).
7. Export clean data and a cleaning log.

**Deliverables.** Notebook, cleaning script, clean dataset and a data-quality summary table.

**Stretch goals.** Package the cleaning into functions with pytest tests.

### T5-02 Exploratory data analysis of a public dataset

*Phase 1 · Python for data · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Analysts must turn an unfamiliar dataset into clear insights quickly. Choose a public Indian dataset (for example air quality from data.gov.in, or IPL match data) and carry out a complete exploratory analysis that answers five business-style questions.

**Implementation guidelines**

- Write the five questions before looking at charts.
- Use the right chart for each question: trends as lines, comparisons as bars, distributions as histograms or box plots.
- Label every chart with a title that states the finding, not just the variables.

**Tech stack.** Python, Jupyter, pandas, Matplotlib, Seaborn

**Step-by-step**

1. Choose the dataset and write the five questions.
2. Load, inspect and clean the data enough for analysis.
3. Explore univariate distributions for key variables.
4. Explore relationships: correlations, group comparisons and trends over time.
5. Answer each question with a chart and two or three sentences.
6. Note limitations and data-quality issues.
7. Turn the notebook into a short report with the five findings.

**Deliverables.** Notebook and a 5-page report.

**Stretch goals.** Add an interactive version with Plotly.

### T5-03 Advanced SQL case study: e-commerce orders

*Phase 1 · Advanced SQL · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** An online store's managers want answers from the database: repeat-purchase rate, monthly cohorts, top customers by lifetime value and products often bought together. Answer them in SQL with window functions and CTEs, the skills tested in data interviews.

**Implementation guidelines**

- Write each answer as a readable CTE chain, one logical step per CTE.
- Use window functions (ROW_NUMBER, RANK, LAG, SUM OVER) instead of self-joins where they fit.
- Check performance with EXPLAIN ANALYZE and add indexes where needed.

**Tech stack.** PostgreSQL, a sample e-commerce dataset (for example the public Brazilian e-commerce dataset or a trainer script), DBeaver or pgAdmin

**Step-by-step**

1. Load the dataset and draw the ER diagram.
2. Monthly revenue and month-on-month growth with LAG.
3. Customer cohorts by first-purchase month with a retention matrix.
4. Top 10% of customers by lifetime value with NTILE.
5. Products bought together (pairs from the same order) with counts.
6. Average days between a customer's orders.
7. Index the slow queries and compare plans before and after.

**Deliverables.** SQL file with commented queries, results and a short findings note.

**Stretch goals.** Build a sessionisation query that splits events into sessions after 30 minutes of inactivity.

### T5-04 A/B test analysis for a website change

*Phase 1 · Statistics · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A product team changed the checkout button and wants to know whether conversion improved. Analyse the A/B test data properly: check the set-up, test significance, estimate the effect with confidence intervals and make a recommendation.

**Implementation guidelines**

- Check for sample-ratio mismatch and duplicate users before testing.
- State the hypotheses, significance level and minimum detectable effect before calculating.
- Report effect size and confidence interval, not only the p-value.

**Tech stack.** Python, pandas, SciPy, statsmodels, a public A/B test dataset or trainer-provided data

**Step-by-step**

1. Load and clean the data; remove users who saw both versions.
2. Check the split ratio with a chi-square test.
3. Calculate conversion rates per group.
4. Run a two-proportion z-test and compute a 95% confidence interval for the difference.
5. Calculate the sample size the test needed and compare it with what it had.
6. Check results by segment (device, new versus returning) and warn about multiple testing.
7. Write a recommendation for a non-technical manager.

**Deliverables.** Notebook and a one-page recommendation.

**Stretch goals.** Repeat the analysis with a Bayesian approach and compare conclusions.

### T5-05 Excel management dashboard

*Phase 1 · Excel and Power BI · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Many Indian companies still run on Excel, and analysts are tested on it. Build a monthly sales dashboard in Excel with clean data tables, lookups, pivot tables, slicers and a what-if analysis for targets.

**Implementation guidelines**

- Convert ranges to Excel Tables and use structured references.
- Separate sheets: raw data, lookups, calculations and dashboard.
- Avoid hard-coded numbers in formulas; keep assumptions in labelled cells.

**Tech stack.** Microsoft Excel (tables, XLOOKUP, SUMIFS, pivot tables, pivot charts, slicers, conditional formatting, Goal Seek or Data Tables)

**Step-by-step**

1. Import the sales and product data and convert them to tables.
2. Add calculated columns with XLOOKUP (category, region) and margin.
3. Build pivot tables: sales by month, region and category.
4. Build the dashboard with pivot charts, KPIs and slicers.
5. Add conditional formatting for targets missed.
6. Add a what-if table: profit at different discount and volume levels.
7. Protect the calculation sheets and document how to refresh.

**Deliverables.** Excel workbook and a short user guide.

**Stretch goals.** Automate the monthly refresh with Power Query.

### T5-06 Power BI sales dashboard

*Phase 1 · Excel and Power BI · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Turn raw sales, product and store data into an interactive Power BI report that a regional manager can use to see performance, compare stores and find problem areas.

**Implementation guidelines**

- Build a star schema: a fact table for sales and dimension tables for date, product and store.
- Write measures, not calculated columns, for totals and ratios.
- Design for the manager's questions, one page per question.

**Tech stack.** Power BI Desktop, Power Query, DAX (basic measures), a sample retail dataset

**Step-by-step**

1. Import data with Power Query and clean types and names.
2. Build the date table and relationships into a star schema.
3. Write measures: Sales, Profit, Margin %, Units and Average Order Value.
4. Build an overview page with KPI cards and trends.
5. Build a store comparison page with a map and ranking.
6. Add slicers and drill-through to product detail.
7. Check every number against a pivot table in Excel.

**Deliverables.** The .pbix file, screenshots and a reconciliation note.

**Stretch goals.** Add bookmarks for a guided story.

### T5-07 Finance P&L report with advanced DAX and row-level security

*Phase 2 · Analyst lane · Power BI and DAX in depth · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's finance team needs a profit-and-loss report by month, region and business unit, with year-to-date and prior-year comparisons, where each regional head sees only their own region.

**Implementation guidelines**

- Use a proper date table marked as a date table for time intelligence.
- Use variables in DAX for readability and performance.
- Test row-level security with "View as role" before publishing.

**Tech stack.** Power BI Desktop and Service (free or trial), DAX (CALCULATE, time intelligence, variables), row-level security, a synthetic finance dataset

**Step-by-step**

1. Model the data: GL entries fact table, account hierarchy, date, region and business unit.
2. Write measures for revenue, cost of goods sold, gross margin, operating expenses and EBITDA.
3. Add YTD, prior-year and variance measures.
4. Build a P&L matrix with the account hierarchy and conditional formatting.
5. Add row-level security roles by region.
6. Optimise slow measures with Performance Analyzer.
7. Publish (if a workspace is available) and document the measures.

**Deliverables.** The .pbix, a DAX measure dictionary and a security test note.

**Stretch goals.** Add a budget-versus-actual page with what-if parameters.

### T5-08 HR attrition analysis and storytelling deck

*Phase 2 · Analyst lane · Analytics cases and storytelling · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An IT services company is losing too many people in their first two years. Analyse HR data to find the drivers of attrition and present the findings to the HR head in a 10-slide deck with clear recommendations.

**Implementation guidelines**

- Structure the story: situation, complication, key findings, recommendations.
- Use one message per slide, stated in the slide title.
- Be careful with causation: say "associated with" unless there is evidence of cause.

**Tech stack.** Python (pandas, Seaborn) or Power BI, PowerPoint or Google Slides, the IBM HR attrition dataset (public)

**Step-by-step**

1. Frame the business question and the decisions it supports.
2. Calculate attrition overall and by department, role, tenure, overtime and salary band.
3. Find the strongest drivers with comparisons and simple models.
4. Quantify the cost of attrition with stated assumptions.
5. Draft 3 recommendations with the expected impact.
6. Build the deck with clean charts and an executive summary slide.
7. Present in 10 minutes and take questions.

**Deliverables.** Analysis notebook or report, the deck and a recorded presentation.

**Stretch goals.** Build a simple attrition-risk score and explain how HR could use it responsibly.

### T5-09 Customer segmentation with RFM and k-means

*Phase 2 · Analyst lane · Machine learning for analysts · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retailer sends the same offers to every customer. Segment customers by recency, frequency and monetary value (RFM), refine the segments with k-means clustering, and recommend a marketing action for each segment.

**Implementation guidelines**

- Clean returns and cancellations before computing RFM.
- Scale features before clustering and choose k with the elbow method and silhouette scores.
- Name segments in business terms (Champions, At risk) and describe each with numbers.

**Tech stack.** Python, pandas, scikit-learn (StandardScaler, KMeans, silhouette score), Seaborn, the Online Retail dataset (UCI, public)

**Step-by-step**

1. Clean the transactions and compute RFM per customer.
2. Score RFM in quintiles and build rule-based segments.
3. Scale the features and run k-means for k from 2 to 10.
4. Choose k and profile each cluster.
5. Compare the clusters with the rule-based segments.
6. Recommend one campaign per segment with expected value.
7. Present segment sizes and actions in a dashboard or deck.

**Deliverables.** Notebook, segment profiles and a recommendations page.

**Stretch goals.** Track segment movement between two quarters.

### T5-10 Sales forecasting with time series

*Phase 2 · Analyst lane · Python analytics · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A distributor must plan stock 3 months ahead. Forecast monthly sales for its main product categories, compare methods honestly against a hold-out period and report the forecast with its uncertainty.

**Implementation guidelines**

- Always beat a naive baseline (last year's same month) before claiming a model is good.
- Use a time-based train and test split, never a random one.
- Report MAPE and MAE and show prediction intervals.

**Tech stack.** Python, pandas, statsmodels (seasonal decomposition, ETS, SARIMA), scikit-learn metrics, Matplotlib

**Step-by-step**

1. Aggregate sales to monthly series per category.
2. Plot and decompose trend and seasonality.
3. Build naive and seasonal-naive baselines.
4. Fit exponential smoothing and SARIMA models.
5. Evaluate on the last 6 months and choose a model per category.
6. Forecast the next 3 months with intervals.
7. Write a planning note for the supply team.

**Deliverables.** Notebook, forecast table and the planning note.

**Stretch goals.** Add holiday and festival effects (Diwali, end of financial year) as features.

### T5-11 Churn prediction explained to the business

*Phase 2 · Analyst lane · Machine learning for analysts · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A telecom operator wants to know which customers are likely to leave next month and why, so the retention team can call them. Build a churn model, explain its drivers and estimate the value of acting on it.

**Implementation guidelines**

- Split train and test before any feature engineering to avoid leakage.
- Choose the metric that fits the business: recall at a fixed call capacity, not plain accuracy.
- Explain the model with feature importance and a few individual examples.

**Tech stack.** Python, pandas, scikit-learn (logistic regression, random forest), SHAP or permutation importance, the Telco Customer Churn dataset (public)

**Step-by-step**

1. Explore churn rates by contract, tenure, charges and services.
2. Engineer features and encode categories.
3. Train logistic regression and random forest with cross-validation.
4. Compare them on precision, recall and ROC AUC; pick a threshold for 500 calls a month.
5. Explain the drivers with SHAP or permutation importance.
6. Estimate the value: customers saved × revenue − calling cost.
7. Present the model and the call list logic to the retention head.

**Deliverables.** Notebook, model report and a one-page business case.

**Stretch goals.** Build a simple Streamlit app that scores a customer and shows the reasons.

### T5-12 Retail star schema with slowly changing dimensions

*Phase 2 · Engineer lane · Data modelling and warehousing · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retail chain's reports disagree because each team queries the operational database differently. Design and build a star-schema data warehouse with conformed dimensions and a slowly changing customer dimension, loaded by repeatable SQL.

**Implementation guidelines**

- Start from business processes and the grain of each fact table.
- Use surrogate keys and keep history in the customer dimension with SCD Type 2.
- Make every load idempotent: running it twice gives the same result.

**Tech stack.** PostgreSQL, SQL, Python for loading, dbdiagram.io or draw.io

**Step-by-step**

1. Identify the processes (sales, returns) and declare the grain.
2. Design the dimensions (date, product, store, customer) and the facts.
3. Create the schemas: staging and warehouse.
4. Write loads for the dimensions, including SCD2 for customers.
5. Write the fact loads with surrogate-key lookups.
6. Test with changes (a customer moves city) and check the history.
7. Write 5 business queries that are now simple.

**Deliverables.** ER diagram, SQL scripts, a test log and example queries.

**Stretch goals.** Add a snapshot fact for daily inventory.

### T5-13 Batch ETL with PySpark

*Phase 2 · Engineer lane · Spark and PySpark · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A ride-hailing company's trip data is too big for pandas. Build a PySpark job that cleans and enriches a large public trip dataset, aggregates it for reporting and writes partitioned Parquet that is fast to query.

**Implementation guidelines**

- Use DataFrame APIs and built-in functions; avoid Python UDFs where possible.
- Partition the output by date and check file sizes.
- Read the Spark UI to understand stages, shuffles and skew.

**Tech stack.** PySpark (local mode or Databricks Community Edition), Parquet, the NYC Taxi trip records (public), Spark UI

**Step-by-step**

1. Load a few months of trip data and inspect the schema.
2. Clean: remove invalid trips, fix types, filter outliers.
3. Enrich with a zone lookup through a broadcast join.
4. Aggregate trips and revenue by hour, zone and payment type.
5. Write partitioned Parquet and compare query speed with CSV.
6. Inspect the Spark UI and fix one performance issue (for example skew or too many small files).
7. Write unit tests for the transformations with small DataFrames.

**Deliverables.** Repository, job code, tests and a performance note.

**Stretch goals.** Rewrite one step in Spark SQL and compare the plans.

### T5-14 Medallion lakehouse on Databricks with Azure Data Lake

*Phase 2 · Engineer lane · Databricks with a cloud data lake · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a bronze, silver and gold lakehouse for retail sales on Databricks over Azure Data Lake Storage Gen2, with Delta Lake tables, incremental loads and data-quality checks, as many Indian data teams now do.

**Implementation guidelines**

- Keep raw data unchanged in bronze; clean and conform in silver; model for reporting in gold.
- Use Delta MERGE for incremental loads and upserts.
- Access storage through a service principal or Unity Catalog external location; no keys in notebooks.

**Tech stack.** Azure Databricks (trial or student credits), ADLS Gen2, Delta Lake, PySpark, Databricks SQL

**Step-by-step**

1. Create the storage account, containers and Databricks workspace; set a budget alert.
2. Land raw files in bronze with ingestion metadata.
3. Build silver tables with cleaning, deduplication and schema enforcement.
4. Build gold tables for daily sales and customer metrics.
5. Implement incremental loads with MERGE and show a re-run is idempotent.
6. Add data-quality checks and quarantine bad rows.
7. Query gold with Databricks SQL; delete resources after the review.

**Deliverables.** Notebooks, architecture diagram, a data-quality report and screenshots.

**Stretch goals.** Use Delta time travel to recover from a bad load.

### T5-15 Orchestrated pipeline with Airflow and dbt

*Phase 2 · Engineer lane · Airflow and dbt · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Manual scripts fail silently. Build a daily pipeline that pulls data from a public API into PostgreSQL, transforms it with dbt models and tests, and is orchestrated by Airflow with retries, alerts and backfills.

**Implementation guidelines**

- Make each task idempotent and keyed by the run date so backfills work.
- Put transformations in dbt, not in Airflow tasks.
- Add dbt tests (unique, not_null, relationships, accepted values) and fail the run on errors.

**Tech stack.** Apache Airflow (Docker Compose), dbt Core, PostgreSQL, Python, a public API (for example Open-Meteo or a public exchange-rate API)

**Step-by-step**

1. Run Airflow and PostgreSQL with Docker Compose.
2. Write the extract task that loads one day's data into a raw table.
3. Create the dbt project with staging, intermediate and mart models.
4. Add dbt tests and documentation.
5. Build the DAG: extract, dbt run, dbt test, notify.
6. Configure retries and a failure notification.
7. Backfill 30 days and show the dbt docs lineage graph.

**Deliverables.** Repository, DAG, dbt project, docs screenshot and a run log.

**Stretch goals.** Add a sensor that waits for an upstream file before running.

### T5-16 Serverless ingestion into Azure Data Lake with incremental loads

*Phase 2 · Engineer lane · Cloud for data pipelines · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company receives order files from partners several times a day. Build cloud ingestion: files land in Blob Storage, an Azure Function validates and moves them into the data lake, and an incremental job merges them into a Delta table with a run log.

**Implementation guidelines**

- Validate files against a schema; move bad files to a rejected folder with a reason.
- Keep secrets in Key Vault and use a managed identity.
- Record every run: file, row counts, status, duration.

**Tech stack.** Azure Blob Storage and ADLS Gen2, Azure Functions (Python, blob trigger), Azure Key Vault, Delta Lake (Databricks or the delta-rs Python library), Azure CLI

**Step-by-step**

1. Create the storage containers (landing, raw, rejected) and Key Vault; set a budget alert.
2. Write the blob-triggered function that validates the schema and moves files.
3. Test it locally with Azurite and Functions Core Tools.
4. Write the incremental merge into a Delta table keyed by order id.
5. Log runs to a table and build a simple run report.
6. Deploy the function and test with good and bad files.
7. Delete resources after the review.

**Deliverables.** Repository, architecture diagram, run log and a demo.

**Stretch goals.** Add an alert when no file arrives within the expected window.

### T5-17 Retail performance dashboard with a recommendations deck

*Capstone · Analyst lane · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A retail chain's leadership wants to know why some stores and categories underperform and what to do about it. Deliver a Power BI dashboard backed by solid analysis and a recommendations deck for the leadership team.

**Implementation guidelines**

- Agree the questions and KPIs with the "client" (the trainer) before building.
- Reconcile every dashboard number with SQL.
- Back each recommendation with evidence and an estimated impact.

**Tech stack.** SQL (PostgreSQL), Python (pandas), Power BI, PowerPoint, a large public retail dataset or trainer-provided data

**Step-by-step**

1. Run a discovery session and write the analysis plan and KPI definitions.
2. Clean and model the data in SQL.
3. Build the Power BI model and an executive overview page.
4. Build drill-down pages: store, category, promotion, customer.
5. Do deep-dive analyses on 3 problem areas.
6. Write recommendations with impact estimates and risks.
7. Present to a panel and answer questions.

**Deliverables.** Power BI file, SQL scripts, analysis notebook, deck and presentation.

**Stretch goals.** Add a store-level forecast for the next quarter.

### T5-18 Marketing funnel and cohort analysis for a subscription business

*Capstone · Analyst lane · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An ed-tech subscription company spends heavily on marketing but does not know which channels bring customers who stay. Analyse the funnel from visit to paid renewal, build retention cohorts by channel and recommend how to reallocate budget.

**Implementation guidelines**

- Define each funnel step and metric precisely (for example "activated = completed the first lesson within 7 days").
- Compute customer acquisition cost and lifetime value by channel with stated assumptions.
- Show retention as cohort curves, not single numbers.

**Tech stack.** SQL, Python, Power BI or Tableau Public, a synthetic event dataset (trainer-provided)

**Step-by-step**

1. Define the funnel and metrics with the trainer as marketing head.
2. Build the funnel conversion rates by channel and device.
3. Build monthly cohorts and retention curves by acquisition channel.
4. Estimate lifetime value and the LTV-to-CAC ratio by channel.
5. Find the biggest drop-off and test explanations.
6. Build a dashboard and a recommendations deck with a budget reallocation scenario.
7. Present to a panel.

**Deliverables.** SQL, notebook, dashboard, deck and presentation.

**Stretch goals.** Model the effect of a 10% improvement at the biggest drop-off on revenue.

### T5-19 End-to-end lakehouse pipeline with data-quality checks

*Capstone · Engineer lane · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Build a production-style data platform for a retail client: ingest from files and an API, process through bronze, silver and gold layers on Azure, orchestrate daily runs, test data quality and serve a dashboard, all reproducible from the repository.

**Implementation guidelines**

- Design for re-runs and late data from the start.
- Put data-quality checks between layers and quarantine failures.
- Keep infrastructure and job definitions in the repository.

**Tech stack.** Azure (ADLS Gen2, Databricks or Synapse Spark), Delta Lake, Airflow or Databricks Workflows, dbt (optional), Power BI, GitHub Actions

**Step-by-step**

1. Write the architecture and data contracts for each source.
2. Build ingestion for batch files and the API.
3. Build silver transformations with deduplication and schema enforcement.
4. Build gold models for sales, inventory and customers.
5. Orchestrate the daily run with retries and alerts.
6. Add data-quality checks and a quality dashboard.
7. Serve a Power BI report from gold; document costs and tear down after the review.

**Deliverables.** Repository, architecture diagram, run logs, quality report, dashboard and presentation.

**Stretch goals.** Add CI that runs transformation tests on every pull request.

### T5-20 Streaming-style clickstream pipeline with micro-batches

*Capstone · Engineer lane · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An e-commerce site wants near-real-time metrics: active users, add-to-cart rates and top products in the last 15 minutes. Build a pipeline that processes a simulated clickstream in micro-batches with Spark Structured Streaming and serves live metrics.

**Implementation guidelines**

- Use event-time windows with watermarks to handle late events.
- Make the sink idempotent with checkpointing.
- Measure end-to-end latency.

**Tech stack.** Python event simulator, Spark Structured Streaming (local or Databricks), Delta Lake, Azure Blob Storage or Event Hubs (optional), a dashboard (Streamlit or Power BI)

**Step-by-step**

1. Build a simulator that writes click events (view, add to cart, purchase) as files or to Event Hubs.
2. Read the stream with Structured Streaming and parse the schema.
3. Compute windowed metrics with watermarks.
4. Write results to Delta tables with checkpoints.
5. Build a live dashboard that refreshes every minute.
6. Test late and duplicate events.
7. Measure latency and throughput and present the results.

**Deliverables.** Repository, architecture diagram, latency report, dashboard and presentation.

**Stretch goals.** Add anomaly alerts when the add-to-cart rate drops sharply.

## T6 Enterprise Platforms & Solutions Consulting

Cloud: None (platforms are hosted SaaS).

> Projects 1–6 are shared Phase 1 work. Projects 7–11 and 17–18 are for the Salesforce developer lane; projects 12–16 and 19–20 are for the ServiceNow lane. Salesforce Developer Edition orgs and ServiceNow personal developer instances are free; no cloud account is needed.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T6-01 | Leave-request approval engine in Java | Phase 1 · Java and OOP | Foundation | 8–10 h |
| T6-02 | Service request form consuming a REST API | Phase 1 · Web and JavaScript basics | Foundation | 6–8 h |
| T6-03 | Process mapping and requirements for an IT help desk | Phase 1 · CRM, ITSM and business processes | Foundation | 6–8 h |
| T6-04 | Salesforce data model for college admissions | Phase 1 · Salesforce administration and declarative build | Foundation | 8–10 h |
| T6-05 | Salesforce security model scenario | Phase 1 · Salesforce administration and declarative build | Intermediate | 8–10 h |
| T6-06 | Lead routing and follow-up with Flow, reports and dashboards | Phase 1 · Salesforce administration and declarative build | Intermediate | 10–12 h |
| T6-07 | Apex triggers with a handler pattern and tests | Phase 2 · Salesforce developer lane · Apex | Intermediate | 12–15 h |
| T6-08 | Lightning Web Component case dashboard | Phase 2 · Salesforce developer lane · LWC | Intermediate | 12–15 h |
| T6-09 | Salesforce integrations: callouts and an Apex REST service | Phase 2 · Salesforce developer lane · Integrations and APIs | Advanced | 12–15 h |
| T6-10 | Batch, Queueable and scheduled Apex for data clean-up | Phase 2 · Salesforce developer lane · Apex | Intermediate | 10–12 h |
| T6-11 | Agentforce agent for case triage | Phase 2 · Salesforce developer lane · AI-Assisted Engineering, including Agentforce | Advanced | 12–15 h |
| T6-12 | ServiceNow incident management configuration | Phase 2 · ServiceNow lane · Administration | Foundation | 10–12 h |
| T6-13 | Service catalogue item with approvals in Flow Designer | Phase 2 · ServiceNow lane · Administration and development | Intermediate | 10–12 h |
| T6-14 | Server-side scripting: business rules and script includes | Phase 2 · ServiceNow lane · Development | Intermediate | 12–15 h |
| T6-15 | ServiceNow integrations: Scripted REST API and outbound REST | Phase 2 · ServiceNow lane · Integrations and APIs | Advanced | 12–15 h |
| T6-16 | Virtual Agent for password resets and knowledge deflection | Phase 2 · ServiceNow lane · AI-Assisted Engineering, including Now Assist | Intermediate | 10–12 h |
| T6-17 | Service-desk app for a sample client on Salesforce | Capstone · Salesforce developer lane | Capstone | 50–60 h |
| T6-18 | Consulting case: discovery to working demo on Salesforce | Capstone · Salesforce developer lane | Capstone | 40–50 h |
| T6-19 | Employee onboarding catalogue with approvals, flows and portal | Capstone · ServiceNow lane | Capstone | 50–60 h |
| T6-20 | Consulting case: facilities request app built with App Engine | Capstone · ServiceNow lane | Capstone | 40–50 h |

### T6-01 Leave-request approval engine in Java

*Phase 1 · Java and OOP · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Enterprise platforms are built around records that move through approval workflows. Build a Java console engine for leave requests that models states, transitions, approvers and rules, the same ideas you will later configure in Salesforce and ServiceNow.

**Implementation guidelines**

- Model the request as a state machine (Draft, Submitted, Approved, Rejected, Cancelled) with allowed transitions in one place.
- Route approval by rule: up to 3 days to the manager, more than 3 days to the manager then HR.
- Record an audit entry for every transition.

**Tech stack.** Java 21, Maven, JUnit 5

**Step-by-step**

1. Write the rules and draw the state diagram.
2. Implement Employee, LeaveRequest, ApprovalStep and the state machine.
3. Implement the leave balance and reject requests that exceed it.
4. Implement multi-step routing by rule.
5. Add the audit trail and a history view.
6. Build a console menu for employee and approver actions.
7. Test every allowed and forbidden transition with JUnit.

**Deliverables.** Repository, state diagram and tests.

**Stretch goals.** Add delegation: an approver on leave delegates to another approver.

### T6-02 Service request form consuming a REST API

*Phase 1 · Web and JavaScript basics · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Portals in Salesforce and ServiceNow are web pages that call APIs. Build an IT service request form in plain HTML and JavaScript that validates input, calls a REST API (a mock server) to submit requests and shows their status.

**Implementation guidelines**

- Validate on the client for usability; the server must still validate.
- Show loading, success and error states clearly.
- Use accessible labels and error messages.

**Tech stack.** HTML, CSS, JavaScript (fetch), json-server or a Postman mock server

**Step-by-step**

1. Design the form: category, priority, short description, details, attachment name.
2. Set up json-server with a requests resource.
3. Submit with fetch and display the returned request number.
4. Build a "my requests" list with status filters.
5. Handle validation and network errors.
6. Test with the keyboard and a screen reader.
7. Write a short note mapping each form part to what a platform portal provides.

**Deliverables.** Repository, demo and the mapping note.

**Stretch goals.** Add a dependent field: subcategory options change with category.

### T6-03 Process mapping and requirements for an IT help desk

*Phase 1 · CRM, ITSM and business processes · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Consultants start by understanding the process, not the tool. Interview a "client" (the trainer playing a college IT head), map the current help-desk process, design the improved process and write requirements a platform team could build from.

**Implementation guidelines**

- Map the as-is process with swimlanes for each role and mark the pain points.
- Write requirements as user stories with acceptance criteria and a MoSCoW priority.
- Link each to-be improvement to a pain point and a metric.

**Tech stack.** draw.io or Lucidchart (BPMN swimlanes), Google Docs or Word, a spreadsheet for the requirements log

**Step-by-step**

1. Prepare interview questions and run the interview.
2. Draw the as-is process with pain points and wait times.
3. Analyse root causes (5 whys) for the top three pain points.
4. Design the to-be process with ITIL practices (incident, request, knowledge).
5. Write 20 user stories with acceptance criteria and priorities.
6. Define success metrics (first-response time, resolution time, reopen rate).
7. Present the findings and get "client" sign-off.

**Deliverables.** Process maps, requirements log, metrics sheet and a presentation.

**Stretch goals.** Estimate effort for the top stories and propose a release plan.

### T6-04 Salesforce data model for college admissions

*Phase 1 · Salesforce administration and declarative build · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A college wants to track enquiries, applications, documents and counselling sessions in Salesforce. Design and build the data model with custom objects, relationships, validation rules and page layouts, without code.

**Implementation guidelines**

- Choose lookup versus master-detail deliberately and write down the reason.
- Use picklists and validation rules to keep data clean.
- Design page layouts and record types for each user role.

**Tech stack.** Salesforce Developer Edition org, Object Manager, Schema Builder, Trailhead

**Step-by-step**

1. Design the objects: Applicant, Application, Program, Document, Counselling Session.
2. Create the objects, fields and relationships.
3. Add validation rules (for example a 12th-grade percentage between 33 and 100; documents before submission).
4. Add record types and page layouts for undergraduate and postgraduate applications.
5. Add formula and roll-up summary fields (documents received, days since application).
6. Load 200 sample records with Data Import Wizard or Data Loader.
7. Document the model with a Schema Builder screenshot.

**Deliverables.** The org (shared with the trainer), a data-model document and screenshots.

**Stretch goals.** Add duplicate rules for applicants.

### T6-05 Salesforce security model scenario

*Phase 1 · Salesforce administration and declarative build · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** In the admissions org, counsellors should see only their own applicants, managers should see their team's, and the finance team should see fees but not academic records. Design and configure the security model and prove it works.

**Implementation guidelines**

- Start from the most restrictive org-wide defaults and open access with roles and sharing rules.
- Use permission sets and permission set groups rather than many profiles.
- Test by logging in as each user.

**Tech stack.** Salesforce Developer Edition org (profiles, permission sets, roles, org-wide defaults, sharing rules, field-level security)

**Step-by-step**

1. Write an access matrix: who sees and edits which objects, records and fields.
2. Set org-wide defaults.
3. Build the role hierarchy.
4. Create permission sets for counsellor, manager and finance.
5. Add sharing rules and field-level security for fee and academic fields.
6. Create test users and verify the matrix with "Log in as".
7. Document gaps and how you closed them.

**Deliverables.** Access matrix, configuration screenshots and a test log.

**Stretch goals.** Add a sharing rule that gives a cross-team panel read access during admissions week.

### T6-06 Lead routing and follow-up with Flow, reports and dashboards

*Phase 1 · Salesforce administration and declarative build · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Enquiries for the college arrive from the website and fairs, and many are never followed up. Automate assignment and follow-up with Salesforce Flow, and give managers reports and a dashboard showing response times and conversion.

**Implementation guidelines**

- Use record-triggered flows for assignment and scheduled paths for reminders.
- Avoid loops with data operations inside them; keep flows bulk-safe.
- Add fault paths and test with Flow Debug.

**Tech stack.** Salesforce Flow Builder (record-triggered, scheduled and screen flows), reports, dashboards, Web-to-Lead

**Step-by-step**

1. Set up Web-to-Lead with a simple form.
2. Build a flow that assigns leads by program and region (round-robin within a team).
3. Create a follow-up task due in 24 hours and escalate if it is still open after 48 hours.
4. Build a screen flow for counsellors to log a call and update the status.
5. Build reports: leads by source, response time and conversion by counsellor.
6. Build a manager dashboard.
7. Test with 50 leads inserted at once.

**Deliverables.** Flow screenshots and descriptions, reports, dashboard and a test log.

**Stretch goals.** Add an approval process for fee waivers.

### T6-07 Apex triggers with a handler pattern and tests

*Phase 2 · Salesforce developer lane · Apex · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Some rules are too complex for Flow. Implement Apex triggers for the admissions org (for example, scoring applications and preventing duplicate active applications) using a trigger handler pattern, bulk-safe code and thorough test classes.

**Implementation guidelines**

- One trigger per object, delegating to a handler class.
- Write bulk-safe code: no SOQL or DML inside loops; test with 200 records.
- Aim well above the 75% coverage Salesforce requires, with assertions that check behaviour.

**Tech stack.** Salesforce DX, VS Code with Salesforce Extensions, Apex, SOQL, Apex test classes, a scratch org or Developer Edition org

**Step-by-step**

1. Set up the project with Salesforce DX and connect the org.
2. Write the trigger and handler skeleton.
3. Implement application scoring from marks, entrance score and documents.
4. Implement the duplicate-application check with a clear error.
5. Write test classes with a test data factory, including bulk and negative tests.
6. Deploy and check governor limits in the debug logs.
7. Document the design and the limits considered.

**Deliverables.** Repository (Salesforce DX project), test results and a design note.

**Stretch goals.** Move the scoring weights to Custom Metadata so admins can change them.

### T6-08 Lightning Web Component case dashboard

*Phase 2 · Salesforce developer lane · LWC · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Support agents need one screen showing their open cases, priorities and SLA countdowns, with quick actions. Build a Lightning Web Component backed by Apex that is fast, accessible and testable.

**Implementation guidelines**

- Use @wire with cacheable Apex for reads and imperative calls for updates.
- Use Lightning Base Components and SLDS for a consistent look.
- Write Jest tests for rendering and events.

**Tech stack.** Lightning Web Components, Apex (@AuraEnabled, cacheable), Lightning Data Service, Lightning Message Service, Jest for LWC

**Step-by-step**

1. Design the component: filters, case list, SLA badges, quick actions.
2. Write the Apex controller with SOQL that respects sharing (with sharing).
3. Build the list with lightning-datatable and row actions.
4. Add an SLA countdown and colour by urgency.
5. Publish a message when a case is selected; a second component shows details.
6. Add the component to a Lightning page.
7. Write Jest tests and Apex tests.

**Deliverables.** Repository, screenshots and tests.

**Stretch goals.** Add inline editing with lightning-datatable and Lightning Data Service.

### T6-09 Salesforce integrations: callouts and an Apex REST service

*Phase 2 · Salesforce developer lane · Integrations and APIs · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The admissions system must verify PIN codes against an external service and let the college website create applications in Salesforce. Build an outbound callout with Named Credentials and an inbound Apex REST endpoint, with error handling and tests.

**Implementation guidelines**

- Never hard-code endpoints or credentials; use Named Credentials.
- Make callouts asynchronous (Queueable) when triggered by record changes.
- Validate inbound payloads and return clear status codes.

**Tech stack.** Apex HTTP callouts, Named Credentials and External Credentials, Apex REST (@RestResource), Postman, HttpCalloutMock

**Step-by-step**

1. Choose a public API for the outbound call (for example India Post PIN code lookup) and set up the Named Credential.
2. Write the callout class that parses the JSON response into an Apex class.
3. Call it from a Queueable when an applicant's PIN changes; store the result.
4. Write the inbound Apex REST endpoint for creating applications.
5. Secure inbound access with a connected app and OAuth; test with Postman.
6. Write tests with HttpCalloutMock and RestContext.
7. Document both integrations with sequence diagrams.

**Deliverables.** Repository, Postman collection, tests and diagrams.

**Stretch goals.** Add retry with exponential back-off for failed callouts using scheduled Apex.

### T6-10 Batch, Queueable and scheduled Apex for data clean-up

*Phase 2 · Salesforce developer lane · Apex · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** After a year the admissions org holds thousands of stale leads and duplicates that slow everyone down. Build a scheduled batch job that archives stale records, merges obvious duplicates and emails a summary, within governor limits.

**Implementation guidelines**

- Choose batch sizes with governor limits in mind and keep state with Database.Stateful.
- Never delete without an archive or a recoverable path.
- Report errors per record without failing the whole job.

**Tech stack.** Batch Apex (Database.Batchable, Stateful), Schedulable, Queueable, Apex tests

**Step-by-step**

1. Define stale and duplicate rules with the "client".
2. Write the batch class: query, process in chunks, finish with a summary.
3. Implement archiving to an Archive object and soft deletion.
4. Implement merging of exact duplicates with Database.merge.
5. Schedule the job weekly with a Schedulable class.
6. Write tests with 500 records, including failures.
7. Email the summary to the admin.

**Deliverables.** Repository, tests and a sample summary email.

**Stretch goals.** Add a dry-run mode that only reports what would change.

### T6-11 Agentforce agent for case triage

*Phase 2 · Salesforce developer lane · AI-Assisted Engineering, including Agentforce · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Support teams want an AI agent that reads incoming cases, classifies them, suggests a response from knowledge articles and routes them, with a human approving before anything is sent. Build it with Agentforce in a developer org and measure how often it is right.

**Implementation guidelines**

- Keep a human approval step before any customer-facing action.
- Ground answers in knowledge articles, and define what the agent must not do.
- Test with a labelled set of cases and record accuracy.

**Tech stack.** Agentforce in an Agentforce-enabled Developer Edition org (Salesforce offers a free sign-up), Agent Builder topics and actions, Flow and Apex actions, Knowledge; Claude Code or similar for the Apex parts

**Step-by-step**

1. Create 30 knowledge articles and 60 labelled sample cases.
2. Define the agent's topics, instructions and guardrails.
3. Add actions: classify (Flow), find articles, draft reply, route (Apex).
4. Add the human approval step before sending.
5. Test on the labelled cases and record classification and routing accuracy.
6. Improve instructions and actions; re-test.
7. Write a short note on limits and risks for a client.

**Deliverables.** Org configuration screenshots, action code, the test sheet with accuracy and a risk note.

**Stretch goals.** Add a summary of each case's history for the agent handling an escalation.

### T6-12 ServiceNow incident management configuration

*Phase 2 · ServiceNow lane · Administration · Foundation · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A college IT team is moving help-desk tickets into ServiceNow. Configure incident management end to end: categories, assignment rules, priority matrix, SLAs, notifications and a report showing performance.

**Implementation guidelines**

- Use the platform's standard features before customising; follow ITIL incident practice.
- Derive priority from impact and urgency with the priority lookup.
- Test SLAs with realistic timings and pause conditions.

**Tech stack.** ServiceNow personal developer instance (free), Incident application, Assignment Rules, SLA Definitions, Notifications, Reports and dashboards

**Step-by-step**

1. Request a personal developer instance and explore the incident form.
2. Configure categories and subcategories for campus IT.
3. Create assignment groups and assignment rules by category.
4. Define response and resolution SLAs by priority, with pause on "Awaiting user".
5. Configure notifications for assignment, breach warning and resolution.
6. Create 40 test incidents and check routing and SLAs.
7. Build a dashboard: open by priority, SLA breaches and resolution time.

**Deliverables.** Update set export, configuration document and dashboard screenshots.

**Stretch goals.** Add a major-incident process with a communication template.

### T6-13 Service catalogue item with approvals in Flow Designer

*Phase 2 · ServiceNow lane · Administration and development · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Students request software licences and lab access by email. Build service catalogue items with variables, conditional fields, approvals and fulfilment tasks in Flow Designer, published on the Service Portal.

**Implementation guidelines**

- Reuse variable sets for common fields (requester, department).
- Use catalogue UI policies for conditional fields and client scripts only where policies cannot do it.
- Build approvals and tasks in Flow Designer, not legacy workflows.

**Tech stack.** ServiceNow Service Catalog, variables and variable sets, UI policies, Catalog Client Scripts, Flow Designer, Service Portal

**Step-by-step**

1. Design 2 items: software licence and lab access, with their variables.
2. Build the items, variable sets and UI policies.
3. Add a client script that validates a date range.
4. Build the flows: manager approval, then HoD approval for paid software, then fulfilment tasks.
5. Publish on the Service Portal and test as a student.
6. Test rejection and cancellation paths.
7. Export the update set and document the design.

**Deliverables.** Update set, flow screenshots and a test log.

**Stretch goals.** Add an order guide that bundles several items for new students.

### T6-14 Server-side scripting: business rules and script includes

*Phase 2 · ServiceNow lane · Development · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Some rules need scripting: preventing duplicate incidents for the same issue, calculating a custom score and checking a user's asset entitlement. Implement them with client scripts, business rules and reusable script includes, following ServiceNow best practice.

**Implementation guidelines**

- Put reusable logic in script includes; keep business rules short.
- Use GlideAjax for client-server calls; avoid synchronous getXMLWait.
- Choose before or after business rules deliberately and avoid current.update() in before rules.

**Tech stack.** ServiceNow scripting (GlideRecord, GlideAjax, business rules, script includes, client scripts, UI actions), Automated Test Framework (ATF)

**Step-by-step**

1. Write a script include with methods for duplicate check and score.
2. Call it from a before business rule to block duplicates with a message.
3. Call it from an after business rule to set a score on related records.
4. Write a client script with GlideAjax that shows the requester's open incidents.
5. Add a UI action that escalates an incident with confirmation.
6. Write ATF tests for the rules.
7. Document each script with its purpose and trigger.

**Deliverables.** Update set, scripts, ATF results and documentation.

**Stretch goals.** Build a scoped application to hold the logic instead of the global scope.

### T6-15 ServiceNow integrations: Scripted REST API and outbound REST

*Phase 2 · ServiceNow lane · Integrations and APIs · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The campus monitoring tool must open incidents in ServiceNow automatically, and ServiceNow must notify a chat channel when a priority-1 incident is opened. Build an inbound Scripted REST API and an outbound REST message with error handling.

**Implementation guidelines**

- Validate inbound payloads and map them to fields explicitly.
- Use a dedicated integration user with only the roles it needs.
- Log integration calls and handle failures with retries.

**Tech stack.** Scripted REST APIs, REST Message, the Table API, Postman, a webhook test endpoint (for example a request-inspector service or a mock server)

**Step-by-step**

1. Design the inbound payload and response.
2. Build the Scripted REST API resource that creates or updates an incident (deduplicating by alert id).
3. Secure it with basic authentication or OAuth for an integration user; test with Postman.
4. Build the outbound REST message to the webhook.
5. Trigger it from a business rule for priority-1 incidents, asynchronously.
6. Log calls and failures to a custom table.
7. Document with sequence diagrams.

**Deliverables.** Update set, Postman collection, logs and diagrams.

**Stretch goals.** Compare the Scripted REST API with the Table API and say when to use each.

### T6-16 Virtual Agent for password resets and knowledge deflection

*Phase 2 · ServiceNow lane · AI-Assisted Engineering, including Now Assist · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A third of campus IT tickets are password resets and "how do I" questions. Build a Virtual Agent conversation that answers from the knowledge base and guides a reset, and use Now Assist features where the instance has them, measuring how many tickets it would prevent.

**Implementation guidelines**

- Design the conversation for failure: always offer a hand-off to a human.
- Write knowledge articles in short, task-focused form.
- Measure deflection with a test set of real-style questions.

**Tech stack.** ServiceNow Virtual Agent Designer, Knowledge Management, Service Portal; Now Assist where available in the instance; an AI coding assistant for scripts

**Step-by-step**

1. Write 25 knowledge articles for the most common issues.
2. Design the conversation flow on paper, including hand-off.
3. Build the Virtual Agent topic with Topic Discovery and a knowledge search.
4. Build a guided password-reset flow with identity verification (simulated).
5. Add Now Assist summarisation or search if available, otherwise note what it would add.
6. Test with 50 sample questions and record answered, handed off and wrong.
7. Write a deflection estimate and an improvement plan.

**Deliverables.** Update set, conversation design, test sheet and a deflection report.

**Stretch goals.** Add feedback ratings and a report of unanswered questions.

### T6-17 Service-desk app for a sample client on Salesforce

*Capstone · Salesforce developer lane · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A mid-size electronics retailer wants Salesforce to run its customer service: cases from email and web, entitlements and SLAs, a console for agents, a warranty-check integration and management dashboards. Deliver it like a consulting team would.

**Implementation guidelines**

- Run a real discovery with the trainer as client and keep a requirements log.
- Prefer configuration; write code only where it is justified, and document why.
- Use source control and scratch orgs or sandboxes as in a real project.

**Tech stack.** Salesforce Developer Edition org, Service Cloud features available in it, Flow, Apex, LWC, Named Credentials, Salesforce DX, Git

**Step-by-step**

1. Discovery: interview the client, map processes and write user stories.
2. Design the solution: data model, automation, security, integration.
3. Configure Email-to-Case, Web-to-Case, queues, assignment and entitlements.
4. Build the automation (Flow, Apex) and the agent console with LWC.
5. Build the warranty-check integration (callout to a mock API).
6. Build reports and dashboards, run user acceptance testing with the client.
7. Present the solution and a go-live plan.

**Deliverables.** Org, repository, solution design document, UAT log and presentation.

**Stretch goals.** Add a customer self-service portal (Experience Cloud) if the org allows it.

### T6-18 Consulting case: discovery to working demo on Salesforce

*Capstone · Salesforce developer lane · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A non-profit or campus organisation (a real one, where possible) needs a better way to manage its volunteers, events and donations. Take the engagement from first meeting to a working Salesforce demo, with the documents a consulting firm would produce.

**Implementation guidelines**

- Separate the problem from the solution in discovery; do not demo the tool too early.
- Estimate effort and agree scope in writing.
- Show value with a demo built on the client's own example data.

**Tech stack.** Salesforce Developer Edition org, Flow, reports and dashboards, Apex or LWC where needed, slide software

**Step-by-step**

1. Run discovery sessions and document the current state.
2. Write the problem statement, goals, scope and assumptions.
3. Design the solution and estimate it.
4. Build the minimum viable product in the org.
5. Run a demo and capture feedback.
6. Iterate once and run user acceptance testing.
7. Deliver a final presentation with a roadmap and costs.

**Deliverables.** Discovery notes, scope document, solution design, the org, feedback log and presentation.

**Stretch goals.** Write a change-management and training plan for the client's staff.

### T6-19 Employee onboarding catalogue with approvals, flows and portal

*Capstone · ServiceNow lane · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** When a new employee joins, HR, IT and facilities each act separately and things are missed: no laptop, no access, no desk. Build an onboarding solution in ServiceNow where one request starts every task, tracks progress and shows the new joiner a portal checklist.

**Implementation guidelines**

- Build in a scoped application with a clear naming convention.
- Use Flow Designer subflows for reusable steps.
- Test with ATF and with role-based users.

**Tech stack.** ServiceNow personal developer instance, Service Catalog and order guides, Flow Designer, scoped application, Service Portal, ATF, update sets

**Step-by-step**

1. Discovery with the trainer as HR head; map the process across departments.
2. Design the data model (onboarding case, tasks, checklist items) and the roles.
3. Build the order guide and catalogue items.
4. Build the flows: approvals, parallel tasks for IT, HR and facilities, reminders and escalation.
5. Build the portal page with the new joiner's checklist and progress.
6. Build manager and HR dashboards.
7. Run UAT, write ATF tests and present with a go-live plan.

**Deliverables.** Scoped application or update sets, design document, ATF results, UAT log and presentation.

**Stretch goals.** Add an offboarding flow that reverses access on the last day.

### T6-20 Consulting case: facilities request app built with App Engine

*Capstone · ServiceNow lane · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A campus facilities office handles repair requests by phone and paper. Run a consulting engagement and deliver a working facilities request application in ServiceNow, with mobile-friendly request forms, technician assignment, parts tracking and reports.

**Implementation guidelines**

- Run discovery before building and agree scope in writing.
- Use App Engine Studio and low-code tools first, scripts only where needed.
- Measure success with agreed metrics (time to assign, time to fix).

**Tech stack.** ServiceNow App Engine Studio, tables, forms, Flow Designer, Service Portal, reports

**Step-by-step**

1. Interview the "client" and map the current process.
2. Write scope, user stories and success metrics.
3. Build the tables, forms and roles in App Engine Studio.
4. Build assignment by building and skill, and flows for status updates.
5. Build the request portal page and technician views.
6. Build reports and a dashboard on the agreed metrics.
7. Demo, collect feedback, iterate and present a roadmap.

**Deliverables.** Application, scope document, design notes, feedback log and presentation.

**Stretch goals.** Add preventive maintenance schedules that create requests automatically.

## T7 DSA, DevOps & Cloud

Cloud: AWS (default) · ~65 h.

> Cloud projects use AWS by default; the Azure equivalents are in the table at the front. Students may use Python or Java for the code.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T7-01 | Data structures library with benchmarks | Phase 1 · DSA, fundamentals to intermediate | Foundation | 10–12 h |
| T7-02 | Campus route finder with graph algorithms | Phase 1 · DSA, fundamentals to intermediate | Intermediate | 10–12 h |
| T7-03 | SQL lab: library database queries and indexing | Phase 1 · SQL and CS fundamentals | Foundation | 8–10 h |
| T7-04 | Linux server health monitor in Bash | Phase 1 · Linux and shell scripting | Foundation | 8–10 h |
| T7-05 | Automated backup and restore with retention | Phase 1 · Linux and shell scripting | Intermediate | 8–10 h |
| T7-06 | Team Git workflow with CI | Phase 1 · Git and CI fundamentals | Foundation | 6–8 h |
| T7-07 | Dockerise a three-tier application | Phase 1 · Docker | Intermediate | 10–12 h |
| T7-08 | Nginx reverse proxy and load balancer | Phase 1 · Docker | Intermediate | 8–10 h |
| T7-09 | Deploy on EC2 with least-privilege IAM | Phase 2 · Cloud deployment foundations | Foundation | 10–12 h |
| T7-10 | Containers on ECS Fargate with ECR and RDS | Phase 2 · Container registry and hosting | Intermediate | 12–15 h |
| T7-11 | Elastic Beanstalk with environments and rolling deployments | Phase 2 · Managed app platform and serverless | Intermediate | 10–12 h |
| T7-12 | Serverless file processor with Lambda and S3 | Phase 2 · Managed app platform and serverless | Intermediate | 10–12 h |
| T7-13 | CI/CD to AWS with OpenID Connect and image scanning | Phase 2 · CI/CD to the cloud | Advanced | 12–15 h |
| T7-14 | Observability with CloudWatch dashboards and alarms | Phase 2 · Monitoring and release practices | Intermediate | 10–12 h |
| T7-15 | LRU cache and rate limiter inside a live API | Phase 2 · Advanced DSA and mock coding rounds | Advanced | 10–12 h |
| T7-16 | AI-assisted infrastructure as code and pipeline debugging | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 10–12 h |
| T7-17 | Automated delivery pipeline for a microservice app | Capstone · DevOps and cloud | Capstone | 50–60 h |
| T7-18 | Blue-green deployment with alerts and an incident runbook | Capstone · DevOps and cloud | Capstone | 40–50 h |
| T7-19 | Event-driven file-processing system on serverless functions | Capstone · DevOps and cloud | Capstone | 40–50 h |
| T7-20 | Multi-environment platform with cost controls | Capstone · DevOps and cloud | Capstone | 40–50 h |

### T7-01 Data structures library with benchmarks

*Phase 1 · DSA, fundamentals to intermediate · Foundation · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Interviewers expect candidates to know how core data structures work inside, not only how to call them. Implement a library of dynamic array, singly and doubly linked list, stack, queue, hash map and binary heap, test it and benchmark it against the language's built-ins.

**Implementation guidelines**

- Write the interface and complexity of each operation before implementing it.
- Handle edge cases: empty structures, single elements, resizing, hash collisions.
- Do this without AI code generation; it is preparation for AI-off coding tests.

**Tech stack.** Python or Java, pytest or JUnit 5, timeit or JMH (optional), Matplotlib for charts

**Step-by-step**

1. Implement the dynamic array with amortised doubling and shrinking.
2. Implement both linked lists with insert, delete, reverse and find-middle.
3. Implement stack and queue on top of them.
4. Implement the hash map with chaining and resizing at a load factor of 0.75.
5. Implement a min-heap with push, pop and heapify.
6. Write tests for each operation and edge case.
7. Benchmark against built-ins for 10³ to 10⁶ elements and chart the results.

**Deliverables.** Repository, tests and a benchmark report explaining the curves.

**Stretch goals.** Add an LRU cache built from the hash map and doubly linked list.

### T7-02 Campus route finder with graph algorithms

*Phase 1 · DSA, fundamentals to intermediate · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** New students get lost on a large campus. Model the campus as a weighted graph of buildings and paths, and build a route finder that gives the shortest walking route, the route with fewest turns and the best order to visit several buildings.

**Implementation guidelines**

- Represent the graph as an adjacency list loaded from a file.
- Analyse the time complexity of each algorithm for your graph size.
- Write the core algorithms without AI code generation.

**Tech stack.** Python or Java, adjacency lists, BFS, Dijkstra with a priority queue, a small hand-made campus map

**Step-by-step**

1. Build a graph file of 40 locations and their paths with distances.
2. Implement BFS for the route with the fewest segments.
3. Implement Dijkstra for the shortest distance and reconstruct the path.
4. Handle closed paths (removed edges) and unreachable buildings.
5. Solve the best order for visiting 5 buildings by brute force over permutations, and note why it does not scale.
6. Build a command-line interface that prints routes step by step.
7. Test with known shortest paths.

**Deliverables.** Repository, map file, tests and a complexity note.

**Stretch goals.** Add A* search with straight-line distance as the heuristic and compare the nodes explored.

### T7-03 SQL lab: library database queries and indexing

*Phase 1 · SQL and CS fundamentals · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Design a library database, load realistic data and answer 20 questions of increasing difficulty in SQL, then make the slowest queries fast with indexes and explain why.

**Implementation guidelines**

- Normalise to third normal form and justify any denormalisation.
- Use joins, GROUP BY with HAVING, subqueries, CTEs and window functions across the 20 questions.
- Read the query plan before and after adding each index.

**Tech stack.** PostgreSQL or MySQL, DBeaver, EXPLAIN / EXPLAIN ANALYZE

**Step-by-step**

1. Design the schema (books, authors, members, loans, fines) and draw the ER diagram.
2. Create tables with keys and constraints.
3. Generate 100,000 loans with a script.
4. Answer 20 questions from simple selects to ranking queries.
5. Find the 3 slowest queries with EXPLAIN ANALYZE.
6. Add indexes and compare plans and times.
7. Write up when an index helps and when it does not.

**Deliverables.** SQL scripts, ER diagram and an indexing report.

**Stretch goals.** Add a transaction-isolation demo with two sessions.

### T7-04 Linux server health monitor in Bash

*Phase 1 · Linux and shell scripting · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** An operations team needs early warning when servers run low on disk, memory or CPU, or when key services stop. Write a Bash monitoring script that checks health, logs results, alerts on thresholds and runs on a schedule.

**Implementation guidelines**

- Use set -euo pipefail, functions and quoted variables; pass shellcheck with no warnings.
- Read thresholds from a configuration file.
- Log in a parseable format with timestamps and rotate logs.

**Tech stack.** Ubuntu Linux, Bash, cron, systemd, standard tools (df, free, top or vmstat, ss, journalctl), shellcheck

**Step-by-step**

1. List the checks: disk usage per mount, memory, load average, failed systemd units, listening ports.
2. Write a function per check that returns OK, WARN or CRIT.
3. Read thresholds from a config file with defaults.
4. Write results to a log file and to the console in colour.
5. Send an alert (email or a webhook) when a check is CRIT.
6. Schedule with cron every 5 minutes and configure logrotate.
7. Test by filling a disk and stopping a service on purpose in a VM.

**Deliverables.** Repository, config file, sample logs and a test record.

**Stretch goals.** Turn it into a systemd timer and service with a status summary command.

### T7-05 Automated backup and restore with retention

*Phase 1 · Linux and shell scripting · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A small team's application files and database are not backed up, and nobody has ever tested a restore. Build a backup script with compression, checksums, retention rules and a tested restore procedure.

**Implementation guidelines**

- Name backups with timestamps and verify each with a checksum.
- Keep 7 daily, 4 weekly and 3 monthly backups and delete older ones safely.
- A backup that has not been restored is not a backup: test the restore.

**Tech stack.** Bash, tar, gzip, sha256sum, rsync, cron, pg_dump or mysqldump

**Step-by-step**

1. Write the backup of a directory and a database dump.
2. Compress, checksum and record a manifest.
3. Implement the retention rules with a dry-run option.
4. Copy backups to a second location with rsync.
5. Write the restore script that verifies the checksum first.
6. Schedule with cron and log each run.
7. Run a restore drill into a fresh directory and database and record the time taken.

**Deliverables.** Repository, runbook and the restore-drill record.

**Stretch goals.** Encrypt backups with gpg before copying them off the machine.

### T7-06 Team Git workflow with CI

*Phase 1 · Git and CI fundamentals · Foundation · 6–8 h · Team of 3–4 · AI: explain only, no generated code*

**Problem statement.** Teams lose work to bad merges and broken main branches. In a team of 3 or 4, run a small project with a branching strategy, pull request reviews, protected branches, conventional commits and a CI pipeline that lints and tests every change.

**Implementation guidelines**

- Protect main: require a passing CI run and one review before merge.
- Use short-lived feature branches and small pull requests.
- Write commit messages in the conventional format (feat:, fix:, docs:).

**Tech stack.** Git, GitHub (branch protection, pull requests, Issues, Projects), GitHub Actions, a linter and test framework for your language

**Step-by-step**

1. Create the repository, issue templates and a project board.
2. Agree the branching strategy and write it in CONTRIBUTING.md.
3. Add a GitHub Actions workflow for lint and tests.
4. Each member delivers 3 features through pull requests with reviews.
5. Create and resolve a merge conflict deliberately.
6. Revert a bad commit and tag a release with notes.
7. Write a short retrospective.

**Deliverables.** Repository with history, pull requests, workflow runs, release and retrospective.

**Stretch goals.** Add automated release notes and semantic versioning.

### T7-07 Dockerise a three-tier application

*Phase 1 · Docker · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A web application with a front end, an API and a database takes a day to set up on each new laptop. Containerise all three tiers so the whole stack starts with one command, and make the images small and secure.

**Implementation guidelines**

- Use multi-stage builds and slim base images; run as a non-root user.
- Keep configuration in environment variables and data in named volumes.
- Add health checks and start-up ordering.

**Tech stack.** Docker, Docker Compose, Nginx, a sample app (trainer-provided or your own), PostgreSQL, Trivy

**Step-by-step**

1. Write a Dockerfile for the API with a multi-stage build.
2. Build the front end and serve it from Nginx in its own image.
3. Write the Compose file with the API, front end, database, a network and volumes.
4. Add health checks and depends_on conditions.
5. Compare image sizes before and after optimisation.
6. Scan the images with Trivy and fix high-severity findings.
7. Document start-up, reset and common problems.

**Deliverables.** Repository, Compose file, image-size table and scan report.

**Stretch goals.** Add a Compose profile for development with hot reload.

### T7-08 Nginx reverse proxy and load balancer

*Phase 1 · Docker · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** One API container cannot handle the load, and users need HTTPS. Put Nginx in front of three API containers as a reverse proxy and load balancer with TLS, health checks, rate limiting and caching, and show how it behaves when an instance fails.

**Implementation guidelines**

- Configure upstreams and test round-robin and least-connections balancing.
- Terminate TLS at Nginx and redirect HTTP to HTTPS.
- Add rate limiting and caching headers deliberately, with a reason for each setting.

**Tech stack.** Nginx, Docker Compose, a small API, OpenSSL (self-signed certificates), curl, ab or hey

**Step-by-step**

1. Run three API containers that return their instance id.
2. Configure Nginx as the reverse proxy with an upstream block.
3. Create a self-signed certificate and enable HTTPS.
4. Add rate limiting on the login endpoint.
5. Add caching for a static endpoint.
6. Stop one API container under load and observe the failover.
7. Load-test and report the results.

**Deliverables.** Repository, Nginx config with comments and a test report.

**Stretch goals.** Add access logs in JSON and a small log summary script.

### T7-09 Deploy on EC2 with least-privilege IAM

*Phase 2 · Cloud deployment foundations · Foundation · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Deploy the containerised API to a single EC2 instance the right way: in a properly configured network, reachable only on the ports it needs, with an IAM role instead of access keys, and with a start-up script that makes the server reproducible.

**Implementation guidelines**

- Set an AWS budget alert before creating anything and tag every resource.
- Open only ports 80 and 443 to the internet; use Session Manager instead of SSH where possible.
- Give the instance an IAM role with the minimum permissions it needs.

**Tech stack.** AWS (VPC, subnets, security groups, EC2, IAM roles, user data, Systems Manager Session Manager), AWS CLI

**Step-by-step**

1. Create a budget alert and an IAM user or Identity Center access for yourself with MFA.
2. Create (or use the default) VPC with a public subnet and a security group.
3. Write a user-data script that installs Docker and starts the app.
4. Launch the instance with the IAM role and the script.
5. Connect with Session Manager and check the logs.
6. Terminate and relaunch to prove the server is reproducible.
7. Document the network and permissions, and clean up.

**Deliverables.** Scripts, an architecture diagram, an IAM policy document and a teardown checklist.

**Stretch goals.** Put the instance in an Auto Scaling group of one so it heals itself.

### T7-10 Containers on ECS Fargate with ECR and RDS

*Phase 2 · Container registry and hosting · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Move the API from a single server to managed containers: images in ECR, tasks on ECS Fargate behind an Application Load Balancer, a PostgreSQL database on RDS in private subnets, and secrets in Secrets Manager.

**Implementation guidelines**

- Put the database in private subnets reachable only from the tasks' security group.
- Inject secrets into the task definition from Secrets Manager.
- Tag images with the Git commit, never only latest.

**Tech stack.** Amazon ECR, Amazon ECS (Fargate), Application Load Balancer, Amazon RDS, AWS Secrets Manager, CloudWatch Logs, AWS CLI

**Step-by-step**

1. Create the ECR repository and push the image.
2. Create the RDS instance in private subnets with the smallest class.
3. Store the database credentials in Secrets Manager.
4. Write the task definition with CPU, memory, port, secrets and log configuration.
5. Create the ECS service behind an Application Load Balancer with health checks.
6. Deploy a new version and watch the rolling update.
7. Record costs and tear everything down.

**Deliverables.** Task definition, scripts, architecture diagram and cost note.

**Stretch goals.** Add service auto scaling on CPU and test it.

### T7-11 Elastic Beanstalk with environments and rolling deployments

*Phase 2 · Managed app platform and serverless · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A team wants to deploy without managing servers or containers. Run the application on Elastic Beanstalk with separate staging and production environments, environment-specific configuration, rolling deployments and health monitoring.

**Implementation guidelines**

- Keep the database outside the Beanstalk environment so it survives environment rebuilds.
- Store configuration as environment properties, not in the bundle.
- Use rolling with additional batch, or immutable deployments, to avoid downtime.

**Tech stack.** AWS Elastic Beanstalk, EB CLI, .ebextensions or platform hooks, CloudWatch, Amazon RDS (decoupled)

**Step-by-step**

1. Initialise the application with the EB CLI.
2. Create staging and production environments.
3. Configure environment properties and health checks.
4. Deploy a version and promote it from staging to production.
5. Switch the deployment policy and deploy again, measuring downtime with a ping script.
6. Read the enhanced health dashboard and logs.
7. Clean up both environments.

**Deliverables.** Configuration files, a deployment log, a downtime measurement and screenshots.

**Stretch goals.** Swap environment URLs to perform a blue-green release.

### T7-12 Serverless file processor with Lambda and S3

*Phase 2 · Managed app platform and serverless · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Partners upload CSV order files several times a day. Build a serverless pipeline: an upload to S3 triggers a Lambda function that validates and transforms the file, writes the clean output to another prefix, and records results, at almost no cost when idle.

**Implementation guidelines**

- Give the function an execution role that can read only the input prefix and write only the output prefix.
- Make processing idempotent so a retried event does not duplicate output.
- Move bad files to a rejected prefix with the reason.

**Tech stack.** Amazon S3 (event notifications), AWS Lambda (Python or Java), IAM, CloudWatch Logs, AWS SAM or the console

**Step-by-step**

1. Create the bucket and prefixes (incoming, processed, rejected).
2. Write the function: read, validate, transform, write.
3. Configure the S3 event trigger for the incoming prefix.
4. Add structured logging and a dead-letter queue for failures.
5. Test with good, bad and very large files; note timeouts and memory.
6. Define everything in AWS SAM so it can be redeployed.
7. Measure cost per thousand files and clean up.

**Deliverables.** SAM template, function code, test files, logs and a cost note.

**Stretch goals.** Add an SNS email notification for rejected files.

### T7-13 CI/CD to AWS with OpenID Connect and image scanning

*Phase 2 · CI/CD to the cloud · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Deployments are manual and someone keeps long-lived AWS keys in a repository secret. Build a GitHub Actions pipeline that tests, builds, scans and deploys to ECS using OpenID Connect, with a manual approval for production.

**Implementation guidelines**

- Trust only your repository and branch in the IAM role's OIDC trust policy.
- Fail the pipeline on high or critical vulnerabilities.
- Deploy the same image to staging and production; never rebuild between them.

**Tech stack.** GitHub Actions (environments, reusable workflows), AWS IAM OIDC provider, Amazon ECR, Amazon ECS, Trivy

**Step-by-step**

1. Create the OIDC identity provider and a deploy role with least privilege.
2. Write the CI job: lint, test, build the image.
3. Scan the image with Trivy and fail on high or critical findings.
4. Push to ECR with the commit SHA tag.
5. Deploy to staging automatically and run smoke tests.
6. Deploy to production after a manual approval in a GitHub environment.
7. Show a failed scan blocking a release.

**Deliverables.** Workflow files, the IAM trust policy, run screenshots and a pipeline diagram.

**Stretch goals.** Add automatic rollback when smoke tests fail after deployment.

### T7-14 Observability with CloudWatch dashboards and alarms

*Phase 2 · Monitoring and release practices · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** When the API slows down, the team learns it from users. Instrument the service and build CloudWatch dashboards, log queries and alarms so problems are noticed and diagnosed before users complain.

**Implementation guidelines**

- Monitor the four golden signals: latency, traffic, errors and saturation.
- Alert on symptoms users feel, not on every metric.
- Log in JSON with a request id so one request can be traced.

**Tech stack.** Amazon CloudWatch (metrics, custom metrics, Logs Insights, alarms, dashboards), Amazon SNS, structured JSON logging

**Step-by-step**

1. Add structured JSON logging with request ids and latency to the API.
2. Publish a custom metric (for example orders placed).
3. Write Logs Insights queries for errors and p95 latency by endpoint.
4. Build a dashboard for the golden signals.
5. Create alarms for high error rate and latency, notifying by SNS email.
6. Inject faults (errors, slow responses) and check the alarms fire.
7. Write a short runbook for each alarm.

**Deliverables.** Dashboard JSON, queries, alarm definitions, runbooks and fault-test evidence.

**Stretch goals.** Add a synthetic canary that checks the login page every 5 minutes.

### T7-15 LRU cache and rate limiter inside a live API

*Phase 2 · Advanced DSA and mock coding rounds · Advanced · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Two classic interview questions are also real infrastructure: an LRU cache and a rate limiter. Implement both from scratch, prove their complexity, then use them in the deployed API and measure the effect.

**Implementation guidelines**

- Write the core algorithms without AI code generation and explain their complexity.
- Make them thread-safe and test concurrent access.
- Measure before and after in the real service.

**Tech stack.** Python or Java, a hash map and doubly linked list, a token-bucket algorithm, pytest or JUnit, a load tool (hey or k6)

**Step-by-step**

1. Implement the LRU cache with O(1) get and put.
2. Implement a token-bucket rate limiter per client.
3. Test both, including capacity, eviction order and refill timing.
4. Add thread safety and a concurrency test.
5. Use the cache for an expensive endpoint and the limiter for login.
6. Load-test before and after and report latency and rejected requests.
7. Practise explaining both in a 10-minute mock interview.

**Deliverables.** Repository, tests, load-test report and a mock-interview recording.

**Stretch goals.** Implement a sliding-window rate limiter and compare it with the token bucket.

### T7-16 AI-assisted infrastructure as code and pipeline debugging

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** AI agents can write infrastructure code and read failed pipeline logs quickly, but their mistakes can be expensive or insecure. Use an AI coding agent to turn your manual AWS set-up into CloudFormation and to debug broken pipelines, reviewing every change for security and cost.

**Implementation guidelines**

- Review every generated IAM policy for wildcards and every resource for size and cost.
- Validate templates with cfn-lint and deploy to a test stack first.
- Keep an AI log of prompts, accepted and rejected changes, and the reasons.

**Tech stack.** Claude Code, Codex or Google Antigravity; AWS CloudFormation (or AWS SAM); cfn-lint; GitHub Actions

**Step-by-step**

1. Ask the agent to draft a CloudFormation template for the ECS service from your notes.
2. Review it: least privilege, security groups, encryption, instance sizes.
3. Lint, deploy to a test stack, fix errors with the agent and record each fix.
4. Break the pipeline on purpose in 3 ways (bad secret, failing test, wrong image tag).
5. Give the agent the logs and compare its diagnosis with yours.
6. Delete the stacks and check that nothing is left running.
7. Write rules a team should follow when using AI for infrastructure.

**Deliverables.** Templates, AI log, debugging record and the team rules.

**Stretch goals.** Add a drift-detection check after deployment.

### T7-17 Automated delivery pipeline for a microservice app

*Capstone · DevOps and cloud · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A product team ships a three-service application by hand once a month. Build them a delivery platform: every merge is built, tested, scanned, deployed to staging, verified, promoted to production on AWS, monitored, and rolled back automatically if health checks fail.

**Implementation guidelines**

- Define all infrastructure as code; nothing is created by hand.
- Use the same images in every environment.
- Make rollback automatic and test it.

**Tech stack.** GitHub Actions, Docker, Amazon ECR, Amazon ECS (Fargate), RDS, CloudFormation or SAM, CloudWatch, Trivy, OpenID Connect

**Step-by-step**

1. Agree the architecture, environments and quality gates.
2. Containerise the three services and write their tests.
3. Define infrastructure for staging and production.
4. Build pipelines per service with tests, scans and deployments.
5. Add smoke tests and automatic rollback on failure.
6. Add dashboards, alarms and runbooks.
7. Demo a release, a blocked release and a rollback; tear down and report costs.

**Deliverables.** Repository, pipeline runs, architecture diagram, runbooks, cost report and presentation.

**Stretch goals.** Add canary deployments with a gradual traffic shift.

### T7-18 Blue-green deployment with alerts and an incident runbook

*Capstone · DevOps and cloud · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An exam-results portal cannot go down on results day. Build a blue-green release process for it on AWS, with monitoring, alerts and a written incident response, then run a live incident drill.

**Implementation guidelines**

- Switch traffic only after the green environment passes health and smoke checks.
- Keep blue running until green is proven, so switching back takes seconds.
- Write the runbook before the drill and improve it afterwards.

**Tech stack.** AWS (Application Load Balancer with two target groups, ECS or EC2 Auto Scaling, CloudWatch, SNS), GitHub Actions, a load tool

**Step-by-step**

1. Build the portal (or use a provided one) and containerise it.
2. Create blue and green environments behind one load balancer.
3. Automate deploy-to-idle, verify and switch in the pipeline.
4. Build dashboards and alarms for errors and latency.
5. Write the incident runbook with roles and communication templates.
6. Run a drill: release a faulty version under load, detect, switch back, write a post-incident review.
7. Present the process and the drill results.

**Deliverables.** Repository, runbook, drill timeline, post-incident review and presentation.

**Stretch goals.** Add a status page updated automatically from alarms.

### T7-19 Event-driven file-processing system on serverless functions

*Capstone · DevOps and cloud · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An admissions office receives thousands of scanned documents during admission season. Build a serverless system that accepts uploads, extracts metadata, checks for missing documents, notifies applicants and scales automatically, costing almost nothing out of season.

**Implementation guidelines**

- Decouple stages with queues so a slow step does not block uploads.
- Make every function idempotent and send failures to dead-letter queues.
- Load-test with realistic volumes and report the cost.

**Tech stack.** Amazon S3, AWS Lambda, Amazon SQS, Amazon SNS or SES sandbox, Amazon DynamoDB or RDS, API Gateway, AWS SAM, CloudWatch

**Step-by-step**

1. Design the event flow and data model.
2. Build the upload API with presigned S3 URLs.
3. Build the processing functions: validate, extract metadata, update status.
4. Build the completeness check and notifications.
5. Add dead-letter queues, alarms and a reprocessing tool.
6. Load-test with 5,000 files and measure time and cost.
7. Present the architecture and the results.

**Deliverables.** SAM templates, code, load-test report, cost report and presentation.

**Stretch goals.** Add text extraction with Amazon Textract on a few sample documents.

### T7-20 Multi-environment platform with cost controls

*Capstone · DevOps and cloud · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A start-up's AWS bill keeps surprising it and its environments have drifted apart. Build dev, staging and production environments from one set of templates, with tagging, budgets, scheduled shutdown of non-production resources and a monthly cost report.

**Implementation guidelines**

- Parameterise one template set for all environments; differences live in parameter files.
- Tag everything with environment, owner and project, and report costs by tag.
- Stop non-production resources outside working hours automatically.

**Tech stack.** AWS CloudFormation or SAM, AWS Budgets, Cost Explorer, Lambda with EventBridge schedules, tagging policies, GitHub Actions

**Step-by-step**

1. Write the templates and parameter files for the three environments.
2. Deploy all three from the pipeline.
3. Add tags and activate cost-allocation tags.
4. Set budgets with alerts per environment.
5. Write a scheduled Lambda that stops and starts non-production resources.
6. Produce a cost report by environment and service and propose savings.
7. Present the platform and the savings.

**Deliverables.** Templates, pipeline, scheduler code, cost report and presentation.

**Stretch goals.** Add a drift-detection job that reports manual changes.

## T8 Cybersecurity & Secure Cloud

Cloud: Azure or AWS · 25 h.

> Every offensive technique in these projects is practised only on lab machines the student owns or is given (for example Metasploitable, DVWA, OWASP Juice Shop or a cyber range), never on college, public or third-party systems. Students sign a rules-of-engagement form before Phase 2. Cloud projects use Azure or AWS, whichever the batch chose.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T8-01 | Protocol analysis with Wireshark | Phase 1 · Networking | Foundation | 6–8 h |
| T8-02 | Network reconnaissance report with Nmap | Phase 1 · Networking | Foundation | 6–8 h |
| T8-03 | Linux hardening audit script | Phase 1 · Linux and scripting | Intermediate | 8–10 h |
| T8-04 | Port scanner and banner grabber in Python | Phase 1 · Linux and scripting | Intermediate | 8–10 h |
| T8-05 | Password security: cracking lab hashes and writing a policy | Phase 1 · Security fundamentals | Foundation | 6–8 h |
| T8-06 | Brute-force detection from authentication logs | Phase 1 · Security fundamentals | Intermediate | 8–10 h |
| T8-07 | SIEM set-up with detection rules | Phase 1 · SOC operations and SIEM | Intermediate | 10–12 h |
| T8-08 | Phishing email analysis and indicator extraction | Phase 1 · SOC operations and SIEM | Foundation | 6–8 h |
| T8-09 | Web application VAPT on OWASP Juice Shop | Phase 2 · Vulnerability assessment and penetration testing | Intermediate | 15–18 h |
| T8-10 | Vulnerability management with OpenVAS | Phase 2 · Vulnerability assessment and penetration testing | Intermediate | 10–12 h |
| T8-11 | Exploitation and post-exploitation in a lab | Phase 2 · Vulnerability assessment and penetration testing | Advanced | 12–15 h |
| T8-12 | Cloud security audit of a misconfigured account | Phase 2 · Securing cloud deployments | Intermediate | 12–15 h |
| T8-13 | Secure baseline for a cloud web application | Phase 2 · Securing cloud deployments | Advanced | 12–15 h |
| T8-14 | Incident response playbook and GRC risk register | Phase 2 · GRC and incident response | Intermediate | 10–12 h |
| T8-15 | Threat hunting with MITRE ATT&CK | Phase 2 · GRC and incident response | Advanced | 10–12 h |
| T8-16 | AI log triage and prompt-injection testing of an AI agent | Phase 2 · AI-Assisted Engineering: AI log triage and the security of AI agents | Advanced | 10–12 h |
| T8-17 | Build a small SOC | Capstone · Cybersecurity | Capstone | 50–60 h |
| T8-18 | VAPT engagement with a client-ready report | Capstone · Cybersecurity | Capstone | 50–60 h |
| T8-19 | Secure-by-default cloud deployment with an audit report | Capstone · Cybersecurity | Capstone | 50–60 h |
| T8-20 | Design and run a mini capture-the-flag event | Capstone · Cybersecurity | Capstone | 40–50 h |

### T8-01 Protocol analysis with Wireshark

*Phase 1 · Networking · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Security analysts must read network traffic fluently. Capture and analyse your own lab traffic for DNS, HTTP, HTTPS (TLS handshake), DHCP and ARP, and explain what an attacker on the same network could and could not see.

**Implementation guidelines**

- Capture only traffic on your own lab machines.
- Use display filters (dns, http, tls.handshake, arp) and follow streams.
- Explain each protocol at the packet level, mapped to the OSI and TCP/IP models.

**Tech stack.** Wireshark, tcpdump, a lab VM network, curl, dig

**Step-by-step**

1. Set up two lab VMs on an isolated network.
2. Capture a DHCP lease and an ARP exchange and explain each packet.
3. Capture DNS lookups and identify query types and responses.
4. Capture an HTTP login on a lab site and show the credentials in clear text.
5. Capture the same login over HTTPS and explain the TLS handshake and what remains visible (SNI, IP addresses, sizes).
6. Simulate ARP spoofing in the lab and show it in the capture.
7. Write a report with annotated screenshots.

**Deliverables.** Capture files (lab only) and an annotated report.

**Stretch goals.** Write Wireshark display filters for 5 suspicious patterns.

### T8-02 Network reconnaissance report with Nmap

*Phase 1 · Networking · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Before defending a network you must know what is on it. Scan a lab network with Nmap, identify hosts, open ports, services and versions, and write a short report that a system administrator could act on.

**Implementation guidelines**

- Scan only lab networks, and record the scope and time of each scan.
- Compare scan types (SYN, TCP connect, UDP, version detection) and their noise.
- Prioritise findings by risk, not by count.

**Tech stack.** Nmap, Zenmap (optional), Metasploitable 2 or 3, other lab VMs, Kali Linux

**Step-by-step**

1. Define the scope and rules of engagement for the lab network.
2. Run host discovery and list live hosts.
3. Run port scans and version detection; save output in XML.
4. Run selected NSE scripts for safe enumeration (for example smb-os-discovery, http-title).
5. Map services to known vulnerabilities from public advisories.
6. Rate each finding (high, medium, low) with reasons.
7. Write a 3-page report with recommendations.

**Deliverables.** Scan outputs and the report.

**Stretch goals.** Parse the Nmap XML with Python into a table and compare two scans.

### T8-03 Linux hardening audit script

*Phase 1 · Linux and scripting · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** New Linux servers are deployed with default settings that attackers know well. Write a Bash script that audits a server against a hardening checklist based on the CIS benchmark and reports pass or fail with fixes, then harden a VM and re-audit it.

**Implementation guidelines**

- Audit first and change nothing; offer fixes separately.
- Cover accounts, SSH, file permissions, services, firewall, updates and logging.
- Make the output machine-readable (CSV or JSON) as well as human-readable.

**Tech stack.** Ubuntu Linux, Bash, shellcheck, the CIS Ubuntu Benchmark (free PDF), Lynis for comparison

**Step-by-step**

1. Choose 25 checks from the CIS benchmark and write each as a function.
2. Check SSH settings (root login, password authentication, protocol).
3. Check users with UID 0, empty passwords and password ageing.
4. Check world-writable files, SUID binaries and unneeded services.
5. Check the firewall (ufw) and automatic updates.
6. Run on a default VM, harden it and re-run; compare scores.
7. Compare your results with Lynis.

**Deliverables.** Script, before-and-after reports and a hardening guide.

**Stretch goals.** Add a fix mode with confirmation for each change.

### T8-04 Port scanner and banner grabber in Python

*Phase 1 · Linux and scripting · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Understand how scanners work by building one. Write a Python tool that scans TCP ports concurrently, grabs service banners and reports results, then compare its accuracy and speed with Nmap on the lab network.

**Implementation guidelines**

- Use only on lab hosts; refuse targets outside a configured allow-list.
- Use timeouts and a thread pool; handle refused and filtered ports differently.
- Write clean, tested code with a command-line interface.

**Tech stack.** Python 3 (socket, concurrent.futures, argparse), Metasploitable lab VM, Nmap for comparison

**Step-by-step**

1. Implement a TCP connect scan for one port with a timeout.
2. Scan a range concurrently with a thread pool.
3. Grab banners from open ports and send a probe for HTTP.
4. Add an allow-list check and argument parsing.
5. Output results as a table and as JSON.
6. Compare results and timing with Nmap.
7. Explain why a SYN scan needs raw sockets and root.

**Deliverables.** Repository, tests and a comparison report.

**Stretch goals.** Add service guessing from banners with a small signature file.

### T8-05 Password security: cracking lab hashes and writing a policy

*Phase 1 · Security fundamentals · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Weak passwords and weak hashing still cause many breaches. Crack a set of lab password hashes with different algorithms, measure how storage choices change the effort, and write a password policy grounded in the results and current NIST guidance.

**Implementation guidelines**

- Use only lab-generated hashes, never real ones.
- Compare unsalted MD5, salted SHA-256 and bcrypt with the same passwords.
- Base the policy on evidence and NIST guidance (length, breached-password checks, no forced periodic change).

**Tech stack.** Kali Linux, Hashcat or John the Ripper, the rockyou wordlist, Python (hashlib, bcrypt), NIST SP 800-63B

**Step-by-step**

1. Generate 50 passwords of varying strength and hash them three ways with Python.
2. Crack each set with a dictionary attack, then with rules.
3. Record cracked counts and time per algorithm.
4. Explain salting, key stretching and why bcrypt resists cracking.
5. Write a password policy and a storage standard for developers.
6. Demonstrate checking passwords against a breached list (k-anonymity API or offline list).
7. Present results in a table and a one-page policy.

**Deliverables.** Scripts, results table and the policy.

**Stretch goals.** Add multi-factor authentication recommendations by user type.

### T8-06 Brute-force detection from authentication logs

*Phase 1 · Security fundamentals · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A server's logs show thousands of failed logins a day, and nobody knows which matter. Write a Python tool that parses SSH authentication logs, detects brute-force and password-spraying patterns, and produces alerts with evidence.

**Implementation guidelines**

- Define detection rules precisely (for example more than 10 failures from one IP in 5 minutes).
- Distinguish brute force (one user, many passwords) from spraying (many users, few passwords).
- Report evidence: time window, counts and sample lines.

**Tech stack.** Python (re, collections, datetime), Linux auth.log samples (generated in the lab with Hydra against your own VM), pytest

**Step-by-step**

1. Generate attack traffic in the lab against your own VM and collect the logs.
2. Parse failed and successful logins with regular expressions.
3. Implement sliding-window detection per IP and per user.
4. Detect success after many failures (likely compromise) as high severity.
5. Output alerts as JSON and a summary table.
6. Test with crafted log samples.
7. Compare with fail2ban's behaviour.

**Deliverables.** Repository, tests, sample logs and alerts.

**Stretch goals.** Enrich IPs with country from an offline GeoIP database.

### T8-07 SIEM set-up with detection rules

*Phase 1 · SOC operations and SIEM · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A security operations centre depends on its SIEM. Set up a SIEM in the lab, collect logs from Linux and Windows machines, write detection rules for common attacks, and triage the alerts they raise.

**Implementation guidelines**

- Collect the right logs: authentication, process creation (Sysmon), privilege changes.
- Write rules with clear names, severity and a mapping to MITRE ATT&CK.
- Tune rules to cut false positives, and record what you changed.

**Tech stack.** Wazuh (free) or Splunk Free, or Microsoft Sentinel with student credits; lab Linux and Windows VMs; Sysmon on Windows

**Step-by-step**

1. Install the SIEM and agents on two VMs.
2. Install Sysmon with a community configuration on Windows.
3. Write 6 rules: brute force, new admin user, suspicious PowerShell, service creation, log clearing, off-hours login.
4. Simulate each attack in the lab and confirm the alert.
5. Tune rules that fire on normal activity.
6. Build a dashboard of alerts by severity and host.
7. Write a triage note for each alert type.

**Deliverables.** Rule definitions, screenshots, the dashboard and triage notes.

**Stretch goals.** Use Atomic Red Team tests to simulate more techniques.

### T8-08 Phishing email analysis and indicator extraction

*Phase 1 · SOC operations and SIEM · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Phishing is the most common way into organisations. Analyse a set of sample phishing emails safely, extract indicators of compromise, decide which are malicious, and write a Python tool that automates the extraction.

**Implementation guidelines**

- Never open attachments or click links outside an isolated VM.
- Check headers: SPF, DKIM, DMARC results, Return-Path and Received chain.
- Defang indicators (hxxp, [.]) in reports.

**Tech stack.** Sample phishing .eml files (public training sets), a text editor, Python (email, re), an isolated VM, public reputation lookups where allowed

**Step-by-step**

1. Read the headers of 10 sample emails and trace their path.
2. Check authentication results and sender mismatches.
3. Extract URLs, domains, IPs and attachment hashes.
4. Write the Python extractor that outputs defanged indicators as CSV.
5. Classify each email (phishing, spam, legitimate) with reasons.
6. Write a user-awareness note with 5 warning signs from the samples.
7. Present one case as a SOC ticket.

**Deliverables.** Analysis notes, the extractor, the indicator list and the awareness note.

**Stretch goals.** Generate a SIEM rule or blocklist from the indicators.

### T8-09 Web application VAPT on OWASP Juice Shop

*Phase 2 · Vulnerability assessment and penetration testing · Intermediate · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Test a deliberately vulnerable web shop against the OWASP Top 10, confirm each vulnerability with evidence, and write findings developers can fix, the core work of a junior penetration tester.

**Implementation guidelines**

- Test only the local Juice Shop instance.
- For each finding record the endpoint, payload, evidence, impact, CVSS score and fix.
- Prefer manual confirmation over scanner output.

**Tech stack.** OWASP Juice Shop (Docker), Burp Suite Community, OWASP ZAP, Kali Linux, the OWASP Testing Guide

**Step-by-step**

1. Run Juice Shop locally and map the application with Burp's proxy.
2. Run a ZAP baseline scan and list candidate issues.
3. Test injection (SQL injection on login), broken authentication and cross-site scripting.
4. Test broken access control (viewing other users' baskets) and sensitive data exposure.
5. Test security misconfiguration and vulnerable components.
6. Score findings with CVSS v3.1 and write the fix for each.
7. Write a report with an executive summary and technical findings.

**Deliverables.** The VAPT report and Burp project notes.

**Stretch goals.** Fix two vulnerabilities in the source code and retest.

### T8-10 Vulnerability management with OpenVAS

*Phase 2 · Vulnerability assessment and penetration testing · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Organisations scan regularly but struggle to act on long reports. Scan a lab network with OpenVAS, remove false positives, prioritise by real risk and produce a remediation plan with owners and deadlines.

**Implementation guidelines**

- Prioritise by severity, exploitability (is it in the KEV catalogue?) and asset importance.
- Confirm a sample of findings manually and record false positives.
- Set remediation deadlines by priority (for example critical in 7 days).

**Tech stack.** Greenbone OpenVAS (Community Edition), lab VMs, CVSS, the CISA Known Exploited Vulnerabilities catalogue, a spreadsheet

**Step-by-step**

1. Install OpenVAS and configure scan targets for the lab.
2. Run authenticated and unauthenticated scans and compare them.
3. Export results and remove duplicates.
4. Confirm 5 findings manually and mark false positives.
5. Prioritise with severity, KEV status and asset value.
6. Write the remediation plan with owners, fixes and deadlines.
7. Patch two issues and rescan to verify.

**Deliverables.** Scan exports, the prioritised list, the remediation plan and verification evidence.

**Stretch goals.** Track vulnerability counts over 3 scans in a chart.

### T8-11 Exploitation and post-exploitation in a lab

*Phase 2 · Vulnerability assessment and penetration testing · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Understand how attackers move from a vulnerability to control of a system, so you can explain risk and design defences. Exploit lab machines with Metasploit, escalate privileges, document every step and map it to detections that would have caught it.

**Implementation guidelines**

- Work only on lab VMs and keep a timestamped activity log.
- For each step, note the ATT&CK technique and a detection or mitigation.
- Clean up after testing.

**Tech stack.** Kali Linux, Metasploit Framework, Metasploitable 2 or 3, linPEAS (lab only), the MITRE ATT&CK framework

**Step-by-step**

1. Enumerate the target and choose two vulnerable services.
2. Exploit them with Metasploit modules and get a shell.
3. Enumerate the system and escalate privileges (for example via a misconfigured SUID binary).
4. Demonstrate persistence in the lab and then remove it.
5. Map each step to ATT&CK and to the logs it produced.
6. Write detections or mitigations for each step.
7. Write the report: attack path, evidence, defences.

**Deliverables.** Activity log, report and an attack-path diagram.

**Stretch goals.** Repeat with the SIEM running and show which steps it detected.

### T8-12 Cloud security audit of a misconfigured account

*Phase 2 · Securing cloud deployments · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Most cloud breaches come from misconfiguration, not clever attacks. In a sandbox account, the trainer deploys a deliberately misconfigured environment (public storage, over-privileged identities, open security groups, logging off). Find every issue, prove the risk and fix it.

**Implementation guidelines**

- Use a dedicated sandbox account with a budget alert.
- Combine tool output with manual review of identities and policies.
- Fix with least privilege and verify each fix.

**Tech stack.** AWS (IAM, S3, EC2 security groups, CloudTrail, Security Hub or Prowler) or Azure (Entra ID, Storage, NSGs, Activity Log, Defender for Cloud), ScoutSuite or Prowler (open source)

**Step-by-step**

1. Run Prowler or ScoutSuite and export the findings.
2. Manually review identities, roles and policies for wildcards and unused access.
3. Check storage for public access and missing encryption.
4. Check network rules for 0.0.0.0/0 on management ports.
5. Check that audit logging is on and protected.
6. Fix each issue and re-run the tools.
7. Write an audit report with before-and-after evidence.

**Deliverables.** Tool reports, the audit report and remediation evidence.

**Stretch goals.** Write a policy (for example an AWS SCP or Azure Policy) that prevents one misconfiguration from recurring.

### T8-13 Secure baseline for a cloud web application

*Phase 2 · Securing cloud deployments · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Developers want to deploy a small web app to the cloud and ask the security team for "a secure default". Build and document a secure baseline: network isolation, least-privilege identities, secrets management, encryption, logging and alerting, and deploy the app on it.

**Implementation guidelines**

- Private subnets for data; only the load balancer is public.
- No long-lived keys; workloads use roles or managed identities.
- Every security control is checked by a test or a tool.

**Tech stack.** AWS (VPC, security groups, IAM roles, Secrets Manager, KMS, CloudTrail, CloudWatch, an Application Load Balancer with HTTPS) or the Azure equivalents

**Step-by-step**

1. Design the baseline architecture and controls.
2. Build the network with public and private subnets.
3. Deploy the app with an identity role and secrets from the secret store.
4. Enable encryption at rest and HTTPS in transit.
5. Enable audit logging and alerts for root or admin use and policy changes.
6. Verify each control with tools and manual tests.
7. Write the baseline as a checklist developers can follow.

**Deliverables.** Architecture diagram, configuration or templates, verification evidence and the checklist.

**Stretch goals.** Express the baseline as infrastructure as code.

### T8-14 Incident response playbook and GRC risk register

*Phase 2 · GRC and incident response · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A college's systems hold student records, and a ransomware attack would be serious. Write an incident response playbook for ransomware, run a tabletop exercise, and build a risk register and an ISO 27001 control mapping for the student-records system.

**Implementation guidelines**

- Follow the incident lifecycle: preparation, detection, containment, eradication, recovery, lessons learned.
- Include legal and regulatory duties (CERT-In reporting within 6 hours; DPDP obligations).
- Score risks by likelihood and impact and link each to controls.

**Tech stack.** NIST SP 800-61 (incident handling), ISO/IEC 27001:2022 Annex A, India's DPDP Act 2023 and CERT-In reporting directions, a spreadsheet, slides

**Step-by-step**

1. Write the ransomware playbook with roles, steps and decision points.
2. Prepare communication templates (management, students, regulator).
3. Run a 60-minute tabletop exercise with classmates and record decisions.
4. Write the lessons learned and update the playbook.
5. Build a risk register of 15 risks for the student-records system.
6. Map the top risks to ISO 27001 Annex A controls.
7. Present the playbook and register.

**Deliverables.** Playbook, exercise record, risk register, control mapping and presentation.

**Stretch goals.** Write a business-continuity plan for the exam-results system.

### T8-15 Threat hunting with MITRE ATT&CK

*Phase 2 · GRC and incident response · Advanced · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Alerts catch known attacks; hunting finds the rest. Using SIEM data from a lab where the trainer has planted attacker activity, form hypotheses from MITRE ATT&CK, hunt for evidence and report what you found and how to detect it next time.

**Implementation guidelines**

- Start each hunt with a written hypothesis tied to an ATT&CK technique.
- Record queries, results and dead ends.
- Turn each confirmed finding into a detection rule.

**Tech stack.** The lab SIEM (Wazuh, Splunk or Sentinel), Sysmon logs, MITRE ATT&CK Navigator, Sigma rules

**Step-by-step**

1. Pick 5 techniques likely for this environment and write hypotheses.
2. Write SIEM queries for each hypothesis.
3. Investigate results and build a timeline of attacker activity.
4. Confirm or reject each hypothesis with evidence.
5. Write Sigma rules for confirmed techniques and convert them to the SIEM's language.
6. Colour the ATT&CK Navigator layer with your coverage.
7. Write the hunt report.

**Deliverables.** Hunt log, timeline, Sigma rules, the Navigator layer and the report.

**Stretch goals.** Automate one hunt as a scheduled query.

### T8-16 AI log triage and prompt-injection testing of an AI agent

*Phase 2 · AI-Assisted Engineering: AI log triage and the security of AI agents · Advanced · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** AI is changing security work in two ways: analysts use it to triage alerts faster, and AI agents are new attack surfaces. Use an AI assistant to triage a batch of SIEM alerts and measure its accuracy, then attack a simple AI agent with prompt injection and write defences.

**Implementation guidelines**

- Never paste real or sensitive data into an AI tool; use lab data only.
- Compare the AI's triage with your own on a labelled set.
- Test injection only against the trainer's toy agent.

**Tech stack.** Claude, ChatGPT or Gemini (with an approved account), Python, a lab SIEM alert export, a trainer-provided toy agent with tools, the OWASP Top 10 for LLM Applications

**Step-by-step**

1. Export 50 lab alerts and label them yourself (true positive, false positive, needs investigation).
2. Write a triage prompt and run the alerts through the AI.
3. Measure agreement and analyse the errors.
4. Study the toy agent's tools and permissions.
5. Try direct and indirect prompt injection (instructions hidden in a document the agent reads).
6. Write mitigations: least-privilege tools, human approval, input isolation, output checks.
7. Write a short report covering both parts.

**Deliverables.** Labelled alerts, triage results, the injection test log and the report.

**Stretch goals.** Add a guardrail to the toy agent and show which attacks it stops.

### T8-17 Build a small SOC

*Capstone · Cybersecurity · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A small company cannot afford a commercial SOC. Build one in the lab: log collection from several hosts, SIEM rules mapped to ATT&CK, alert playbooks, a ticketing flow and dashboards, then prove it works by detecting and responding to a simulated intrusion run by another team.

**Implementation guidelines**

- Define the SOC's scope, log sources and alert severities first.
- Write a playbook for each high-severity alert.
- Measure time to detect and time to respond during the exercise.

**Tech stack.** Wazuh or Splunk Free (or Sentinel), Sysmon, lab Windows and Linux VMs, TheHive or a ticketing tool, Atomic Red Team, MITRE ATT&CK

**Step-by-step**

1. Design the architecture and log sources.
2. Deploy the SIEM, agents and Sysmon.
3. Write 15 detection rules mapped to ATT&CK and test each one.
4. Write playbooks and set up ticketing.
5. Build dashboards for analysts and management.
6. Run the intrusion exercise with another team as attackers; detect, respond and report.
7. Present metrics, gaps and improvements.

**Deliverables.** Configurations, rules, playbooks, exercise report, metrics and presentation.

**Stretch goals.** Add automated response for one alert type (for example blocking an IP).

### T8-18 VAPT engagement with a client-ready report

*Capstone · Cybersecurity · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Run a complete penetration test as a consulting team would: scoping and rules of engagement, reconnaissance, testing of a lab web application and network, risk rating, and a report and debrief for the "client" (the trainer).

**Implementation guidelines**

- Agree scope, timing and contacts in writing before testing.
- Rate every finding with CVSS and business impact.
- Write the executive summary for non-technical leaders.

**Tech stack.** Kali Linux, Nmap, Burp Suite, OWASP ZAP, Metasploit, a trainer-built lab environment, a report template

**Step-by-step**

1. Write the scoping document and rules of engagement.
2. Run reconnaissance and map the attack surface.
3. Test the web application against the OWASP Top 10.
4. Test the network services and attempt exploitation within scope.
5. Confirm findings, remove false positives and rate risks.
6. Write the report: executive summary, findings, evidence, fixes.
7. Debrief the client and plan the retest.

**Deliverables.** Scoping document, the full report, evidence archive and debrief slides.

**Stretch goals.** Retest after the trainer fixes some issues and issue a retest letter.

### T8-19 Secure-by-default cloud deployment with an audit report

*Capstone · Cybersecurity · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A start-up wants to launch on the cloud and pass its first security review. Design and deploy its application with security built in, automate compliance checks, and deliver an audit report that maps controls to a recognised standard.

**Implementation guidelines**

- Build security into the templates, not on top afterwards.
- Run compliance scans in the pipeline and block insecure changes.
- Map each control to the CIS benchmark and ISO 27001.

**Tech stack.** AWS or Azure, infrastructure as code (CloudFormation, Bicep or Terraform), Prowler or ScoutSuite, CIS Benchmarks for the cloud, GitHub Actions

**Step-by-step**

1. Write the threat model for the application.
2. Design the secure architecture and write it as infrastructure as code.
3. Add identity, network, encryption, logging and alerting controls.
4. Add a pipeline that scans templates and the deployed account.
5. Fix findings until the scan passes the agreed threshold.
6. Write the audit report with the control mapping and residual risks.
7. Present to a panel acting as the security reviewers.

**Deliverables.** Repository, threat model, scan reports, audit report and presentation.

**Stretch goals.** Simulate an incident in the account and show the alerts and the response.

### T8-20 Design and run a mini capture-the-flag event

*Capstone · Cybersecurity · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Teaching others is the best test of understanding. Design a jeopardy-style capture-the-flag event for first-year students, with challenges in web, forensics, cryptography and networking, run it, and report what participants learned.

**Implementation guidelines**

- Make every challenge solvable, tested by a teammate, and safe to host.
- Write hints and a full solution for each challenge.
- Map each challenge to a learning outcome.

**Tech stack.** CTFd (open source), Docker, a lab web app, Wireshark captures, Python, simple cryptography puzzles

**Step-by-step**

1. Choose 12 challenges at three difficulty levels across four categories.
2. Build and containerise the challenges.
3. Have teammates solve each one and fix problems.
4. Set up CTFd with scoring and hints.
5. Run the event for a group of juniors.
6. Collect solve rates and feedback.
7. Publish write-ups and a report.

**Deliverables.** Challenge repository, CTFd configuration, write-ups and the event report.

**Stretch goals.** Add a defence round where teams patch a vulnerable service.

## T9 Python Backend & AI Applications

Cloud: AWS (default) · 30 h.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T9-01 | Command-line task manager | Phase 1 · Python | Foundation | 6–8 h |
| T9-02 | Price tracker with web scraping and SQLite | Phase 1 · Python | Foundation | 8–10 h |
| T9-03 | Inventory system with dataclasses, ABCs and type checking | Phase 1 · Advanced Python and OOP | Intermediate | 8–10 h |
| T9-04 | Async website health checker | Phase 1 · Advanced Python and OOP | Intermediate | 8–10 h |
| T9-05 | Log-processing pipeline with generators and decorators | Phase 1 · Advanced Python and OOP | Intermediate | 8–10 h |
| T9-06 | Notes API with FastAPI | Phase 1 · FastAPI and Django | Foundation | 8–10 h |
| T9-07 | Club events site with Django | Phase 1 · FastAPI and Django | Foundation | 8–10 h |
| T9-08 | Front end for the notes API | Phase 1 · Web basics | Foundation | 6–8 h |
| T9-09 | Library API with Django REST Framework | Phase 2 · REST, authentication and ORM in depth | Intermediate | 12–15 h |
| T9-10 | Expense tracker API with SQLAlchemy, Alembic and JWT | Phase 2 · REST, authentication and ORM in depth | Intermediate | 12–15 h |
| T9-11 | LLM-powered summarise-and-classify service | Phase 2 · LLM API integration and RAG basics | Intermediate | 12–15 h |
| T9-12 | RAG question answering over a college handbook | Phase 2 · LLM API integration and RAG basics | Advanced | 15–18 h |
| T9-13 | Background jobs with Celery and Redis | Phase 2 · Async tasks and testing | Intermediate | 12–15 h |
| T9-14 | Testing and CI for a Python service | Phase 2 · Async tasks and testing | Intermediate | 10–12 h |
| T9-15 | Deploy a Python API on AWS with CI/CD | Phase 2 · Cloud Deployment Essentials (AWS default) | Advanced | 15–18 h |
| T9-16 | MCP server for your API, built with an AI coding agent | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 10–12 h |
| T9-17 | AI-powered support desk | Capstone · Python Backend & AI | Capstone | 50–60 h |
| T9-18 | Document intelligence service | Capstone · Python Backend & AI | Capstone | 50–60 h |
| T9-19 | Recruitment assistant: job and resume matching | Capstone · Python Backend & AI | Capstone | 50–60 h |
| T9-20 | Feedback analytics platform for multiple organisations | Capstone · Python Backend & AI | Capstone | 40–50 h |

### T9-01 Command-line task manager

*Phase 1 · Python · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a command-line task manager with projects, due dates, priorities and search, saved to a JSON file. It is small, but it should be written as a professional Python package with a clear structure, type hints and tests.

**Implementation guidelines**

- Separate the storage, the domain logic and the command-line layer.
- Use dataclasses and type hints throughout.
- Write the file atomically (temporary file, then rename) so a crash cannot corrupt it.

**Tech stack.** Python 3.12, argparse or Typer, json, datetime, pytest, ruff

**Step-by-step**

1. Design commands: add, list, done, delete, search, due-today.
2. Write the Task dataclass and a TaskStore class with load and save.
3. Implement each command with clear output and exit codes.
4. Validate dates and priorities with helpful errors.
5. Add filters (project, priority, overdue) and sorting.
6. Write pytest tests with a temporary directory fixture.
7. Package it with pyproject.toml so it installs as a command.

**Deliverables.** Repository, tests and a README with example commands.

**Stretch goals.** Add recurring tasks (daily, weekly).

### T9-02 Price tracker with web scraping and SQLite

*Phase 1 · Python · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Students want to know when a book or gadget drops in price. Build a tracker that collects prices from a practice scraping site, stores the history in SQLite and reports price drops, scraping politely and robustly.

**Implementation guidelines**

- Respect robots.txt, identify your client and pause between requests.
- Separate fetching, parsing and storing so parsing can be tested on saved HTML.
- Handle missing elements and network errors without crashing.

**Tech stack.** Python, requests, BeautifulSoup, sqlite3, pytest, a practice site such as books.toscrape.com

**Step-by-step**

1. Inspect the site's HTML and choose selectors.
2. Write the fetcher with timeouts, retries and a delay.
3. Write the parser and test it on saved HTML files.
4. Design the SQLite schema for products and price history.
5. Store each run and detect price changes.
6. Print a report of drops above 10%.
7. Schedule daily runs with cron or Task Scheduler.

**Deliverables.** Repository, tests, the database schema and a sample report.

**Stretch goals.** Send the report by email or to a Telegram bot.

### T9-03 Inventory system with dataclasses, ABCs and type checking

*Phase 1 · Advanced Python and OOP · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Write a small but well-designed inventory system for a college lab (equipment, consumables, issue and return) that shows command of Python's object model: abstract base classes, dataclasses, properties, dunder methods and static type checking.

**Implementation guidelines**

- Use an abstract base class for items with different rules for equipment and consumables.
- Use properties for validated attributes and __repr__ and __eq__ where they help.
- Pass mypy in strict mode.

**Tech stack.** Python 3.12, abc, dataclasses, enum, typing (Protocol, Generic), mypy (strict), pytest

**Step-by-step**

1. Design the class hierarchy and draw it.
2. Implement the Item ABC and the Equipment and Consumable classes.
3. Implement the Inventory with issue, return and stock checks.
4. Use a Protocol for the repository and write an in-memory implementation.
5. Add custom exceptions and meaningful messages.
6. Write pytest tests, including parametrised tests.
7. Run mypy strict and fix every error.

**Deliverables.** Repository, class diagram, tests and a clean mypy run.

**Stretch goals.** Add JSON serialisation with a registry of item types.

### T9-04 Async website health checker

*Phase 1 · Advanced Python and OOP · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A department runs 200 internal and public web pages and wants to know quickly which are down or slow. Build an asynchronous checker that tests many URLs at once, measures response times and reports problems.

**Implementation guidelines**

- Limit concurrency with a semaphore and set timeouts on every request.
- Use one AsyncClient for all requests.
- Compare run times with a synchronous version and explain the difference.

**Tech stack.** Python asyncio, httpx (async), asyncio.Semaphore, pytest-asyncio, rich (optional)

**Step-by-step**

1. Read URLs from a file.
2. Write the async check for one URL: status, time, redirect, error.
3. Run all checks concurrently with a limit of 20.
4. Retry failures once after a short delay.
5. Print a summary table and write a JSON report.
6. Write a synchronous version and compare timings.
7. Test with a mocked transport in pytest-asyncio.

**Deliverables.** Repository, tests and a timing comparison.

**Stretch goals.** Add a watch mode that re-checks every 5 minutes and reports changes.

### T9-05 Log-processing pipeline with generators and decorators

*Phase 1 · Advanced Python and OOP · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A web server's log files are several gigabytes and do not fit in memory. Build a streaming pipeline with generators that parses, filters and aggregates logs lazily, with decorators for timing and retries and context managers for resources.

**Implementation guidelines**

- Process one line at a time; never read whole files into memory.
- Write small composable generator stages (read, parse, filter, aggregate).
- Write decorators with functools.wraps and test them.

**Tech stack.** Python generators, itertools, functools (wraps, lru_cache), contextlib, gzip, pytest

**Step-by-step**

1. Generate a 1-million-line sample log, gzipped.
2. Write a reader generator that handles gzip and plain files.
3. Write the parse, filter and aggregate stages.
4. Write a @timed decorator and a @retry decorator.
5. Write a context manager that opens multiple files safely.
6. Measure memory use and compare with a list-based version.
7. Test each stage and decorator.

**Deliverables.** Repository, tests and a memory comparison.

**Stretch goals.** Add a command-line interface that composes stages from options.

### T9-06 Notes API with FastAPI

*Phase 1 · FastAPI and Django · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build your first production-style API: a notes service with create, read, update, delete, tags and search, using FastAPI with Pydantic validation, dependency injection and automatic documentation.

**Implementation guidelines**

- Separate request and response schemas from database models.
- Use dependencies for the database session and for pagination.
- Return correct status codes and consistent error bodies.

**Tech stack.** FastAPI, Pydantic v2, SQLModel or SQLAlchemy with SQLite, Uvicorn, pytest with TestClient

**Step-by-step**

1. Set up the project with a virtual environment and dependencies.
2. Define schemas and the database model.
3. Implement the CRUD endpoints with validation.
4. Add tag filtering and text search.
5. Add pagination with a dependency.
6. Write tests with TestClient for success and error cases.
7. Review the generated OpenAPI documentation.

**Deliverables.** Repository, tests and a screenshot of the API documentation.

**Stretch goals.** Add ETag headers and conditional GET.

### T9-07 Club events site with Django

*Phase 1 · FastAPI and Django · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Student clubs announce events on scattered groups. Build a Django site where clubs post events, students register and organisers see attendee lists, using Django's models, admin, authentication, forms and templates.

**Implementation guidelines**

- Use Django's built-in authentication and permissions; do not build your own.
- Keep business rules in models or services, not in views.
- Protect forms with CSRF (Django does this by default) and validate on the server.

**Tech stack.** Django, Django ORM, Django admin, Django forms, templates, SQLite, pytest-django

**Step-by-step**

1. Create the project and an events app.
2. Define Club, Event and Registration models with constraints (no double registration, capacity).
3. Register models in the admin with list filters.
4. Build event list and detail pages with templates.
5. Build registration with a form and capacity checks.
6. Build the organiser view with an attendee CSV export.
7. Write tests for the models and views.

**Deliverables.** Repository, tests and screenshots.

**Stretch goals.** Add email confirmations using the console email back end.

### T9-08 Front end for the notes API

*Phase 1 · Web basics · Foundation · 6–8 h · Solo · AI: explain only, no generated code*

**Problem statement.** Back-end developers must understand how browsers call their APIs. Build a simple HTML and JavaScript front end for the FastAPI notes service, and handle CORS, errors and authentication headers correctly.

**Implementation guidelines**

- Configure CORS on the API for the front end's origin only.
- Handle network errors and API error bodies in the UI.
- Keep the API base URL in one place.

**Tech stack.** HTML, CSS, JavaScript (fetch), the FastAPI notes API, FastAPI CORSMiddleware

**Step-by-step**

1. Build pages for the note list, a note form and search.
2. Call the API with fetch and render results.
3. Configure CORS on the API and explain the preflight request.
4. Show validation errors returned by FastAPI next to fields.
5. Add loading and empty states.
6. Use the browser DevTools Network tab to inspect requests.
7. Serve the front end with a simple static server.

**Deliverables.** Repository and a short note on CORS.

**Stretch goals.** Add login with a token stored in memory, and explain why not in localStorage.

### T9-09 Library API with Django REST Framework

*Phase 2 · REST, authentication and ORM in depth · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a library management API with Django REST Framework: books, members, loans and reservations, with token authentication, object-level permissions, filtering, pagination and throttling.

**Implementation guidelines**

- Use serializers for validation and viewsets with routers for consistency.
- Write custom permission classes for object-level rules.
- Avoid N+1 queries with select_related and prefetch_related.

**Tech stack.** Django, Django REST Framework, django-filter, PostgreSQL, drf-spectacular, pytest-django

**Step-by-step**

1. Design models and migrations with PostgreSQL.
2. Write serializers with validation (loan limits, availability).
3. Write viewsets and register routes.
4. Add token or JWT authentication and role permissions.
5. Add filtering, search, ordering and pagination.
6. Add throttling for anonymous users.
7. Check queries with the Django debug toolbar and write tests.

**Deliverables.** Repository, OpenAPI schema, tests and a query-optimisation note.

**Stretch goals.** Add a reservation queue with notifications when a book is returned.

### T9-10 Expense tracker API with SQLAlchemy, Alembic and JWT

*Phase 2 · REST, authentication and ORM in depth · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a multi-user expense tracker API on FastAPI with PostgreSQL, SQLAlchemy 2.0, Alembic migrations and JWT authentication, where users can only ever see their own data.

**Implementation guidelines**

- Scope every query by the current user through a dependency.
- Manage the schema only with Alembic migrations.
- Hash passwords and keep the JWT secret in environment variables.

**Tech stack.** FastAPI, SQLAlchemy 2.0 (typed ORM), Alembic, PostgreSQL in Docker, passlib or argon2, python-jose or PyJWT, pytest

**Step-by-step**

1. Set up PostgreSQL in Docker and the project structure.
2. Define models and create the first Alembic migration.
3. Implement sign-up and login with JWT.
4. Implement expenses, categories and budgets with ownership checks.
5. Add monthly summaries with SQL aggregation.
6. Add a migration that changes the schema without losing data.
7. Write tests that prove one user cannot read another's data.

**Deliverables.** Repository, migrations, tests and an API guide.

**Stretch goals.** Add CSV import of bank statements with validation.

### T9-11 LLM-powered summarise-and-classify service

*Phase 2 · LLM API integration and RAG basics · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A support team receives hundreds of feedback messages a day. Build an API endpoint that uses an LLM to summarise each message, classify its topic and sentiment into fixed categories and return structured JSON, with retries, cost tracking and an evaluation set.

**Implementation guidelines**

- Ask for structured output and validate it with Pydantic; handle invalid responses.
- Keep prompts in versioned files and the API key in environment variables.
- Measure accuracy on a labelled set before trusting the output.

**Tech stack.** FastAPI, an LLM API (Claude, OpenAI or Gemini) through its official Python SDK, Pydantic for structured output, tenacity for retries, pytest

**Step-by-step**

1. Write 60 sample messages and label them yourself.
2. Write the prompt with category definitions and examples.
3. Implement the endpoint with the SDK and structured output.
4. Add retries with back-off for rate limits and timeouts.
5. Log token usage and cost per request.
6. Evaluate accuracy on the labelled set; improve the prompt and re-evaluate.
7. Mock the LLM in unit tests.

**Deliverables.** Repository, prompt files, the evaluation report and tests.

**Stretch goals.** Add a batch endpoint and compare cost with single requests.

### T9-12 RAG question answering over a college handbook

*Phase 2 · LLM API integration and RAG basics · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Students cannot find answers in a 200-page academic handbook. Build a retrieval-augmented generation (RAG) service that answers questions from the handbook with citations to the sections used, and says "I don't know" when the answer is not there.

**Implementation guidelines**

- Chunk by document structure (headings) with some overlap, and store section metadata.
- Instruct the model to answer only from the retrieved context and to cite it.
- Evaluate retrieval and answers on a question set.

**Tech stack.** FastAPI, an embeddings model and LLM API, pgvector on PostgreSQL or Chroma, pypdf, pytest

**Step-by-step**

1. Extract text from a public handbook PDF (or a trainer-provided one).
2. Chunk it, embed the chunks and store them with metadata.
3. Implement retrieval of the top-k chunks for a question.
4. Implement answer generation with citations and a refusal rule.
5. Build 30 test questions with expected sections.
6. Measure retrieval hit rate and answer correctness; tune chunk size and k.
7. Expose /ask with the answer and its sources.

**Deliverables.** Repository, the evaluation set and results, and a demo.

**Stretch goals.** Add hybrid search (keyword plus vector) and compare results.

### T9-13 Background jobs with Celery and Redis

*Phase 2 · Async tasks and testing · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Generating monthly PDF reports blocks the API for a minute. Move slow work to background workers: the API accepts a job and returns at once, Celery workers generate the report and send an email, and the client can check job status.

**Implementation guidelines**

- Make tasks idempotent and pass ids, not large objects, to tasks.
- Set time limits and retries with back-off.
- Expose job status through the API.

**Tech stack.** Celery, Redis, FastAPI or Django, ReportLab or WeasyPrint, Flower, Docker Compose

**Step-by-step**

1. Run Redis and a worker with Docker Compose.
2. Write the report task and call it from an endpoint that returns a job id.
3. Implement the status endpoint.
4. Add an email task chained after the report task.
5. Add retries, time limits and failure handling.
6. Add a scheduled task with Celery beat.
7. Monitor with Flower and test tasks in eager mode.

**Deliverables.** Repository, compose file, tests and screenshots.

**Stretch goals.** Add progress reporting for long tasks.

### T9-14 Testing and CI for a Python service

*Phase 2 · Async tasks and testing · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Bring the expense tracker (or your own service) to professional standards: thorough pytest suites with fixtures and factories, tests against a real database, mocked external APIs including the LLM, coverage targets and a CI pipeline with linting and type checks.

**Implementation guidelines**

- Use fixtures for set-up and factories for test data.
- Test against real PostgreSQL, not SQLite, when the code uses PostgreSQL features.
- Mock only external services, never your own code under test.

**Tech stack.** pytest, pytest-cov, factory_boy, Testcontainers or a Docker Postgres service, respx or unittest.mock, ruff, mypy, GitHub Actions, pre-commit

**Step-by-step**

1. Restructure tests into unit and integration folders.
2. Add fixtures for the app, database and authenticated client.
3. Add factories for users and expenses.
4. Mock the LLM and external HTTP calls.
5. Add a coverage threshold of 80% on the service layer.
6. Add ruff, mypy and pre-commit hooks.
7. Run everything in GitHub Actions with a Postgres service.

**Deliverables.** Repository, CI run and coverage report.

**Stretch goals.** Add property-based tests with Hypothesis for the budget calculations.

### T9-15 Deploy a Python API on AWS with CI/CD

*Phase 2 · Cloud Deployment Essentials (AWS default) · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Put the RAG or expense service on AWS: a container image in ECR, running on ECS Fargate or Elastic Beanstalk, with RDS PostgreSQL, files in S3, secrets in Secrets Manager, logs in CloudWatch and deployment from GitHub Actions.

**Implementation guidelines**

- Set a budget alert and use the smallest sizes.
- Keep the LLM API key and database password in Secrets Manager.
- Run migrations as a separate step in the pipeline.

**Tech stack.** Docker, Amazon ECR, Amazon ECS (Fargate) or Elastic Beanstalk, Amazon RDS for PostgreSQL (pgvector is supported), Amazon S3, AWS Secrets Manager, CloudWatch, GitHub Actions with OpenID Connect

**Step-by-step**

1. Write a production Dockerfile with Gunicorn and Uvicorn workers, as a non-root user.
2. Create RDS, the S3 bucket and secrets.
3. Push the image to ECR and deploy the service.
4. Configure health checks and CloudWatch logs.
5. Write the GitHub Actions workflow with OIDC: test, build, push, migrate, deploy.
6. Deploy a change end to end.
7. Record costs and clean up.

**Deliverables.** Live URL, workflow, architecture diagram and cost note.

**Stretch goals.** Add a CloudWatch alarm on error rate and LLM cost per day.

### T9-16 MCP server for your API, built with an AI coding agent

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** AI assistants can use tools through the Model Context Protocol (MCP). Use an AI coding agent to build an MCP server that exposes your expense or library API as tools, connect it to an assistant, and review the agent's code and the tools' safety as you go.

**Implementation guidelines**

- Expose read tools first; require confirmation for any tool that changes data.
- Describe tools precisely so the model uses them correctly.
- Keep an AI log and review every generated change.

**Tech stack.** Claude Code, Codex or Google Antigravity; the official MCP Python SDK; your FastAPI service; an MCP-capable client (for example Claude Desktop)

**Step-by-step**

1. Ask the agent to explain MCP from the official documentation; check its summary.
2. Design the tools (for example list_expenses, monthly_summary, add_expense) with schemas.
3. Have the agent scaffold the server; review and run it.
4. Connect it to an MCP client and test real conversations.
5. Add authentication to the API calls and confirmation for writes.
6. Test misuse: vague requests, wrong arguments, prompt injection in data.
7. Write a reflection on the agent's help and the safety measures.

**Deliverables.** Repository, AI log, test conversations and the reflection.

**Stretch goals.** Add an MCP resource that exposes the API's documentation.

### T9-17 AI-powered support desk

*Capstone · Python Backend & AI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A software company's support team answers the same questions daily. Build a support desk where customers raise tickets, an AI assistant suggests answers from help articles with citations, agents approve or edit them, and managers see resolution metrics.

**Implementation guidelines**

- Keep a human in the loop: AI drafts, agents decide.
- Evaluate suggestion quality on a labelled set and track it over time.
- Log prompts, sources and costs for every suggestion.

**Tech stack.** FastAPI or Django REST Framework, PostgreSQL with pgvector, an LLM API, Celery and Redis, a simple React or HTMX front end, AWS (ECS or Elastic Beanstalk, RDS, S3), GitHub Actions

**Step-by-step**

1. Write stories for customer, agent and manager.
2. Build ticketing: create, assign, status and comments.
3. Build the knowledge base and RAG pipeline over help articles.
4. Generate suggested replies asynchronously with citations.
5. Build the agent screen to approve, edit or reject suggestions.
6. Build metrics: resolution time, suggestion acceptance and cost per ticket.
7. Evaluate, deploy to AWS and demo.

**Deliverables.** Live demo, repository, evaluation report, architecture diagram and presentation.

**Stretch goals.** Add automatic ticket classification and routing.

### T9-18 Document intelligence service

*Capstone · Python Backend & AI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Offices handle stacks of PDFs (invoices, offer letters, circulars). Build a service where users upload documents, the system extracts structured fields, makes the documents searchable and answers questions or summarises them, with an accuracy report.

**Implementation guidelines**

- Define extraction schemas per document type and validate the output.
- Process documents asynchronously and show status.
- Measure extraction accuracy per field on a labelled set.

**Tech stack.** FastAPI, pypdf or pdfplumber, an LLM API with structured output, pgvector, Celery, Amazon S3, AWS, GitHub Actions

**Step-by-step**

1. Choose three document types and create a labelled set of 20 each (synthetic).
2. Build upload, storage in S3 and asynchronous processing.
3. Build extraction with schemas and validation.
4. Build semantic search and question answering over documents.
5. Build summaries and a review screen for extracted fields.
6. Measure field-level accuracy and improve prompts.
7. Deploy and demo.

**Deliverables.** Live demo, repository, the accuracy report and presentation.

**Stretch goals.** Add a table-extraction step for invoices with line items.

### T9-19 Recruitment assistant: job and resume matching

*Capstone · Python Backend & AI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Recruiters at a placement cell read hundreds of resumes per drive. Build an assistant that parses resumes and job descriptions, ranks candidates with explanations, flags missing requirements and gives recruiters a review dashboard, designed to avoid unfair bias.

**Implementation guidelines**

- Exclude protected attributes (gender, religion, caste, age, photos) from scoring.
- Explain every score with evidence from the resume.
- Keep the final decision with the recruiter, and log overrides.

**Tech stack.** FastAPI or Django, an LLM API, embeddings with pgvector, PostgreSQL, a review front end, AWS, GitHub Actions

**Step-by-step**

1. Write stories for recruiter and placement officer.
2. Build resume and job-description parsing into structured profiles.
3. Build matching: hard requirements as rules, skills by embeddings and the LLM.
4. Generate explanations with evidence and gaps.
5. Build the review dashboard with shortlisting and overrides.
6. Test fairness by swapping names and genders on identical resumes and comparing scores.
7. Deploy and demo with synthetic resumes.

**Deliverables.** Live demo, repository, the fairness test report and presentation.

**Stretch goals.** Add interview-question generation based on each candidate's gaps.

### T9-20 Feedback analytics platform for multiple organisations

*Capstone · Python Backend & AI · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Departments collect course and event feedback but rarely read it all. Build a multi-tenant platform where each department uploads or collects feedback, the system analyses sentiment and themes, and heads get a dashboard with representative quotes.

**Implementation guidelines**

- Isolate tenants strictly: every query is filtered by tenant, and tests prove it.
- Use batch processing to control LLM cost; cache results.
- Show quotes as evidence for every theme.

**Tech stack.** Django or FastAPI, PostgreSQL with row-level tenant isolation, an LLM API or Hugging Face models, Celery, Plotly or Chart.js, AWS, GitHub Actions

**Step-by-step**

1. Design the tenant model and authentication.
2. Build feedback forms and CSV upload.
3. Build batch analysis for sentiment and theme clustering.
4. Build summaries per course or event with quotes.
5. Build dashboards with trends over time.
6. Write tenant-isolation tests and cost reports.
7. Deploy and demo with two departments.

**Deliverables.** Live demo, repository, isolation tests, cost report and presentation.

**Stretch goals.** Add alerts when negative sentiment for a course rises.

## T10 Product Engineering (Advanced DSA + System Design)

Cloud: None (optional self-paced deployment).

> This track has no cloud module. Projects are written in C++ (STL) or Java. Algorithmic work stays AI-off even in Phase 2, because product-company interviews are AI-off; AI is used for review, tests and design critique.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T10-01 | STL-style containers from scratch | Phase 1 · C++ or Java | Foundation | 10–12 h |
| T10-02 | Sorting algorithms: implementation and empirical analysis | Phase 1 · DSA, fundamentals to advanced | Foundation | 8–10 h |
| T10-03 | Text editor buffer with undo and redo | Phase 1 · DSA, fundamentals to advanced | Intermediate | 10–12 h |
| T10-04 | Autocomplete with a trie and ranking | Phase 1 · DSA, fundamentals to advanced | Intermediate | 8–10 h |
| T10-05 | Metro route planner | Phase 1 · DSA, fundamentals to advanced | Intermediate | 10–12 h |
| T10-06 | Dynamic programming workbook with a budget planner | Phase 1 · DSA, fundamentals to advanced | Advanced | 12–15 h |
| T10-07 | CPU scheduling and memory management simulator | Phase 1 · CS fundamentals | Intermediate | 10–12 h |
| T10-08 | SQL query optimisation lab | Phase 1 · SQL | Intermediate | 8–10 h |
| T10-09 | Competitive programming ladder with an upsolve log | Phase 2 · Advanced DSA and competitive programming | Advanced | 20–25 h |
| T10-10 | Range-query engine with segment and Fenwick trees | Phase 2 · Advanced DSA and competitive programming | Advanced | 12–15 h |
| T10-11 | Parking lot system: low-level design | Phase 2 · Low-level design (LLD / OOD) | Intermediate | 10–12 h |
| T10-12 | Elevator system with scheduling strategies | Phase 2 · Low-level design (LLD / OOD) | Advanced | 12–15 h |
| T10-13 | In-memory key-value store with TTL and persistence | Phase 2 · Low-level design (LLD / OOD) | Advanced | 15–18 h |
| T10-14 | News-feed system: high-level design document | Phase 2 · High-level design (HLD) basics | Intermediate | 10–12 h |
| T10-15 | Consistent hashing and load-balancer simulator | Phase 2 · High-level design (HLD) basics | Advanced | 10–12 h |
| T10-16 | AI-assisted design review and test generation | Phase 2 · AI-Assisted Engineering (AI module, part 2) | Intermediate | 8–10 h |
| T10-17 | Rate-limited URL shortener with analytics | Capstone · Product engineering | Capstone | 40–50 h |
| T10-18 | Real-time chat service with presence and history | Capstone · Product engineering | Capstone | 50–60 h |
| T10-19 | Ticket-booking service with concurrency-safe seat locking | Capstone · Product engineering | Capstone | 50–60 h |
| T10-20 | Distributed job scheduler | Capstone · Product engineering | Capstone | 50–60 h |

### T10-01 STL-style containers from scratch

*Phase 1 · C++ or Java · Foundation · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Product-company interviewers probe how containers work inside. Implement a growable array, a hash map with open addressing and a binary search tree with in-order iteration, with templates or generics, then measure them against std::vector, std::unordered_map and std::map (or the Java equivalents).

**Implementation guidelines**

- Implement copy and move semantics correctly in C++ (rule of five), or equals and hashCode correctly in Java.
- Use linear or quadratic probing with tombstones and resize at a set load factor.
- Write the code yourself; AI may explain concepts only.

**Tech stack.** C++17/20 (templates, iterators, RAII) or Java (generics, Iterable), GoogleTest or JUnit 5, a timing harness

**Step-by-step**

1. Implement the growable array with push, pop, insert, erase and an iterator.
2. Implement the open-addressing hash map with insert, find, erase and rehash.
3. Implement the binary search tree with insert, delete and in-order iteration.
4. Write unit tests, including edge cases and many random operations checked against the standard library.
5. Benchmark each against its standard counterpart for 10³ to 10⁶ elements.
6. Explain differences in the results (cache behaviour, allocation, constants).
7. Write the complexity of every operation.

**Deliverables.** Repository, tests and a benchmark report.

**Stretch goals.** Make the tree self-balancing (AVL or red-black) and compare.

### T10-02 Sorting algorithms: implementation and empirical analysis

*Phase 1 · DSA, fundamentals to advanced · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Implement eight sorting algorithms and test whether theory predicts reality. Measure them on random, sorted, reversed and nearly sorted inputs of growing size, explain the results and find the input size at which the faster algorithms start to win.

**Implementation guidelines**

- Implement bubble, insertion, selection, merge, quick (randomised pivot), heap, counting and radix sort.
- Verify every sort with random tests against the standard library sort.
- Repeat timings several times and report the median.

**Tech stack.** C++ or Java, a timing harness, Python with Matplotlib for charts

**Step-by-step**

1. Implement each algorithm with a common interface.
2. Write a test harness that checks correctness on random arrays.
3. Generate the four input types at sizes from 10 to 10⁶.
4. Time each algorithm on each input and record the results.
5. Plot run time against n on log scales.
6. Explain where theory and measurement differ and why.
7. Find the crossover point for insertion sort against merge sort, and relate it to hybrid sorts such as introsort.

**Deliverables.** Repository, charts and an analysis report.

**Stretch goals.** Implement a hybrid sort and beat your own merge sort.

### T10-03 Text editor buffer with undo and redo

*Phase 1 · DSA, fundamentals to advanced · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Every editor needs fast insertion at the cursor and reliable undo. Build the core of a text editor: a gap buffer (or rope) for text and command-pattern undo and redo with stacks, and compare it with a naive string.

**Implementation guidelines**

- Analyse insertion and deletion costs for the naive string and the gap buffer.
- Model each edit as a command with do and undo.
- Group consecutive typing into one undo step.

**Tech stack.** C++ or Java, the command design pattern, GoogleTest or JUnit 5

**Step-by-step**

1. Implement the naive string buffer as a baseline.
2. Implement the gap buffer with move-cursor, insert and delete.
3. Implement commands and the undo and redo stacks.
4. Group typed characters into words for undo.
5. Build a minimal console editor to exercise it.
6. Benchmark 100,000 random edits on both buffers.
7. Test sequences of edits, undos and redos.

**Deliverables.** Repository, tests and a benchmark note.

**Stretch goals.** Implement a rope and compare it on very large files.

### T10-04 Autocomplete with a trie and ranking

*Phase 1 · DSA, fundamentals to advanced · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Search boxes suggest completions as you type. Build an autocomplete engine that returns the top 5 completions for any prefix, ranked by frequency, fast enough for every keystroke on a dictionary of 100,000 words.

**Implementation guidelines**

- Store the top-k completions at each node, or search with a heap; compare the two approaches.
- Measure memory as well as time.
- Support updating frequencies as users pick suggestions.

**Tech stack.** C++ or Java, a trie, a heap, a word-frequency list (public)

**Step-by-step**

1. Load the word list with frequencies.
2. Build the trie with insert and prefix search.
3. Return the top 5 by frequency with a heap.
4. Add cached top-k lists at nodes and compare speed and memory.
5. Support frequency updates and keep the caches correct.
6. Measure query time for 10,000 random prefixes.
7. Test correctness against a brute-force search.

**Deliverables.** Repository, tests and a comparison of the two designs.

**Stretch goals.** Add typo tolerance using edit distance 1.

### T10-05 Metro route planner

*Phase 1 · DSA, fundamentals to advanced · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Metro riders want the fastest route, the route with fewest changes, or the cheapest. Model a city metro network (for example Delhi Metro from public maps) as a graph and answer all three, with clear step-by-step directions.

**Implementation guidelines**

- Model interchanges explicitly so a change of line has a cost.
- Choose the algorithm per query and justify it.
- Write the algorithms yourself.

**Tech stack.** C++ or Java, graphs (adjacency lists), BFS, Dijkstra, 0-1 BFS, a hand-built network file

**Step-by-step**

1. Build the network file: stations, lines, travel times and interchanges.
2. Implement Dijkstra for the fastest route.
3. Implement 0-1 BFS (or Dijkstra on a line-aware graph) for fewest changes.
4. Implement the fare rule and the cheapest route.
5. Print directions: board, change at, alight.
6. Test with routes you can check by hand.
7. Analyse complexity for the network size.

**Deliverables.** Repository, the network file, tests and directions output.

**Stretch goals.** Add time-of-day frequencies and waiting times.

### T10-06 Dynamic programming workbook with a budget planner

*Phase 1 · DSA, fundamentals to advanced · Advanced · 12–15 h · Solo · AI: explain only, no generated code*

**Problem statement.** Dynamic programming is the topic candidates fear most. Solve 25 classic problems, show the path from recursion to memoisation to tabulation to space optimisation for each, and use knapsack to build a small budget planner that picks the best set of activities within a budget.

**Implementation guidelines**

- For each problem write the state, the transition, the base cases and the order of computation.
- Show all four versions for at least 10 problems.
- Solve without AI; use AI only to review your written explanation afterwards.

**Tech stack.** C++ or Java, LeetCode, Codeforces or CodeChef for practice

**Step-by-step**

1. Choose 25 problems across 1-D, 2-D, knapsack, LIS, intervals and strings.
2. Solve each and record the state definition and complexity.
3. Show the four versions for 10 problems.
4. Build the budget planner: activities with costs and values, choose the best set.
5. Reconstruct the chosen set, not only the best value.
6. Test with brute force on small inputs.
7. Present 3 problems in mock-interview style.

**Deliverables.** Repository, the workbook (markdown or PDF), the planner and a mock-interview recording.

**Stretch goals.** Add bitmask DP for a small travelling-salesman variant.

### T10-07 CPU scheduling and memory management simulator

*Phase 1 · CS fundamentals · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Operating systems questions appear in every product-company interview. Build a simulator for CPU scheduling (FCFS, SJF, priority, round robin) and page replacement (FIFO, LRU, optimal) that prints Gantt charts and metrics, and use it to explain the trade-offs.

**Implementation guidelines**

- Generate workloads from a seed so runs are repeatable.
- Compute waiting time, turnaround time and response time for scheduling; page faults for memory.
- Explain results in OS terms, such as the convoy effect and Belady's anomaly.

**Tech stack.** C++ or Java, priority queues, deques, a console or simple GUI output

**Step-by-step**

1. Implement the process model and workload generator.
2. Implement the four scheduling algorithms.
3. Print Gantt charts and the metrics per algorithm.
4. Implement the three page-replacement algorithms.
5. Demonstrate Belady's anomaly with FIFO.
6. Compare round-robin time quanta.
7. Write a report of findings.

**Deliverables.** Repository, sample outputs and the report.

**Stretch goals.** Add a multilevel feedback queue scheduler.

### T10-08 SQL query optimisation lab

*Phase 1 · SQL · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Product engineers must write SQL that stays fast as data grows. Build a social-network schema with a million rows, write 15 interview-style queries, then use query plans and indexes to make the slow ones fast and explain why each change worked.

**Implementation guidelines**

- Read query plans before changing anything.
- Try composite and covering indexes, and rewriting queries.
- Record the time and the plan before and after each change.

**Tech stack.** PostgreSQL or MySQL, EXPLAIN ANALYZE, a data generator script

**Step-by-step**

1. Design the schema: users, posts, follows, likes, comments.
2. Generate a million rows with realistic skew (a few very popular users).
3. Write 15 queries: feeds, mutual friends, top posts, nth highest, gaps and islands.
4. Find the slow queries and read their plans.
5. Add indexes or rewrite queries; re-measure.
6. Show a case where an index makes writes slower.
7. Write up the results.

**Deliverables.** Scripts, plans before and after, and the report.

**Stretch goals.** Add table partitioning for posts by month and measure.

### T10-09 Competitive programming ladder with an upsolve log

*Phase 2 · Advanced DSA and competitive programming · Advanced · 20–25 h · Solo · AI: off for solutions; review only after solving*

**Problem statement.** Contest rating is a strong signal for product companies. Run a 30-day programme: take part in rated contests, practise by topic and upsolve every problem you could not solve in time, keeping a log that shows your progress.

**Implementation guidelines**

- Take part in at least 6 rated contests in the 30 days.
- Upsolve every unsolved problem within 48 hours and write what you learnt.
- Track topics where you fail and target them.

**Tech stack.** Codeforces, CodeChef, AtCoder, LeetCode contests, C++ or Java templates, a spreadsheet or markdown log

**Step-by-step**

1. Prepare a code template and a testing script for local runs.
2. Take part in contests on a fixed schedule.
3. Log each problem: topic, time taken, result and the key idea.
4. Upsolve and add editorial insights in your own words.
5. Practise weak topics with sets of 10 problems.
6. Review rating and solve-rate trends each week.
7. Present your progress and three problems you are proud of.

**Deliverables.** Profile links, the upsolve log and a progress report.

**Stretch goals.** Write editorial-style explanations for 5 problems.

### T10-10 Range-query engine with segment and Fenwick trees

*Phase 2 · Advanced DSA and competitive programming · Advanced · 12–15 h · Solo · AI: off for solutions; review only after solving*

**Problem statement.** A trading dashboard needs fast answers to "what was the maximum price between time i and j?" and "what was the total volume?", while prices update constantly. Build a range-query engine with segment trees (with lazy propagation) and Fenwick trees and prove its speed.

**Implementation guidelines**

- Support point updates, range updates (lazy propagation), range sums and range maximums.
- Test against a brute-force implementation on random operations.
- Analyse time and memory for each structure.

**Tech stack.** C++ or Java, segment trees, Fenwick (binary indexed) trees, a random test generator

**Step-by-step**

1. Implement a Fenwick tree for prefix sums with point updates.
2. Implement a segment tree for range sum and range max.
3. Add lazy propagation for range add.
4. Write a random tester that compares results with brute force.
5. Benchmark 10⁶ operations against brute force.
6. Build a small command interface that simulates a price feed.
7. Solve 5 contest problems that use these structures.

**Deliverables.** Repository, tests, benchmarks and solved-problem links.

**Stretch goals.** Implement a persistent segment tree for historical queries.

### T10-11 Parking lot system: low-level design

*Phase 2 · Low-level design (LLD / OOD) · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** "Design a parking lot" is a classic LLD interview question. Produce a complete design (requirements, class diagram, design patterns, concurrency) and implement it with tests, so that you can present it confidently in 45 minutes.

**Implementation guidelines**

- Clarify requirements first: vehicle types, spot types, floors, pricing, payment.
- Apply SOLID principles and name the patterns used (strategy for pricing, factory for vehicles, singleton only if justified).
- Make spot allocation thread-safe.

**Tech stack.** Java or C++, UML class and sequence diagrams (draw.io or PlantUML), JUnit or GoogleTest

**Step-by-step**

1. Write functional and non-functional requirements.
2. Draw the class diagram and the entry and exit sequence diagrams.
3. Implement the entities and the allocation strategy.
4. Implement pricing strategies (hourly, flat, weekend).
5. Make allocation safe for concurrent entry gates.
6. Write tests, including a concurrency test.
7. Practise a 45-minute presentation of the design.

**Deliverables.** Repository, diagrams, tests and a recorded presentation.

**Stretch goals.** Add reservations and electric-vehicle charging spots.

### T10-12 Elevator system with scheduling strategies

*Phase 2 · Low-level design (LLD / OOD) · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Design and simulate a bank of elevators in a 20-floor building. Implement the dispatching as interchangeable strategies, simulate morning and evening rush hours, and compare average wait and travel times.

**Implementation guidelines**

- Model each elevator as a state machine (idle, moving up, moving down, doors open).
- Keep dispatch strategies behind one interface (nearest car, SCAN or LOOK, zoning).
- Make the simulation deterministic with a seed.

**Tech stack.** Java or C++, the state and strategy patterns, a discrete-event simulation loop, UML diagrams

**Step-by-step**

1. Write requirements and draw the class and state diagrams.
2. Implement the elevator state machine and the request model.
3. Implement three dispatch strategies.
4. Build the simulation with request generators for rush hours.
5. Collect metrics: average and p95 wait time, travel time and energy (floors moved).
6. Compare strategies and explain the results.
7. Present the design.

**Deliverables.** Repository, diagrams, simulation results and the presentation.

**Stretch goals.** Add a destination-dispatch mode where riders enter their floor in the lobby.

### T10-13 In-memory key-value store with TTL and persistence

*Phase 2 · Low-level design (LLD / OOD) · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a small Redis-like key-value store: GET, SET with expiry, DEL, an LRU eviction policy when memory is full, a write-ahead log for durability and a simple text protocol over TCP, combining DSA, LLD and systems thinking.

**Implementation guidelines**

- Separate the protocol, command handling, storage engine and persistence layers.
- Expire keys lazily on access and actively in a background sweep.
- Recover the state after a crash by replaying the log.

**Tech stack.** C++ or Java, sockets, a hash map with a doubly linked list (LRU), a min-heap or timing wheel for TTL, file I/O

**Step-by-step**

1. Design the commands, protocol and module structure.
2. Implement the storage engine with LRU eviction.
3. Implement TTL expiry, lazy and active.
4. Implement the write-ahead log and replay on start.
5. Implement the TCP server handling multiple clients.
6. Test with a client script, including a crash in the middle of writing.
7. Benchmark throughput for GET and SET.

**Deliverables.** Repository, design document, tests and benchmarks.

**Stretch goals.** Add log compaction (snapshot plus truncate).

### T10-14 News-feed system: high-level design document

*Phase 2 · High-level design (HLD) basics · Intermediate · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Write a complete high-level design for a social news feed for 50 million users: requirements, capacity estimates, APIs, data model, the fan-out choice, caching, storage and trade-offs, in the form expected in system design interviews and real design reviews.

**Implementation guidelines**

- Estimate traffic, storage and bandwidth with stated assumptions.
- Compare fan-out on write, fan-out on read and a hybrid for celebrities.
- State the trade-offs clearly: consistency, latency, cost.

**Tech stack.** Excalidraw or draw.io, a design document template, back-of-the-envelope estimation

**Step-by-step**

1. Write functional and non-functional requirements.
2. Estimate daily active users, posts per second, reads per second and storage over 5 years.
3. Define the APIs and the data model.
4. Draw the architecture: services, caches, queues, databases and CDN.
5. Choose the fan-out approach and justify it.
6. Cover failure handling, hot keys and scaling.
7. Present the design in 45 minutes and take questions from peers.

**Deliverables.** The design document, diagrams and a recorded presentation.

**Stretch goals.** Add ranking of the feed and its data pipeline.

### T10-15 Consistent hashing and load-balancer simulator

*Phase 2 · High-level design (HLD) basics · Advanced · 10–12 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Distributed caches must spread keys across servers and move few keys when servers join or leave. Implement modulo hashing and consistent hashing with virtual nodes, simulate scaling events and compare load balance and key movement.

**Implementation guidelines**

- Measure the standard deviation of load across servers and the percentage of keys moved.
- Show the effect of the number of virtual nodes.
- Relate the results to real systems such as Cassandra and DynamoDB.

**Tech stack.** C++ or Java (or Python for the charts), hashing (for example MurmurHash or FNV), a sorted map for the ring

**Step-by-step**

1. Implement modulo hashing across N servers.
2. Implement consistent hashing on a ring with a sorted map.
3. Add virtual nodes.
4. Simulate adding and removing servers with a million keys.
5. Measure load balance and key movement for each scheme.
6. Chart the results for different virtual-node counts.
7. Write up the findings with references to real systems.

**Deliverables.** Repository, charts and the write-up.

**Stretch goals.** Add load-balancing strategies (round robin, least connections, power of two choices) with simulated request times.

### T10-16 AI-assisted design review and test generation

*Phase 2 · AI-Assisted Engineering (AI module, part 2) · Intermediate · 8–10 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** AI is useful to product engineers as a reviewer and test writer, not as a substitute for thinking. Take your parking-lot or key-value-store design, use an AI coding agent to critique it, generate tests and find edge cases, and record which suggestions were right.

**Implementation guidelines**

- Write your design first; then ask the AI to critique it.
- Verify each AI finding by a test or a reasoned argument before accepting it.
- Keep an AI log with accepted, rejected and partly useful suggestions.

**Tech stack.** Claude Code, Codex or Google Antigravity; your LLD project; the project's test framework

**Step-by-step**

1. Give the agent the requirements and your design document; ask for a critique.
2. Classify each point: valid, invalid or a matter of preference.
3. Ask the agent to generate tests for concurrency and edge cases; run them.
4. Fix the real bugs found, with failing tests first.
5. Ask the agent to suggest a second design; compare its trade-offs with yours.
6. Ask it to act as an interviewer and run a mock LLD round.
7. Write a reflection on where AI helped and where it misled.

**Deliverables.** AI log, new tests, fixes and the reflection.

**Stretch goals.** Repeat with a second AI tool and compare.

### T10-17 Rate-limited URL shortener with analytics

*Capstone · Product engineering · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Design and build a URL shortener as a product company would: unique short codes at scale, fast redirects, per-user rate limits, click analytics and a written design that explains how it would scale to billions of links.

**Implementation guidelines**

- Write the LLD and HLD before coding and keep them up to date.
- Choose the code-generation scheme (base62 counter, hashing, pre-generated keys) and justify it.
- Implement rate limiting yourself (token bucket) and test it.

**Tech stack.** Java (Spring Boot) or C++ (with a lightweight HTTP library), PostgreSQL, Redis, Docker Compose, a load tool (k6 or wrk)

**Step-by-step**

1. Write requirements, estimates and the HLD.
2. Write the LLD with classes and APIs.
3. Implement shortening, redirect and custom aliases.
4. Add a cache for hot links and measure the hit rate.
5. Add per-user rate limits.
6. Add click analytics with asynchronous recording.
7. Load-test redirects and present the design and the results.

**Deliverables.** Repository, design documents, load-test report and presentation.

**Stretch goals.** Add link expiry and abuse detection.

### T10-18 Real-time chat service with presence and history

*Capstone · Product engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Build a chat back end with one-to-one and group messages, delivery and read receipts, online presence and history, designed so that it could scale horizontally, and explain how ordering and delivery guarantees work.

**Implementation guidelines**

- Define delivery guarantees (at least once, with client-side deduplication) and message ordering per conversation.
- Design for multiple server instances from the start, using Redis pub/sub.
- Write the HLD and LLD and defend the choices.

**Tech stack.** Java (Spring Boot with WebSocket) or C++, Redis (pub/sub, presence), PostgreSQL or Cassandra-style design notes, Docker Compose

**Step-by-step**

1. Write requirements, estimates and the HLD.
2. Design the message schema and IDs (for example time-ordered IDs).
3. Implement WebSocket connections and authentication.
4. Implement one-to-one and group messaging with receipts.
5. Implement presence with heartbeats and timeouts.
6. Run two server instances and prove messages cross between them.
7. Test reconnection, duplicate delivery and ordering; present.

**Deliverables.** Repository, design documents, tests and presentation.

**Stretch goals.** Add end-to-end encryption design notes and a prototype.

### T10-19 Ticket-booking service with concurrency-safe seat locking

*Capstone · Product engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Build the core of a movie-ticket booking service where thousands of users compete for the same seats, and show in tests that no seat is ever sold twice while holds expire correctly.

**Implementation guidelines**

- Compare three locking strategies: database row locks, optimistic versioning and Redis holds with expiry.
- Prove correctness with concurrent tests, not only reasoning.
- Write a design document covering failure cases (payment timeouts, crashes during a hold).

**Tech stack.** Java (Spring Boot) or C++, PostgreSQL, Redis, Docker Compose, a load tool

**Step-by-step**

1. Write requirements and the HLD and LLD.
2. Model theatres, shows, seats, holds and bookings.
3. Implement the seat map and holds with expiry.
4. Implement booking with the three strategies behind one interface.
5. Write a concurrent test with 1,000 simulated users per show.
6. Measure throughput and conflicts for each strategy.
7. Present results and the recommended design.

**Deliverables.** Repository, design document, concurrency test results and presentation.

**Stretch goals.** Add a fair queue for high-demand shows.

### T10-20 Distributed job scheduler

*Capstone · Product engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Every product needs jobs that run later or on a schedule: emails, reports, clean-ups. Build a job scheduler with cron-like schedules, priorities, retries with back-off and multiple workers, where a job runs exactly once even if a worker crashes.

**Implementation guidelines**

- Use leases with heartbeats so jobs from crashed workers are picked up again.
- Make job handlers idempotent and explain why exactly-once execution needs idempotency.
- Write the HLD and LLD.

**Tech stack.** Java or C++, PostgreSQL (SELECT … FOR UPDATE SKIP LOCKED), a priority queue, Docker Compose

**Step-by-step**

1. Write requirements and the design.
2. Implement job submission with schedules and priorities.
3. Implement a cron-expression parser for the common fields.
4. Implement workers that claim jobs with leases.
5. Implement retries with exponential back-off and dead-lettering.
6. Kill workers in the middle of jobs and prove recovery.
7. Measure throughput with 1 to 8 workers and present.

**Deliverables.** Repository, design documents, failure-test results and presentation.

**Stretch goals.** Add job dependencies (run B after A succeeds).

## T11 Applied GenAI & Agentic AI Engineering

Cloud: AWS (default) · 10 h.

> Phase 2 projects need an LLM API key with a spending limit (Claude, OpenAI or Gemini) set by the trainer, and cloud deployment uses AWS by default. Use public or synthetic data only; never send personal data to an external model.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T11-01 | Linear and logistic regression from scratch in NumPy | Phase 1 · Math for ML | Foundation | 8–10 h |
| T11-02 | Feature engineering and EDA on a tabular dataset | Phase 1 · Advanced Python and data libraries | Foundation | 8–10 h |
| T11-03 | Classical ML model selection with cross-validation | Phase 1 · Machine learning fundamentals | Intermediate | 10–12 h |
| T11-04 | PCA from scratch and embedding visualisation | Phase 1 · Math for ML | Intermediate | 8–10 h |
| T11-05 | Image classifier with a CNN in PyTorch | Phase 1 · Deep learning and transformers | Intermediate | 10–12 h |
| T11-06 | Fine-tuning a transformer for text classification | Phase 1 · Deep learning and transformers | Advanced | 10–12 h |
| T11-07 | Character-level transformer from scratch | Phase 1 · Deep learning and transformers | Advanced | 12–15 h |
| T11-08 | Semantic FAQ search with embeddings | Phase 1 · Deep learning and transformers | Intermediate | 8–10 h |
| T11-09 | Structured extraction from documents with an LLM | Phase 2 · LLM APIs and prompting | Intermediate | 12–15 h |
| T11-10 | RAG over course documents with chunking experiments | Phase 2 · RAG and vector databases | Advanced | 15–18 h |
| T11-11 | Tool-using research agent with LangGraph | Phase 2 · Agents and tool use | Advanced | 15–18 h |
| T11-12 | MCP server for a college system with an agent client | Phase 2 · Agents and tool use | Advanced | 12–15 h |
| T11-13 | Evaluation harness and guardrails for an LLM application | Phase 2 · Evaluation and guardrails | Advanced | 12–15 h |
| T11-14 | Multi-agent workflow with human approval | Phase 2 · Agents and tool use | Advanced | 15–18 h |
| T11-15 | LoRA fine-tuning compared with prompting and RAG | Phase 2 · Fine-tuning, open-weight models and LLMOps | Advanced | 12–15 h |
| T11-16 | Deploy an AI application on AWS with cost controls | Phase 2 · Deploying AI applications | Advanced | 12–15 h |
| T11-17 | Domain RAG assistant with evaluation and guardrails | Capstone · Applied GenAI | Capstone | 50–60 h |
| T11-18 | Agentic workflow through MCP tools with human approval | Capstone · Applied GenAI | Capstone | 50–60 h |
| T11-19 | Domain model: fine-tune, serve and compare an open-weight LLM | Capstone · Applied GenAI | Capstone | 50–60 h |
| T11-20 | Multimodal document assistant | Capstone · Applied GenAI | Capstone | 40–50 h |

### T11-01 Linear and logistic regression from scratch in NumPy

*Phase 1 · Math for ML · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** To understand what libraries do, implement linear and logistic regression with gradient descent using only NumPy, check them against scikit-learn, and show how the learning rate, feature scaling and regularisation change training.

**Implementation guidelines**

- Vectorise everything; no Python loops over samples.
- Derive the gradients on paper and include the derivation.
- Plot loss curves for every experiment.

**Tech stack.** Python, NumPy, Matplotlib, scikit-learn (for comparison only)

**Step-by-step**

1. Derive the gradients of mean squared error and of log loss.
2. Implement linear regression with batch gradient descent.
3. Implement logistic regression with the sigmoid and log loss.
4. Add L2 regularisation and feature standardisation.
5. Compare coefficients and accuracy with scikit-learn.
6. Run experiments on learning rates and with and without scaling.
7. Write up the results with charts.

**Deliverables.** Notebook, derivations and charts.

**Stretch goals.** Add mini-batch and stochastic gradient descent and compare convergence.

### T11-02 Feature engineering and EDA on a tabular dataset

*Phase 1 · Advanced Python and data libraries · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Most applied ML work is data work. Take a public tabular dataset (for example a house-price or loan-default dataset), explore it, handle missing values and outliers, engineer features and show how much each step improves a simple model.

**Implementation guidelines**

- Split the data before fitting any transformation, to avoid leakage.
- Build preprocessing into a scikit-learn Pipeline.
- Measure the effect of each change on a validation set.

**Tech stack.** Python, pandas, NumPy, Seaborn, scikit-learn (Pipeline, ColumnTransformer)

**Step-by-step**

1. Explore distributions, missing values and correlations.
2. Split into train, validation and test sets.
3. Build a baseline model with minimal preprocessing.
4. Add imputation, encoding and scaling in a ColumnTransformer.
5. Engineer domain features (ratios, dates, groupings).
6. Record the validation score after each step.
7. Evaluate once on the test set and report.

**Deliverables.** Notebook and a table of improvements by step.

**Stretch goals.** Add target encoding with cross-fitting and compare.

### T11-03 Classical ML model selection with cross-validation

*Phase 1 · Machine learning fundamentals · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Choose the best model for a classification problem (for example predicting customer churn) the right way: compare several algorithms with cross-validation, tune them, pick metrics that match the business cost of errors, and explain the final model.

**Implementation guidelines**

- Use stratified cross-validation and keep a final hold-out test set.
- Choose the metric from the costs of false positives and false negatives.
- Explain the model's important features and check them for sense.

**Tech stack.** scikit-learn (logistic regression, random forest, gradient boosting, SVM), GridSearchCV or RandomizedSearchCV, SHAP or permutation importance

**Step-by-step**

1. Define the problem, the metric and its business meaning.
2. Build preprocessing pipelines.
3. Compare 4 algorithms with cross-validation.
4. Tune the top 2 with randomised search.
5. Choose the decision threshold for the business cost.
6. Explain the model with feature importance and example predictions.
7. Report test results with a confusion matrix.

**Deliverables.** Notebook and a model card.

**Stretch goals.** Calibrate probabilities and show a reliability diagram.

### T11-04 PCA from scratch and embedding visualisation

*Phase 1 · Math for ML · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Embeddings are central to GenAI, and the linear algebra behind them is often asked in interviews. Implement PCA with the eigendecomposition and the SVD, apply it to images and to sentence embeddings, and visualise what it reveals.

**Implementation guidelines**

- Centre the data and explain why.
- Show that the eigendecomposition and SVD routes give the same components.
- Interpret the explained variance and the components.

**Tech stack.** NumPy, scikit-learn (PCA, t-SNE), sentence-transformers, Matplotlib, MNIST or Fashion-MNIST

**Step-by-step**

1. Implement PCA via the covariance matrix and its eigenvectors.
2. Implement PCA via the SVD and compare.
3. Apply it to MNIST; plot explained variance and reconstructions.
4. Embed 500 sentences from 5 topics with a sentence-transformer model.
5. Reduce to 2-D with PCA and t-SNE and plot by topic.
6. Discuss what each method preserves.
7. Write up with charts.

**Deliverables.** Notebook and charts.

**Stretch goals.** Use cosine similarity to find the nearest sentences and explain the results.

### T11-05 Image classifier with a CNN in PyTorch

*Phase 1 · Deep learning and transformers · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Train a convolutional neural network on Fashion-MNIST in PyTorch, writing the training loop yourself, and use the experiments to learn how architecture, regularisation and learning rate affect results.

**Implementation guidelines**

- Write the training and evaluation loops by hand (no high-level trainer).
- Fix random seeds and log every run's settings and results.
- Use a validation set for decisions and the test set once.

**Tech stack.** PyTorch, torchvision, Google Colab or Kaggle (free GPU), TensorBoard or Matplotlib

**Step-by-step**

1. Load the data with DataLoaders and normalise it.
2. Train a simple fully connected baseline.
3. Build a CNN and train it with your own loop.
4. Add dropout, batch normalisation and data augmentation one at a time.
5. Try two learning-rate schedules.
6. Analyse errors with a confusion matrix and misclassified examples.
7. Report results and lessons.

**Deliverables.** Notebook, an experiment log and the results.

**Stretch goals.** Fine-tune a pretrained ResNet and compare.

### T11-06 Fine-tuning a transformer for text classification

*Phase 1 · Deep learning and transformers · Advanced · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Many business problems are text classification: routing tickets, flagging complaints, sorting feedback. Fine-tune a small pretrained transformer on a labelled dataset, compare it with a TF-IDF baseline and analyse where it still fails.

**Implementation guidelines**

- Start with a strong simple baseline (TF-IDF with logistic regression).
- Tokenise consistently and watch for truncation of long texts.
- Report macro-F1 and per-class results.

**Tech stack.** Hugging Face Transformers, Datasets and Evaluate, DistilBERT or a similar small model, scikit-learn, Google Colab (free GPU)

**Step-by-step**

1. Choose a public dataset (for example customer complaints or news topics).
2. Train and evaluate the TF-IDF baseline.
3. Tokenise and fine-tune DistilBERT for 2 to 3 epochs.
4. Evaluate with macro-F1 and a confusion matrix.
5. Analyse 20 errors by hand and group them.
6. Compare cost, speed and accuracy of the two models.
7. Save the model and write a model card.

**Deliverables.** Notebook, the model card and a comparison table.

**Stretch goals.** Try parameter-efficient fine-tuning (LoRA) with the PEFT library.

### T11-07 Character-level transformer from scratch

*Phase 1 · Deep learning and transformers · Advanced · 12–15 h · Solo · AI: explain only, no generated code*

**Problem statement.** Build a small transformer language model from scratch in PyTorch (embeddings, self-attention, multi-head attention, feed-forward layers, residual connections and layer normalisation) and train it to generate text in the style of a small corpus, so you understand what large models do inside.

**Implementation guidelines**

- Implement attention yourself, with a causal mask, before using built-in modules.
- Check tensor shapes at every step and write small tests.
- Track training and validation loss.

**Tech stack.** PyTorch, Google Colab or Kaggle GPU, a small public-domain text corpus

**Step-by-step**

1. Build a character-level tokeniser and the dataset.
2. Train a bigram baseline.
3. Implement single-head causal self-attention.
4. Implement multi-head attention, feed-forward layers, residuals and layer norm.
5. Stack blocks into a model and train it.
6. Generate text with temperature and top-k sampling.
7. Explain the effect of context length, depth and width from experiments.

**Deliverables.** Notebook, training curves and generated samples.

**Stretch goals.** Replace characters with a byte-pair-encoding tokeniser.

### T11-08 Semantic FAQ search with embeddings

*Phase 1 · Deep learning and transformers · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Students ask the same questions in many different words. Build a semantic search over a college FAQ that finds the right answer even when no keywords match, and compare it with keyword search on a test set.

**Implementation guidelines**

- Build a test set of paraphrased questions with known answers.
- Compare BM25, embeddings and a hybrid of the two.
- Report recall@1 and recall@5.

**Tech stack.** sentence-transformers, NumPy or FAISS, rank_bm25, Python, a small FAQ set you write (100 entries)

**Step-by-step**

1. Write 100 FAQ entries and 150 paraphrased test questions.
2. Implement BM25 keyword search.
3. Embed the FAQs and implement cosine-similarity search.
4. Combine the two with reciprocal rank fusion.
5. Evaluate all three on the test set.
6. Analyse failures and improve the FAQ wording.
7. Build a small command-line or Streamlit demo.

**Deliverables.** Notebook or repository, the test set, results and the demo.

**Stretch goals.** Try a cross-encoder re-ranker on the top 10 results.

### T11-09 Structured extraction from documents with an LLM

*Phase 2 · LLM APIs and prompting · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Companies want fields pulled out of unstructured text: resumes, invoices, emails. Build an extractor that turns resumes into validated JSON using an LLM with structured output, and measure accuracy per field on a labelled set.

**Implementation guidelines**

- Define the schema with Pydantic and validate every response.
- Version prompts and run the evaluation after every change.
- Track tokens and cost per document.

**Tech stack.** Python, an LLM API (Claude, OpenAI or Gemini) with structured or tool-based output, Pydantic, pytest, synthetic resumes

**Step-by-step**

1. Write 40 synthetic resumes and label the target fields.
2. Define the schema (name, education, skills, experience entries).
3. Write the extraction prompt with instructions and one example.
4. Call the API with structured output and validate it.
5. Measure field-level precision and recall.
6. Improve the prompt and schema; re-measure.
7. Compare two models on accuracy and cost.

**Deliverables.** Repository, prompt versions, evaluation results and a cost table.

**Stretch goals.** Handle scanned PDFs with a vision-capable model.

### T11-10 RAG over course documents with chunking experiments

*Phase 2 · RAG and vector databases · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build a question-answering assistant over a set of course PDFs and lecture notes, and show with measurements which chunking strategy, retrieval method and prompt give the most accurate, best-grounded answers.

**Implementation guidelines**

- Build a question set with reference answers and source passages first.
- Measure retrieval (hit rate, MRR) separately from answer quality (faithfulness, correctness).
- Answer only from retrieved context and cite sources.

**Tech stack.** Python, LangChain or LlamaIndex (or plain code), pgvector or Chroma, an embeddings model, an LLM API, Ragas or your own evaluation script

**Step-by-step**

1. Collect and parse the documents with metadata.
2. Write 40 questions with reference answers and sources.
3. Try 3 chunking strategies (fixed size, by heading, semantic).
4. Try dense, hybrid and re-ranked retrieval.
5. Generate answers with citations and a refusal rule.
6. Evaluate every combination and chart the results.
7. Choose a configuration and justify it.

**Deliverables.** Repository, the evaluation set, results charts and a recommendation note.

**Stretch goals.** Add query rewriting for follow-up questions in a conversation.

### T11-11 Tool-using research agent with LangGraph

*Phase 2 · Agents and tool use · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Build an agent that answers multi-step questions ("Compare the placement statistics of three programmes and draft a summary") by planning, calling tools (search over local documents, a calculator, a SQL database) and showing its reasoning steps, with limits on loops and cost.

**Implementation guidelines**

- Define tools with precise descriptions and typed arguments.
- Cap iterations and tokens per task, and handle tool errors.
- Trace every run so failures can be diagnosed.

**Tech stack.** Python, LangGraph, an LLM API with tool calling, SQLite, a local document index, LangSmith or your own tracing

**Step-by-step**

1. Define 4 tools and test each on its own.
2. Build the agent graph: plan, act, observe, decide.
3. Add state to keep intermediate results.
4. Add iteration limits, error handling and a final-answer step.
5. Write 20 test tasks with expected outcomes.
6. Run them, trace the failures and improve tools and prompts.
7. Report the success rate, average steps and cost.

**Deliverables.** Repository, traces of example runs and an evaluation report.

**Stretch goals.** Add a reflection step that checks the answer before returning it.

### T11-12 MCP server for a college system with an agent client

*Phase 2 · Agents and tool use · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The Model Context Protocol (MCP) lets any compatible assistant use your tools. Build an MCP server that exposes a mock college system (timetable, library, room booking) and connect it to an assistant, with safe handling of actions that change data.

**Implementation guidelines**

- Separate read-only tools from tools that change data, and require confirmation for the latter.
- Validate all arguments on the server; never trust the model's input.
- Log every tool call.

**Tech stack.** Python, the official MCP Python SDK, SQLite with mock data, an MCP client (for example Claude Desktop or your own client)

**Step-by-step**

1. Build the mock data and a small service layer.
2. Define tools: get_timetable, search_books, check_room, book_room, cancel_booking.
3. Expose resources (for example the booking rules) and a prompt template.
4. Connect to an MCP client and test real requests.
5. Add confirmation and validation for booking tools.
6. Test adversarial requests (booking for someone else, injection in book titles).
7. Document the server for other developers.

**Deliverables.** Repository, documentation, test transcripts and the tool-call log.

**Stretch goals.** Add OAuth-style authentication so each user acts only as themselves.

### T11-13 Evaluation harness and guardrails for an LLM application

*Phase 2 · Evaluation and guardrails · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** LLM applications change behaviour when prompts or models change. Build an evaluation harness for your RAG or extraction app (golden datasets, automatic metrics, LLM-as-judge with checks on the judge) and add guardrails for personal data, off-topic requests and prompt injection, all running in CI.

**Implementation guidelines**

- Validate the LLM judge against human labels before trusting it.
- Put guardrails on input and output and log every block.
- Fail CI when scores drop below the agreed thresholds.

**Tech stack.** Python, pytest, an LLM API, Ragas or DeepEval (optional), Microsoft Presidio for PII detection, GitHub Actions

**Step-by-step**

1. Assemble a golden set of 50 cases with expected behaviour.
2. Implement exact-match and similarity metrics where possible.
3. Implement an LLM judge and measure its agreement with your labels.
4. Add input guardrails: PII redaction, topic filter, injection detection.
5. Add output checks: citations present, no PII, schema valid.
6. Run the evaluation in GitHub Actions on every prompt change.
7. Report scores, false blocks and missed attacks.

**Deliverables.** Repository, the golden set, the CI workflow and an evaluation report.

**Stretch goals.** Add a red-team set of 30 attack prompts and track the block rate over time.

### T11-14 Multi-agent workflow with human approval

*Phase 2 · Agents and tool use · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Automate a business task with several specialised agents, for example processing a vendor invoice: one agent extracts fields, one checks them against a purchase order, one drafts the payment entry, and a human approves before anything is recorded.

**Implementation guidelines**

- Give each agent a narrow role and only the tools it needs.
- Persist workflow state so it can pause for approval and resume.
- Record every decision and the evidence for it.

**Tech stack.** Python, LangGraph (or another agent framework), an LLM API, SQLite for mock ERP data, Streamlit for the approval screen

**Step-by-step**

1. Design the workflow and each agent's inputs, outputs and tools.
2. Build the mock purchase orders and vendors.
3. Build the extraction, matching and drafting agents.
4. Build the approval screen and the pause and resume logic.
5. Handle mismatches by routing to a human with an explanation.
6. Test on 30 invoices, including tricky ones.
7. Report accuracy, approvals needed and time saved.

**Deliverables.** Repository, workflow diagram, test results and a demo.

**Stretch goals.** Add an audit report generator for finance.

### T11-15 LoRA fine-tuning compared with prompting and RAG

*Phase 2 · Fine-tuning, open-weight models and LLMOps · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Teams often fine-tune a model when better prompts or retrieval would have done the job, or the reverse. Take one task (for example, classifying support tickets or extracting fields from invoices), solve it three ways (prompting an API model, RAG with examples, and a LoRA-tuned small open-weight model) and compare quality, cost and latency on the same test set.

**Implementation guidelines**

- Fix the test set before building anything, and never train on it.
- Keep the comparison fair: same inputs, same metric, same output format.
- Record training cost, inference cost per 1,000 items and latency for each approach.

**Tech stack.** Python, Hugging Face Transformers, PEFT (LoRA / QLoRA), a small open-weight model, an LLM API, a vector store, a free GPU notebook (Colab or Kaggle), a public labelled dataset

**Step-by-step**

1. Choose the task, split the data into train, validation and test, and pick the metric.
2. Build the prompting baseline and measure it.
3. Build the RAG version with retrieved examples and measure it.
4. Prepare the training data and fine-tune a small model with LoRA.
5. Evaluate all three on the test set, with error analysis.
6. Serve the tuned model locally (vLLM or Ollama) and measure latency.
7. Write a recommendation: which approach, when and why.

**Deliverables.** Repository, training notebook, comparison table and a one-page recommendation.

**Stretch goals.** Try QLoRA on a larger model and see whether the extra quality is worth the cost.

### T11-16 Deploy an AI application on AWS with cost controls

*Phase 2 · Deploying AI applications · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Ship your RAG or agent app on AWS properly: containerised API, vector database on RDS with pgvector, secrets in Secrets Manager, logs and metrics in CloudWatch, rate limits and a hard cap on LLM spending.

**Implementation guidelines**

- Set an AWS budget alert and an LLM provider spending limit before deploying.
- Rate-limit per user and cache repeated questions.
- Log prompt versions, token counts and latency without logging personal data.

**Tech stack.** Docker, Amazon ECR, Amazon ECS (Fargate) or AWS App Runner, Amazon RDS for PostgreSQL with pgvector, AWS Secrets Manager, CloudWatch, GitHub Actions with OpenID Connect; Amazon Bedrock optional

**Step-by-step**

1. Containerise the app and test it locally with Docker Compose.
2. Create RDS with pgvector and load the embeddings.
3. Store API keys in Secrets Manager.
4. Deploy to ECS or App Runner with health checks.
5. Add per-user rate limits and a response cache.
6. Publish metrics (tokens, cost, latency) and set alarms.
7. Automate deployment with GitHub Actions; record costs and clean up.

**Deliverables.** Live URL, architecture diagram, workflow, a cost dashboard and a teardown checklist.

**Stretch goals.** Add a model fallback (a cheaper model when the main one fails or is slow).

### T11-17 Domain RAG assistant with evaluation and guardrails

*Capstone · Applied GenAI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An organisation's staff waste hours searching policy documents. Build a production-quality assistant over a real public document set (for example UGC regulations or a company's public policies) that answers with citations, refuses outside its scope, protects personal data and proves its quality with an evaluation suite.

**Implementation guidelines**

- Agree scope and success metrics with the "client" first.
- Build the evaluation set before the system and run it on every change.
- Document the limitations clearly for users.

**Tech stack.** Python, FastAPI, pgvector, an LLM API, an evaluation harness, guardrails, a chat front end, AWS, GitHub Actions

**Step-by-step**

1. Run discovery and define scope, users and metrics.
2. Build ingestion with document metadata and versioning.
3. Build retrieval and answering with citations.
4. Build the evaluation set (100 or more questions) and harness.
5. Add guardrails and handling for out-of-scope requests.
6. Build the chat interface with source previews and feedback.
7. Deploy on AWS with monitoring and present results.

**Deliverables.** Live demo, repository, evaluation report, model card and presentation.

**Stretch goals.** Add document-update handling that re-indexes only changed sections.

### T11-18 Agentic workflow through MCP tools with human approval

*Capstone · Applied GenAI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Automate a real business process end to end with an agent that works through MCP tools, for example handling a student's request for a bonafide certificate: understand the request, check records, draft the document, route it for approval and send it, with a human approving every consequential action.

**Implementation guidelines**

- Design the tools with least privilege and clear contracts.
- Require human approval for any action that changes records or sends messages.
- Make every run traceable from request to outcome.

**Tech stack.** Python, the MCP SDK, LangGraph or a similar framework, an LLM API, PostgreSQL with mock records, a web approval console, AWS

**Step-by-step**

1. Map the process and the decisions in it.
2. Build the MCP servers for records, documents and messaging.
3. Build the agent workflow with state and approval gates.
4. Build the approval console with evidence shown to the approver.
5. Test 40 requests, including ambiguous and malicious ones.
6. Measure completion rate, approval rate and time saved.
7. Deploy and present.

**Deliverables.** Live demo, repository, test results, traces and presentation.

**Stretch goals.** Add an escalation path when the agent's confidence is low.

### T11-19 Domain model: fine-tune, serve and compare an open-weight LLM

*Capstone · Applied GenAI · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An organisation wants an AI assistant for a narrow domain (for example, legal clause review or agricultural advisory) but cannot send its documents to an external API. Fine-tune and serve an open-weight model for the domain task, add retrieval, and show with evidence whether it matches an API model on quality, cost and latency.

**Implementation guidelines**

- Write the evaluation set with domain examples first and agree it with the trainer.
- Version datasets, prompts, adapters and results so every number can be reproduced.
- Compare against an API model on the same evaluation set, not on hand-picked examples.
- Plan GPU time within the budget; stop instances after each session.

**Tech stack.** Python, Hugging Face, PEFT (LoRA / QLoRA), vLLM or Ollama, a vector store, FastAPI, an evaluation harness, Docker, AWS (GPU or CPU instance within budget)

**Step-by-step**

1. Define the task, the users and the evaluation set.
2. Build the dataset and fine-tune adapters, tracking each run.
3. Add retrieval over the domain documents.
4. Serve the model behind an API with streaming responses.
5. Evaluate quality, cost and latency against an API model.
6. Add guardrails, monitoring and a simple front end.
7. Present the results and a recommendation for production.

**Deliverables.** Repository, model card, evaluation report, deployed demo and presentation.

**Stretch goals.** Distil the tuned model into a smaller one and measure what is lost.

### T11-20 Multimodal document assistant

*Capstone · Applied GenAI · Capstone · 40–50 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Offices handle scanned forms, photographed receipts and charts in reports. Build an assistant that accepts images and PDFs, extracts text and tables with a vision-capable model, answers questions about them and fills a structured record, with an accuracy report by document type.

**Implementation guidelines**

- Build a labelled set for each document type before building.
- Validate structured outputs and show the user the source region for each field.
- Compare a vision model with traditional OCR on accuracy and cost.

**Tech stack.** Python, a vision-capable LLM API, pdf2image, Pydantic, Streamlit or a web front end, AWS (S3, ECS or App Runner)

**Step-by-step**

1. Choose three document types and create labelled samples (synthetic or public).
2. Build upload and pre-processing (page splitting, rotation, resizing).
3. Build extraction with the vision model into schemas.
4. Build question answering over the document.
5. Compare with an OCR baseline (for example Tesseract) on accuracy and cost.
6. Build the review screen and deploy.
7. Present accuracy by field and type.

**Deliverables.** Live demo, repository, evaluation report and presentation.

**Stretch goals.** Add handwriting samples and report how accuracy changes.

## T12 Forward Deployed Engineering (FDE)

Cloud: AWS (default) · 10 h.

> Forward-deployed engineers build with a customer's systems and data, so these projects practise discovery, integration, deployment and handover as well as code. Phase 2 projects need an LLM API key with a spending limit (Claude, OpenAI or Gemini) set by the trainer, and cloud deployment uses AWS by default. Use public or synthetic data only; never send personal data to an external model.

| # | Project | Where | Level | Effort |
|---|---|---|---|---|
| T12-01 | Customer data clean-up toolkit in pandas | Phase 1 · Advanced Python and data libraries | Foundation | 8–10 h |
| T12-02 | API connector library with retries and pagination | Phase 1 · Data integration: SQL, APIs and files | Foundation | 8–10 h |
| T12-03 | Spreadsheet-to-database migration for a small office | Phase 1 · Data integration: SQL, APIs and files | Intermediate | 8–10 h |
| T12-04 | Churn prediction explained to a business owner | Phase 1 · Machine learning fundamentals (applied) | Intermediate | 10–12 h |
| T12-05 | Demand forecast baseline for a retail store | Phase 1 · Machine learning fundamentals (applied) | Intermediate | 10–12 h |
| T12-06 | React dashboard for a model API | Phase 1 · Web front ends for AI applications | Intermediate | 10–12 h |
| T12-07 | Support ticket classifier with a pretrained transformer | Phase 1 · Deep learning and transformers (applied) | Intermediate | 10–12 h |
| T12-08 | Semantic search over a product catalogue | Phase 1 · Deep learning and transformers (applied) | Advanced | 10–12 h |
| T12-09 | Invoice field extraction service for a finance team | Phase 2 · LLM APIs and prompting | Intermediate | 12–15 h |
| T12-10 | Customer knowledge-base assistant with citations | Phase 2 · RAG and vector databases | Intermediate | 12–15 h |
| T12-11 | Forward-deployed engagement: discovery to prototype | Phase 2 · Forward-deployed engineering practice | Intermediate | 12–15 h |
| T12-12 | CRM sandbox agent through MCP with approval | Phase 2 · Agents, tool use and integrations | Advanced | 15–18 h |
| T12-13 | Webhook-driven ticket triage integration | Phase 2 · Agents, tool use and integrations | Advanced | 12–15 h |
| T12-14 | Evaluation suite from a customer's own examples | Phase 2 · Evaluation and guardrails | Intermediate | 12–15 h |
| T12-15 | Hardening a prototype for production | Phase 2 · Forward-deployed engineering practice | Advanced | 12–15 h |
| T12-16 | Deploy into a separate customer account with Terraform | Phase 2 · Deploying into the customer's environment | Advanced | 12–15 h |
| T12-17 | Forward-deployed prototype with a partner organisation's data | Capstone · Forward Deployed Engineering | Capstone | 50–60 h |
| T12-18 | AI integration into a helpdesk with human approval | Capstone · Forward Deployed Engineering | Capstone | 50–60 h |
| T12-19 | Back-office document processing with a business-user front end | Capstone · Forward Deployed Engineering | Capstone | 50–60 h |
| T12-20 | Field service copilot for maintenance technicians | Capstone · Forward Deployed Engineering | Capstone | 50–60 h |

### T12-01 Customer data clean-up toolkit in pandas

*Phase 1 · Advanced Python and data libraries · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Customer data rarely arrives clean: duplicate customers, dates in four formats, phone numbers with and without country codes, and free-text city names. Build a reusable Python package that profiles a messy customer export, cleans it with documented rules and reports what changed, so the same clean-up can be rerun on next month's file.

**Implementation guidelines**

- Profile the data before changing anything and save the profile.
- Make every cleaning rule a small, tested function.
- Never drop a row silently: log what was removed and why.

**Tech stack.** Python, pandas, pytest, a synthetic messy customer CSV (generated with Faker)

**Step-by-step**

1. Generate a messy synthetic customer file with known problems.
2. Write a profiling function: nulls, duplicates, formats and outliers per column.
3. Write cleaning rules for names, dates, phone numbers and cities.
4. Add de-duplication with a clear matching rule.
5. Write a change report: rows changed, removed and flagged.
6. Add pytest tests for every rule.
7. Package it so it runs with one command on a new file.

**Deliverables.** Repository, tests, sample before-and-after files and the change report.

**Stretch goals.** Add fuzzy matching for near-duplicate customer names and measure false matches.

### T12-02 API connector library with retries and pagination

*Phase 1 · Data integration: SQL, APIs and files · Foundation · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** Every customer integration starts by pulling data from someone else's API, and most first attempts break on pagination, rate limits or expired tokens. Build a small connector library for a public REST API that handles authentication, pagination, retries with back-off and rate limits, and saves the results to PostgreSQL.

**Implementation guidelines**

- Read the API's documentation for limits before writing code.
- Make the connector safe to rerun: no duplicate rows.
- Test against recorded responses, not the live API.

**Tech stack.** Python, httpx or requests, tenacity, PostgreSQL, pytest with recorded responses, a public REST API (for example GitHub or a public open-data API)

**Step-by-step**

1. Choose the API and note its authentication, pagination and rate limits.
2. Write a client with authentication and a configurable base URL.
3. Add pagination and incremental fetching from the last run.
4. Add retries with exponential back-off and rate-limit handling.
5. Save results to PostgreSQL with upserts.
6. Record test responses and write tests, including failures.
7. Write a README for the next engineer.

**Deliverables.** Repository, tests and a README with usage examples.

**Stretch goals.** Add a webhook receiver so new records arrive without polling.

### T12-03 Spreadsheet-to-database migration for a small office

*Phase 1 · Data integration: SQL, APIs and files · Intermediate · 8–10 h · Solo · AI: explain only, no generated code*

**Problem statement.** A small office runs on a dozen Excel sheets that disagree with each other: stock in one, orders in another, customers in a third. Design a database for the office, migrate the sheets into it with validation, and give the staff the same reports they had, now from one source of truth.

**Implementation guidelines**

- Design the schema from how the office works, not from the sheet layout.
- Validate every row and keep a rejected-rows file for the office to fix.
- Reproduce the office's existing reports exactly before improving them.

**Tech stack.** Python, pandas, openpyxl, PostgreSQL, SQL, synthetic office spreadsheets

**Step-by-step**

1. Collect the sample sheets and list the entities and relationships.
2. Design and create the schema with keys and constraints.
3. Write the migration with validation and a rejected-rows report.
4. Reconcile totals between the sheets and the database.
5. Rebuild the office's three main reports in SQL.
6. Write instructions for the monthly import.
7. Present the migration and the reconciliation to the "office".

**Deliverables.** Repository, schema diagram, migration script, reconciliation report and SQL reports.

**Stretch goals.** Add a simple web form so staff enter new orders directly.

### T12-04 Churn prediction explained to a business owner

*Phase 1 · Machine learning fundamentals (applied) · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A subscription business wants to know which customers are about to leave and why. Build a churn model on a public telecom dataset, but judge it the way the owner will: which customers to call this week, how many of them would really have left, and what each call is worth.

**Implementation guidelines**

- Agree the business question and the cost of a missed churner before modelling.
- Compare against a simple baseline, such as "customers on monthly contracts".
- Explain the result in plain language with no jargon.

**Tech stack.** Python, pandas, scikit-learn, XGBoost, SHAP, a public telecom churn dataset

**Step-by-step**

1. Explore the data and define churn and the prediction window.
2. Build a baseline rule and measure it.
3. Train logistic regression and gradient-boosted models with cross-validation.
4. Choose a threshold from the cost of calls and missed churners.
5. Explain the main drivers with SHAP.
6. Produce the weekly call list.
7. Write a one-page note for the business owner.

**Deliverables.** Notebook, model, call list and the one-page business note.

**Stretch goals.** Estimate how much revenue the call list protects under stated assumptions.

### T12-05 Demand forecast baseline for a retail store

*Phase 1 · Machine learning fundamentals (applied) · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A store manager orders stock by feel and either runs out or throws food away. Build a weekly demand forecast for 20 products from public retail sales data, compare it with the manager's simple rule (last week's sales) and show where the forecast would have saved money.

**Implementation guidelines**

- Split by time: train on the past, test on the future.
- Measure error in units and in money, not only in a statistical score.
- Keep the manager's rule as the baseline to beat.

**Tech stack.** Python, pandas, scikit-learn, LightGBM, matplotlib, a public retail sales dataset

**Step-by-step**

1. Prepare weekly sales per product with calendar and price features.
2. Measure the baseline rule.
3. Train a gradient-boosted model with time-based validation.
4. Compare errors by product and find where the model loses.
5. Turn errors into stock-out and waste estimates.
6. Build a simple chart per product.
7. Write a recommendation for the manager.

**Deliverables.** Notebook, forecast file, comparison charts and the recommendation.

**Stretch goals.** Add a holiday and festival calendar and measure the improvement.

### T12-06 React dashboard for a model API

*Phase 1 · Web front ends for AI applications · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Customers judge an AI solution by the screen they use, not by the model. Put the churn or demand model behind a FastAPI endpoint and build a React dashboard that business users can use without training: filters, a sortable table, a chart, and a clear explanation of each prediction.

**Implementation guidelines**

- Design for a non-technical user: plain labels and no raw model scores.
- Show loading, empty and error states.
- Test with one person who has not seen the project.

**Tech stack.** React, TypeScript, Vite, a charting library, FastAPI, the model from an earlier project

**Step-by-step**

1. Wrap the model in a FastAPI endpoint with input validation.
2. Sketch the screens and agree them with the trainer.
3. Build the table with filters and sorting.
4. Add a chart and a detail view with the explanation.
5. Handle loading, empty and error states.
6. Run a usability test with one non-technical user and fix the top issues.
7. Write a short user guide.

**Deliverables.** Repository, screenshots, usability notes and the user guide.

**Stretch goals.** Add export to Excel and a shareable link for a filtered view.

### T12-07 Support ticket classifier with a pretrained transformer

*Phase 1 · Deep learning and transformers (applied) · Intermediate · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** A support team spends the first hour of every day sorting tickets into queues. Use a pretrained transformer to classify tickets into categories and urgency, measure it on held-out tickets, and decide which tickets are safe to route automatically and which a person should check.

**Implementation guidelines**

- Start with a simple keyword or TF-IDF baseline.
- Use the model's confidence to decide when to ask a person.
- Report errors per category, not only overall accuracy.

**Tech stack.** Python, Hugging Face Transformers, PyTorch, scikit-learn metrics, a public support-ticket dataset

**Step-by-step**

1. Prepare and split the ticket data.
2. Build and measure the baseline.
3. Fine-tune a small pretrained model for category and urgency.
4. Compare per-category results with the baseline.
5. Choose a confidence threshold for automatic routing.
6. Estimate how many tickets would be routed automatically.
7. Write a short note for the support manager.

**Deliverables.** Notebook, model, evaluation report and the note.

**Stretch goals.** Serve the model behind an API and call it from the React dashboard.

### T12-08 Semantic search over a product catalogue

*Phase 1 · Deep learning and transformers (applied) · Advanced · 10–12 h · Solo · AI: explain only, no generated code*

**Problem statement.** Customers search an online catalogue with words the catalogue does not use ("shoes for a wedding" instead of "formal footwear"). Build semantic search over a public product catalogue with embeddings, compare it with keyword search on real-looking queries, and put it behind a simple search page.

**Implementation guidelines**

- Write 30 test queries with the expected products before building.
- Combine keyword and semantic scores and measure both alone and together.
- Keep search under 300 ms.

**Tech stack.** Python, sentence-transformers, FAISS or pgvector, FastAPI, React, a public product dataset

**Step-by-step**

1. Prepare product text from titles, descriptions and attributes.
2. Build keyword search and measure it on the test queries.
3. Build embedding search and measure it.
4. Combine the two and tune the weights.
5. Serve it from FastAPI and build the search page.
6. Measure latency under light load.
7. Write up where semantic search helps and where it does not.

**Deliverables.** Repository, test queries, comparison table and a demo.

**Stretch goals.** Add filters (price, size, brand) that work together with semantic search.

### T12-09 Invoice field extraction service for a finance team

*Phase 2 · LLM APIs and prompting · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A finance team types fields from supplier invoices into the accounting system by hand. Build a service that takes an invoice PDF or image and returns the supplier, invoice number, dates, line items, tax and total as validated JSON, with a confidence flag for anything a person should check.

**Implementation guidelines**

- Define the output schema first and validate every response against it.
- Check the arithmetic: line items and tax must add up to the total.
- Send uncertain fields to a person instead of guessing.

**Tech stack.** Python, an LLM API with vision and structured output, Pydantic, FastAPI, pdfplumber, synthetic invoices in several layouts

**Step-by-step**

1. Create 40 synthetic invoices in at least five layouts, with the correct values.
2. Define the schema and validation rules.
3. Build extraction with structured output.
4. Add arithmetic and format checks with flags.
5. Measure field accuracy, flags and cost per invoice.
6. Improve the prompt from the errors.
7. Build a simple review screen for flagged invoices.

**Deliverables.** Repository, test invoices, accuracy report and cost per invoice.

**Stretch goals.** Export approved invoices to an accounting system's import format.

### T12-10 Customer knowledge-base assistant with citations

*Phase 2 · RAG and vector databases · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A software customer's support team answers questions from a help centre of 300 articles. Build an assistant that answers from those articles only, cites the article for every claim, says when it does not know, and can be updated when articles change.

**Implementation guidelines**

- Build the evaluation set of questions and expected sources first.
- Refuse to answer when retrieval finds nothing relevant.
- Re-index changed articles without rebuilding everything.

**Tech stack.** Python, an LLM API, pgvector or Chroma, LangChain or LlamaIndex, FastAPI, React, a public help-centre or documentation site

**Step-by-step**

1. Collect the articles and write 50 test questions with expected sources.
2. Parse and chunk the articles and build the index.
3. Build retrieval and grounded answers with citations.
4. Measure retrieval hit rate and answer correctness.
5. Add refusal for out-of-scope questions.
6. Add incremental re-indexing.
7. Build the chat screen with source links.

**Deliverables.** Repository, evaluation set and results, and a demo.

**Stretch goals.** Add a feedback button and a weekly report of unanswered questions.

### T12-11 Forward-deployed engagement: discovery to prototype

*Phase 2 · Forward-deployed engineering practice · Intermediate · 12–15 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Forward-deployed engineers sit with a client, find a problem worth solving with AI and build a prototype fast. With the trainer (or a real campus office) as the client, run discovery, scope an AI use case, build a prototype in a week and present the business case.

**Implementation guidelines**

- Start from the client's process and pain, not from the technology.
- Define success metrics and a baseline before building.
- Be honest about limits, risks and costs.

**Tech stack.** Interview notes, a process map, an LLM API, Streamlit or a simple web front end, slides

**Step-by-step**

1. Interview the client and map the process.
2. List 3 candidate AI use cases and score them by value, feasibility and risk.
3. Agree one use case, its success metric and the data available.
4. Build the prototype in short iterations with client feedback.
5. Measure it against the baseline.
6. Estimate running costs and the work needed for production.
7. Present the demo and business case.

**Deliverables.** Discovery notes, the use-case scoring, the prototype, measurements and the presentation.

**Stretch goals.** Write the production rollout plan, including monitoring and support.

### T12-12 CRM sandbox agent through MCP with approval

*Phase 2 · Agents, tool use and integrations · Advanced · 15–18 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Sales staff spend hours updating the CRM after calls. Build an agent that reads call notes, finds the right account and contact in a CRM sandbox, proposes updates (next steps, stage, follow-up tasks) through an MCP server, and applies them only after the salesperson approves.

**Implementation guidelines**

- Give the agent only the tools it needs, with read and write tools separated.
- Show every proposed change as a diff for approval.
- Log every tool call with its inputs and results.

**Tech stack.** Python, an LLM API with tool calling, the MCP Python SDK, LangGraph, a free CRM developer sandbox or a mock CRM API, FastAPI

**Step-by-step**

1. Set up the CRM sandbox and list the objects and fields involved.
2. Build an MCP server with search, read and update tools.
3. Build the agent that turns call notes into proposed updates.
4. Add the approval step showing each change.
5. Test on 20 synthetic call notes, including ambiguous ones.
6. Measure correct updates, wrong matches and approval rate.
7. Write the security notes: permissions, logging and failure handling.

**Deliverables.** Repository, MCP server, test results and security notes.

**Stretch goals.** Add a daily summary of pipeline changes for the sales manager.

### T12-13 Webhook-driven ticket triage integration

*Phase 2 · Agents, tool use and integrations · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A customer wants AI triage inside the helpdesk they already use, not in a new tool. Build an integration that receives new tickets by webhook, classifies them, drafts a first reply from the knowledge base, and writes the category, priority and draft back to the helpdesk through its API.

**Implementation guidelines**

- Verify webhook signatures and ignore duplicate deliveries.
- Never block the helpdesk: queue the work and respond to the webhook quickly.
- Write drafts as internal notes, never as public replies.

**Tech stack.** Python, FastAPI, an LLM API, a helpdesk with a free developer plan or a mock helpdesk API, a queue (Redis), PostgreSQL

**Step-by-step**

1. Set up the helpdesk sandbox and register the webhook.
2. Build the receiver with signature checks and de-duplication.
3. Queue tickets and process them with a worker.
4. Classify, prioritise and draft replies.
5. Write results back through the API with retries.
6. Test failures: API down, bad payloads, duplicate events.
7. Measure processing time and triage accuracy on 50 tickets.

**Deliverables.** Repository, integration diagram, failure-test results and accuracy report.

**Stretch goals.** Add a dashboard of triage accuracy using agents' corrections.

### T12-14 Evaluation suite from a customer's own examples

*Phase 2 · Evaluation and guardrails · Intermediate · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Customers trust an AI solution only when it is tested on their cases, not on a benchmark. Take an existing assistant (from an earlier project), collect 60 examples in the "customer's" words with expected outcomes, and build an evaluation suite that runs on every change and produces a report the customer can read.

**Implementation guidelines**

- Write examples with the customer, including the awkward and the out-of-scope ones.
- Check the judge against human labels before trusting it.
- Make the report readable by a non-engineer.

**Tech stack.** Python, pytest, an LLM API, an LLM-as-judge rubric, GitHub Actions, a simple HTML report

**Step-by-step**

1. Collect and label 60 examples with the "customer" (trainer or peer).
2. Write deterministic checks where possible (format, citations, refusals).
3. Write a judge rubric and calibrate it on 20 labelled answers.
4. Run the suite in CI on every pull request.
5. Produce a plain-language report with pass rates and failing examples.
6. Make one change to the assistant and show the before-and-after report.
7. Write the acceptance criteria the customer would sign.

**Deliverables.** Repository, evaluation set, CI run history and the customer report.

**Stretch goals.** Add cost and latency budgets that fail the build when exceeded.

### T12-15 Hardening a prototype for production

*Phase 2 · Forward-deployed engineering practice · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Prototypes impress in demos and then fail on the first busy day. Take a prototype from an earlier project and harden it: structured logging, error handling and retries, timeouts, rate limits, caching, cost limits and a runbook, then prove it with a failure and load test.

**Implementation guidelines**

- List the ways it can fail before fixing anything.
- Give every external call a timeout, a retry policy and a fallback.
- Write the runbook for the person on call, not for yourself.

**Tech stack.** Python, FastAPI, Redis, structured logging, OpenTelemetry, Locust or k6, Docker

**Step-by-step**

1. Review the prototype and list failure modes and risks.
2. Add structured logs, request IDs and traces.
3. Add timeouts, retries and graceful fallbacks for the LLM and other services.
4. Add caching and a per-user rate limit and daily cost cap.
5. Run a load test and a test with the LLM API switched off.
6. Fix what broke and run the tests again.
7. Write the runbook.

**Deliverables.** Repository, failure-mode list, test results before and after, and the runbook.

**Stretch goals.** Add an alert that fires when error rate or cost per hour crosses a limit.

### T12-16 Deploy into a separate customer account with Terraform

*Phase 2 · Deploying into the customer's environment · Advanced · 12–15 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Forward-deployed engineers ship into the customer's cloud account, not their own. Using two AWS accounts (or two Azure subscriptions), treat one as the customer's: deploy an AI application into it with Terraform, using only the access the customer grants, private networking, secrets in the customer's vault and monitoring the customer can see.

**Implementation guidelines**

- Ask for the least access needed and write down why each permission is required.
- Keep everything in code, so the customer can rebuild it.
- Set a budget alert in both accounts before starting and destroy resources after the review.

**Tech stack.** Terraform, AWS (ECS Fargate or Lambda, S3, Secrets Manager, CloudWatch, IAM roles across accounts) or the Azure equivalents, Docker, GitHub Actions with OpenID Connect

**Step-by-step**

1. Write the access request the "customer" would approve.
2. Set up cross-account access with a role, not long-lived keys.
3. Write Terraform for the network, compute, storage and secrets.
4. Deploy from GitHub Actions with OpenID Connect.
5. Add logs, metrics and an alert the customer can see.
6. Destroy and rebuild from scratch to prove it works.
7. Write the handover note for the customer's IT team.

**Deliverables.** Repository, Terraform code, access request, screenshots of the deployment and the handover note.

**Stretch goals.** Add a second environment (staging) with the same code and different settings.

### T12-17 Forward-deployed prototype with a partner organisation's data

*Capstone · Forward Deployed Engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Work with a partner organisation (a campus department, an NGO or a local business arranged by LPU) on a problem it actually has, using data it can share safely. Deliver a working AI prototype, an evaluation with the partner's own examples and a handover package.

**Implementation guidelines**

- Sign a data-use agreement and anonymise data before it leaves the partner.
- Meet the partner weekly and record decisions.
- Measure success in the partner's terms.

**Tech stack.** Chosen by the use case: an LLM API, RAG or agents, Python, a simple front end, AWS

**Step-by-step**

1. Hold discovery sessions and write the problem statement and success metrics.
2. Agree data access and anonymisation.
3. Build a first prototype within two weeks and show it.
4. Iterate on feedback and build the evaluation with the partner's examples.
5. Estimate costs and the operating model.
6. Prepare the handover: documentation, a runbook and known limits.
7. Present to the partner and the panel.

**Deliverables.** Prototype, evaluation report, handover package, partner feedback and presentation.

**Stretch goals.** Run a two-week pilot with real users and report usage.

### T12-18 AI integration into a helpdesk with human approval

*Capstone · Forward Deployed Engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A customer's IT helpdesk handles 400 tickets a day in an existing ticketing system. Integrate AI into that system rather than replacing it: triage, suggested replies from the knowledge base, an agent that can run safe actions (password-reset link, access request, status check) through MCP tools after an agent approves, and a weekly report for the helpdesk manager.

**Implementation guidelines**

- Work inside the customer's tool and workflow; do not ask staff to change screens.
- Separate suggest-only features from actions, and require approval for every action.
- Measure against the helpdesk's current handling time and first-response time.
- Write the security and data-handling notes the customer's IT team would ask for.

**Tech stack.** Python, FastAPI, an LLM API, MCP servers, LangGraph, a ticketing sandbox or mock API, PostgreSQL with pgvector, React, Docker, AWS

**Step-by-step**

1. Map the helpdesk's current process and baseline measures.
2. Build ticket ingestion and triage.
3. Build suggested replies with retrieval over the knowledge base.
4. Build MCP tools for three safe actions with approval.
5. Run a simulated week of 1,000 synthetic tickets.
6. Measure handling time, accuracy and approval rates against the baseline.
7. Hand over with a runbook and present to the "customer".

**Deliverables.** Repository, architecture and security notes, simulation results, runbook and presentation.

**Stretch goals.** Add a self-service portal for employees that uses the same tools.

### T12-19 Back-office document processing with a business-user front end

*Capstone · Forward Deployed Engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A logistics company's back office keys in data from bills of lading, delivery notes and invoices, about 2,000 documents a week. Build an end-to-end pipeline: upload or email intake, classification, field extraction, validation against the company's records, an exception queue for staff, and export to their system, with a front end the staff can use on day one.

**Implementation guidelines**

- Time the manual process first so the improvement can be measured.
- Validate extracted fields against reference data (customers, routes, rates).
- Design the exception screen with the staff who will use it.
- Keep an audit trail of every change a person makes.

**Tech stack.** Python, an LLM API with vision, FastAPI, PostgreSQL, a queue, React, S3, Docker, AWS, synthetic logistics documents

**Step-by-step**

1. Collect synthetic samples of each document type and time the manual process.
2. Build intake and classification.
3. Build extraction and validation per document type.
4. Build the exception queue and review screen.
5. Build the export in the company's import format.
6. Run 500 documents end to end and measure accuracy, time and cost.
7. Train "staff" (another team) and present the results.

**Deliverables.** Repository, measurements against the manual process, user guide and presentation.

**Stretch goals.** Add email intake that reads attachments from a shared mailbox.

### T12-20 Field service copilot for maintenance technicians

*Capstone · Forward Deployed Engineering · Capstone · 50–60 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Technicians who repair equipment at customer sites lose time searching manuals and past job notes on a phone. Build a mobile-friendly copilot that answers from equipment manuals and past jobs, lets the technician describe a fault by voice or photo, suggests checks in order, and writes the job report at the end.

**Implementation guidelines**

- Ride along (or interview) to understand the technician's day before designing.
- Cite the manual page for every suggested check.
- Make it usable with one hand and a poor connection.
- Never suggest an unsafe step; flag safety warnings from the manual first.

**Tech stack.** Python, an LLM API with vision and speech-to-text, RAG over public equipment manuals, FastAPI, React (mobile-first), PostgreSQL, AWS

**Step-by-step**

1. Interview a technician or a lab assistant and map a typical job.
2. Index public manuals and synthetic past job notes.
3. Build fault diagnosis with cited, ordered checks.
4. Add voice and photo input.
5. Build the job-report writer and review screen.
6. Test on 30 synthetic fault scenarios with the expected fix.
7. Present the copilot, its accuracy and a rollout plan.

**Deliverables.** Repository, evaluation results, field-test notes and presentation.

**Stretch goals.** Add offline mode with the most-used manuals cached on the device.
