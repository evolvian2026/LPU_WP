# Technical training tracks: industry projects (set 2)

Hitbullseye × Lovely Professional University · 20 more projects per track, 240 in all · intermediate to advanced · real-world use cases with business value · December 2026

Set 1 gave every track 20 projects that build skills step by step. This second set adds 20 more per track, 240 in all, at intermediate to advanced level. Each one starts from a real business problem in a named industry, states the business value and the KPI that shows it, and asks students to work the way industry teams do: realistic data volumes, failure handling, security, monitoring, cost and a business case. The format matches set 1: problem statement, implementation guidelines, tech stack, step-by-step instructions, deliverables and stretch goals. Numbering continues from set 1, so set 2 projects are numbered 21 to 40 in each track.

## How to use this catalogue

- **Order.** Projects 21–27 are intermediate, 28–36 advanced and 37–40 industry capstones for teams of 3 to 4. Each project names the module it builds on; most need Phase 2 skills. In T5 and T6 the projects are split by lane.
- **Who takes them.** Students who have completed the set 1 minimum take at least 2 set 2 projects. Strong students and teams may take a set 2 industry capstone in place of a set 1 capstone. Students in the Higher bucket after Phase 1 start set 2 from the first week of Phase 2. Trainers can also use them for hackathons, internships and placement portfolios.
- **Effort.** Intermediate projects take 15 to 25 h, advanced projects 25 to 40 h and industry capstones 60 to 80 h per team, including class lab time and self-practice.
- **Business value.** Each project states the value to the business and the KPI to measure. Students measure it on their own system (before and after, or against a baseline) or estimate it with stated assumptions. They do not claim results they did not measure.
- **Data.** Use public or synthetic data at realistic volumes. No real customer, patient, student or financial records. Where a project names a public dataset or API, any equivalent will do.
- **Cloud.** Projects use the track's default cloud; the table below gives the equivalent on the other cloud. Set a budget alert first, use the smallest sizes and delete resources after the review.

### Standards for every project

- A Git repository from day one, with small, meaningful commits; for team projects, feature branches and reviewed pull requests.
- A README with the problem, how to run it, screenshots, design decisions and known limits.
- Automated tests for the core logic, and a CI run on every push for Phase 2 and capstone projects.
- No secrets in code: environment variables locally, the cloud's secret store when deployed.
- Input validation and clear error messages; no stack traces shown to users.
- For Phase 2 and capstone projects: a 3-minute demo video and a live or recorded deployment.
- A viva: the student explains any line of the code and any design choice. Code the student cannot explain earns no credit.
- A one-page business case: the problem, who pays for it today, the KPI the project moves and how it was measured.
- Numbers in the business case come from the project's own measurements or stated assumptions, never invented results.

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
| Working solution | 25 | Meets the problem statement at realistic data volumes; handles failures named in the steps. |
| Architecture and code quality | 20 | Sound design with trade-offs written down; readable, structured code. |
| Testing and reliability | 15 | Automated tests at the right layers; load, failure or accuracy tests where the project calls for them. |
| Operations and security | 15 | Deployed and observable; least privilege, secrets handled, data protected. |
| Business value | 15 | The KPI is defined, measured before and after (or estimated with stated assumptions) and explained. |
| Presentation and viva | 10 | A demo and business case a client would follow; the student can defend every choice. |

## T1 Java Full Stack

Cloud: Azure (default) · 30 h.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T1-21 | Loan EMI and eligibility API for a lending company | BFSI · NBFC lending | Intermediate | 15–20 h |
| T1-22 | GST e-invoice generator and validator | Retail and SMB · tax compliance | Intermediate | 18–22 h |
| T1-23 | Appointment reminders to reduce no-shows | Healthcare · clinic operations | Intermediate | 15–20 h |
| T1-24 | Inventory reorder-point and stock alert service | Retail · supply chain | Intermediate | 18–22 h |
| T1-25 | Employee expense claims with policy checks | Enterprise · finance operations | Intermediate | 18–22 h |
| T1-26 | Feature-flag service with gradual rollouts | SaaS · release engineering | Intermediate | 18–22 h |
| T1-27 | Personal-data access and erasure service for DPDP compliance | Compliance · data protection | Intermediate | 18–22 h |
| T1-28 | Double-entry payment ledger with reconciliation | Fintech · payments | Advanced | 25–35 h |
| T1-29 | Event-driven order pipeline with Kafka and the outbox pattern | E-commerce · order processing | Advanced | 30–40 h |
| T1-30 | Multi-tenant subscription billing service | SaaS · billing | Advanced | 30–40 h |
| T1-31 | Real-time card fraud rules with Kafka Streams | BFSI · fraud prevention | Advanced | 30–40 h |
| T1-32 | Product search with relevance tuning in OpenSearch | E-commerce · search | Advanced | 25–35 h |
| T1-33 | High-volume policy statements with Spring Batch | Insurance · operations | Advanced | 25–35 h |
| T1-34 | API gateway with rate limiting and observability | Platform engineering · APIs | Advanced | 25–35 h |
| T1-35 | Performance turnaround of a slow Spring Boot service | Any industry · performance engineering | Advanced | 25–35 h |
| T1-36 | Resilient integration with an unreliable logistics partner API | Logistics · shipping integration | Advanced | 25–35 h |
| T1-37 | B2B procurement portal | Manufacturing · procurement | Capstone | 60–80 h |
| T1-38 | Multi-warehouse order management system | E-commerce and logistics · fulfilment | Capstone | 60–80 h |
| T1-39 | Digital lending platform from application to disbursal | Fintech · digital lending | Capstone | 60–80 h |
| T1-40 | Restaurant chain POS with kitchen display and central analytics | Food and beverage · retail operations | Capstone | 60–80 h |

### T1-21 Loan EMI and eligibility API for a lending company

*BFSI · NBFC lending · Phase 2 · Spring Boot, JPA, REST · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A non-banking finance company quotes personal loans by spreadsheet, so branch staff take a day to tell customers what they can borrow and the EMI schedules sometimes contain rounding errors. Build an API that checks eligibility from income, existing obligations and credit score, offers loan amounts and tenures, and generates exact amortisation schedules.

**Business value.** Customers get an answer in seconds instead of a day, and schedules are accurate to the paisa. Measure: quote turnaround time, and schedule differences against a reference calculator (target: zero).

**Implementation guidelines**

- Do all money arithmetic in BigDecimal with an explicit rounding mode, and round each instalment the way the lender's policy says.
- Keep eligibility rules (FOIR limit, minimum score, age at maturity) in configuration, not code.
- Make the final instalment absorb rounding differences so the schedule closes exactly at zero.
- Return the reasons for any decline, so staff can explain it.

**Tech stack.** Java 21, Spring Boot 3, Spring Web, Bean Validation, BigDecimal and MathContext, PostgreSQL, springdoc-openapi, JUnit 5, Postman

**Step-by-step**

1. Write the rules: FOIR (fixed obligations to income ratio) of at most 50%, minimum credit score 700, and age at loan maturity of 60 or less.
2. Implement the EMI formula and the month-by-month amortisation schedule (interest, principal, balance).
3. Implement eligibility: the maximum EMI the customer can afford, then the maximum loan amount for each tenure.
4. Expose POST /quotes and GET /quotes/{id}/schedule and store quotes for audit.
5. Add prepayment: recalculate the schedule with reduced tenure or reduced EMI.
6. Test against a reference calculator for 50 random loans and for the boundary cases.
7. Document the API and write the one-page business case.

**Deliverables.** Repository, API documentation, test report against the reference and the business case.

**Stretch goals.** Add floating-rate loans whose rate changes mid-tenure, and export the schedule as a PDF.

### T1-22 GST e-invoice generator and validator

*Retail and SMB · tax compliance · Phase 2 · Spring Boot, JPA, REST · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Businesses above the GST turnover threshold must report B2B invoices to the Invoice Registration Portal (IRP) and print the signed QR code it returns. A distributor's invoices are often rejected for format errors, which delays dispatch. Build a service that turns orders into e-invoice JSON in the government schema, validates it before submission, sends it to a mock IRP and prints invoices with the QR code.

**Business value.** Fewer rejected invoices and no dispatch delays caused by invoice errors. Measure: validation errors caught before submission, and first-time acceptance rate at the mock IRP.

**Implementation guidelines**

- Model the published e-invoice schema (INV-01) and validate against it before any submission.
- Calculate tax per line: CGST and SGST within a state, IGST between states, by HSN code and rate.
- Store the IRN and acknowledgement and make submission idempotent, so a retry does not register an invoice twice.
- Never call the real government portal; use the mock.

**Tech stack.** Java 21, Spring Boot 3, JSON Schema validation (networknt json-schema-validator), PostgreSQL, OpenPDF or iText, ZXing (QR codes), WireMock as the mock IRP, JUnit 5

**Step-by-step**

1. Study the e-invoice schema and list the mandatory fields.
2. Model orders, customers (GSTIN, state code), items (HSN, rate) and invoices.
3. Generate the e-invoice JSON from an order with tax calculations.
4. Validate with the JSON schema plus business rules (GSTIN format, state-code match, totals add up).
5. Submit to the WireMock IRP, which returns an IRN and signed QR data or an error.
6. Generate the PDF invoice with the QR code.
7. Test with 30 orders, including deliberately wrong ones, and report what was caught.

**Deliverables.** Repository, sample invoices, validation report and business case.

**Stretch goals.** Add credit notes and cancellation within the allowed window.

### T1-23 Appointment reminders to reduce no-shows

*Healthcare · clinic operations · Phase 2 · Spring Boot · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A diagnostics chain loses revenue when patients miss booked slots, and its staff phone patients one by one to remind them. Build a reminder service that sends messages at configurable times before each appointment, lets patients confirm, cancel or reschedule by link, and releases cancelled slots to the waiting list.

**Business value.** Fewer empty slots and less staff time spent on reminder calls. Measure, on simulated data: share of cancelled slots refilled, confirmation rate, and staff calls avoided.

**Implementation guidelines**

- Schedule reminders from appointment data; never send twice (idempotency key per appointment and reminder type).
- Use signed, expiring links for confirm and cancel; no login needed.
- Respect quiet hours (no messages between 21:00 and 08:00) and the patient's language choice.
- Keep patient data minimal in messages: no test names or results.

**Tech stack.** Java 21, Spring Boot 3, Spring Scheduler or Quartz, PostgreSQL, Thymeleaf message templates, an email sandbox (Mailtrap) and an SMS or WhatsApp sandbox (for example Twilio trial), Azure Container Apps

**Step-by-step**

1. Model appointments, patients, reminder rules and message logs.
2. Implement reminder rules: 24 hours and 2 hours before, configurable per branch.
3. Build the scheduler that finds due reminders and queues messages.
4. Send through the sandbox providers and record delivery status.
5. Build signed links for confirm, cancel and reschedule.
6. Offer released slots to the waiting list automatically.
7. Simulate a month of appointments and report the measures; deploy to Azure.

**Deliverables.** Repository, message templates, simulation report, deployment and business case.

**Stretch goals.** Add a no-show risk score from history and send an extra reminder to high-risk patients.

### T1-24 Inventory reorder-point and stock alert service

*Retail · supply chain · Phase 2 · Spring Boot, JPA, REST · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A chain of 20 pharmacy stores both runs out of fast-moving medicines and holds expired stock of slow ones, because reorder decisions are made by feel. Build a service that computes reorder points and safety stock per item and store from sales history, raises reorder suggestions every night and flags items nearing expiry.

**Business value.** Fewer stock-outs and less expired stock. Measure on 6 months of synthetic data: stock-out days and units expired with the rules compared with the current "order when it looks low" baseline.

**Implementation guidelines**

- Calculate safety stock from demand variability and lead time (for example Z × σ × √lead time), and explain the formula in the README.
- Run the nightly calculation as a restartable Spring Batch job.
- Use FEFO (first expiry, first out) logic for batch-tracked items.
- Let store managers override suggestions, and record why.

**Tech stack.** Java 21, Spring Boot 3, Spring Batch, PostgreSQL, React for the dashboard, JUnit 5, Azure

**Step-by-step**

1. Generate 6 months of synthetic sales with seasonality for 500 items across 20 stores.
2. Compute average daily demand, its variability and the reorder point per item and store.
3. Build the nightly batch job that writes reorder suggestions.
4. Add expiry tracking by batch and near-expiry alerts (90, 60 and 30 days).
5. Build the dashboard: suggestions, overrides and alerts.
6. Simulate the period with and without the rules and compare stock-outs and expiry.
7. Write the business case with the comparison.

**Deliverables.** Repository, simulation results, dashboard and business case.

**Stretch goals.** Suggest transfers of near-expiry stock to stores where it sells faster.

### T1-25 Employee expense claims with policy checks

*Enterprise · finance operations · Phase 2 · Spring Boot, Spring Security · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An IT services firm processes thousands of travel and expense claims a month by email. Finance staff check each one against policy by hand, and violations slip through. Build a claims system with receipt uploads, automatic policy checks (limits by grade and city tier, duplicate receipts, weekend claims), multi-level approval and payout export.

**Business value.** Faster reimbursement and fewer policy violations paid out. Measure: claims auto-approved within policy, violations caught by rules in a seeded test set, and approval turnaround time.

**Implementation guidelines**

- Express policy as data (limits by grade, category and city tier) so finance can change it without a release.
- Detect duplicate receipts with a hash of the file plus amount and date.
- Route approvals by amount and exceptions; record every decision.
- Export approved claims in a bank bulk-payment file format (CSV layout).

**Tech stack.** Java 21, Spring Boot 3, Spring Security, PostgreSQL, Azure Blob Storage for receipts, React, JUnit 5, Azure Container Apps

**Step-by-step**

1. Model employees, grades, policies, claims, line items, receipts and approvals.
2. Build claim entry with receipt upload to Blob Storage.
3. Implement the policy engine and show each violation with the rule that failed.
4. Implement duplicate detection.
5. Implement approval routing: manager, then finance for exceptions or large amounts.
6. Generate the payout file for approved claims.
7. Seed 300 claims with known violations, measure detection and present.

**Deliverables.** Repository, policy configuration, test results, deployment and business case.

**Stretch goals.** Read receipt amounts automatically with an OCR or vision API and compare with the entered amount.

### T1-26 Feature-flag service with gradual rollouts

*SaaS · release engineering · Phase 2 · Spring Boot microservices intro · Intermediate · 18–22 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company's risky features go to all users at once, and turning one off needs a redeploy. Build a feature-flag service: flags with targeting rules (user, tenant, percentage), a low-latency evaluation SDK for Java services, an admin UI and an audit trail, so features can be released gradually and switched off in seconds.

**Business value.** Smaller blast radius for bad releases, and recovery without redeploying. Measure: time to switch off a feature (target: under 30 seconds to all instances) and evaluation latency added per request.

**Implementation guidelines**

- Evaluate flags in the client SDK from a local cache; never make a network call per check.
- Use consistent hashing on user id so a user stays in the same percentage bucket.
- Push changes to SDKs and fall back to the last known values if the service is down.
- Audit every flag change with who, when and why.

**Tech stack.** Java 21, Spring Boot 3, PostgreSQL, server-sent events or polling for updates, Caffeine cache, React admin UI, JUnit 5, Docker Compose, Azure

**Step-by-step**

1. Design the flag model: key, variants, targeting rules, percentage rollout, kill switch.
2. Build the flag service and admin API with audit logging.
3. Build the Java SDK with a local cache and streaming updates.
4. Implement bucketing with consistent hashing and test its distribution.
5. Build the admin UI to create flags and change rollouts.
6. Integrate the SDK into a demo service and run a gradual rollout from 5% to 100%.
7. Measure update propagation time and evaluation latency.

**Deliverables.** Repository (service, SDK, UI), propagation and latency measurements, business case.

**Stretch goals.** Add an automatic kill switch triggered by an error-rate alarm.

### T1-27 Personal-data access and erasure service for DPDP compliance

*Compliance · data protection · Phase 2 · Spring Boot, JPA · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Under India's Digital Personal Data Protection Act 2023, users can ask what personal data a company holds and ask for it to be corrected or erased. An e-commerce company handles these requests by emailing teams, and requests get lost. Build a service that receives requests, verifies identity, finds the user's data across services, exports or erases it, and tracks each request to closure.

**Business value.** Requests answered on time, with an auditable record of each one. Measure: request turnaround time, share of systems covered automatically, and audit-trail completeness.

**Implementation guidelines**

- Keep a registry of where personal data lives (service, table, fields) and use it to drive export and erasure.
- Erase or anonymise depending on legal retention needs (for example invoices kept for tax law, with personal fields masked).
- Require identity verification before acting, and log every step.
- Use synthetic users only.

**Tech stack.** Java 21, Spring Boot 3, Hibernate Envers (audit history), PostgreSQL, Spring Security, a mock set of 3 downstream services, JUnit 5

**Step-by-step**

1. Build the data registry for the 3 mock services.
2. Build request intake with identity verification by one-time code.
3. Implement export: gather data from each service into a JSON and PDF bundle.
4. Implement erasure and anonymisation with retention exceptions.
5. Track each request's status and deadline, with escalation.
6. Keep an audit trail with Envers and a report for the data protection officer.
7. Test on 50 synthetic users and verify that no personal field remains after erasure.

**Deliverables.** Repository, data registry, test evidence, audit report and business case.

**Stretch goals.** Add consent management (record, withdraw and check consent per purpose).

### T1-28 Double-entry payment ledger with reconciliation

*Fintech · payments · Phase 2 · Spring Boot, JPA · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A payments start-up keeps balances as a single number per wallet, and when money goes missing nobody can explain why. Build a double-entry ledger in which every movement is a balanced journal entry, balances are derived from entries, and a daily reconciliation matches the ledger against the bank's settlement file and lists every mismatch.

**Business value.** Every rupee can be explained, and finance stops spending days on manual reconciliation. Measure: unreconciled items found and explained in a seeded test, reconciliation run time, and ledger invariants holding under concurrent load.

**Implementation guidelines**

- Enforce the invariant that debits equal credits for every journal entry, in code and with a database check.
- Make entries immutable; correct mistakes with reversing entries.
- Require idempotency keys on every API that moves money.
- Reconcile on amount, date and reference, and classify mismatches (missing in bank, missing in ledger, amount differs).

**Tech stack.** Java 21, Spring Boot 3, PostgreSQL (SERIALIZABLE or row locking), Flyway, Spring Batch for reconciliation, Testcontainers, k6 or Gatling

**Step-by-step**

1. Design the chart of accounts (customer wallets, settlement, fees, suspense).
2. Implement journal entries and derived balances.
3. Implement wallet top-up, transfer, refund and fee posting as balanced entries.
4. Add idempotency and concurrency control; prove no lost updates with 500 parallel transfers.
5. Generate a synthetic bank settlement file with planted mismatches.
6. Build the reconciliation batch and the exceptions report.
7. Write the business case with the reconciliation results.

**Deliverables.** Repository, invariant tests, load-test results, reconciliation report and business case.

**Stretch goals.** Add month-end closing with a trial balance and a locked period.

### T1-29 Event-driven order pipeline with Kafka and the outbox pattern

*E-commerce · order processing · Phase 2 · Spring Boot microservices · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** During sales, an online store loses orders and occasionally ships twice, because its services call each other directly and a failure halfway leaves them out of step. Rebuild the order flow as events on Kafka: the order, payment, inventory and shipping services react to events, with the transactional outbox pattern so no event is lost and idempotent consumers so none is applied twice.

**Business value.** No lost or duplicate orders during peak traffic. Measure under load with injected failures: orders lost (target 0), duplicate side effects (target 0), and end-to-end throughput.

**Implementation guidelines**

- Write the business change and the outbox record in the same database transaction.
- Make every consumer idempotent with a processed-message table keyed by event id.
- Model the order as a saga with compensating actions (release stock, refund payment).
- Send messages that keep failing to a dead-letter topic and alert on it.

**Tech stack.** Java 21, Spring Boot 3, Spring for Apache Kafka, PostgreSQL per service, the transactional outbox (Debezium or a polling publisher), Docker Compose, Testcontainers, Gatling

**Step-by-step**

1. Define the events and their schemas (OrderPlaced, PaymentCaptured, StockReserved, OrderShipped and the failure events).
2. Build the four services with their own databases.
3. Implement the outbox and the relay to Kafka.
4. Implement idempotent consumers and the saga with compensations.
5. Add dead-letter topics and a replay tool.
6. Load-test while killing services and brokers at random, then count lost and duplicate effects.
7. Present the architecture, the failure tests and the business case.

**Deliverables.** Repository, event catalogue, failure-test report and business case.

**Stretch goals.** Add an order-status projection (CQRS read model) for customer queries.

### T1-30 Multi-tenant subscription billing service

*SaaS · billing · Phase 2 · Spring Boot, JPA · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A B2B SaaS company bills its customers by hand from a spreadsheet: plan changes in mid-month, seat counts and usage charges cause errors and disputes. Build a multi-tenant billing service with plans, seats, usage metering, proration on upgrades and downgrades, monthly invoices with GST, and dunning for failed payments.

**Business value.** Accurate invoices and fewer billing disputes. Measure: invoice accuracy against hand-calculated cases (target 100%), and time to generate a month's invoices for 1,000 tenants.

**Implementation guidelines**

- Isolate tenants at the data layer and prove it with tests.
- Prorate by day with clear rounding rules, and explain each charge on the invoice.
- Meter usage as immutable events and aggregate them at billing time.
- Retry failed payments on a schedule and suspend after the grace period.

**Tech stack.** Java 21, Spring Boot 3, Hibernate tenant filters or a tenant-id discriminator, PostgreSQL, Spring Batch, a payment gateway sandbox, JUnit 5

**Step-by-step**

1. Model tenants, plans, subscriptions, seats, usage events and invoices.
2. Implement plan changes with proration.
3. Implement usage metering and aggregation.
4. Generate monthly invoices with GST as a batch job for 1,000 tenants.
5. Integrate sandbox payments and implement dunning.
6. Write 40 hand-calculated test cases, including mid-month changes, and check every invoice.
7. Write the business case.

**Deliverables.** Repository, test cases, batch performance results and business case.

**Stretch goals.** Add annual plans with discounts and credit notes for downgrades.

### T1-31 Real-time card fraud rules with Kafka Streams

*BFSI · fraud prevention · Phase 2 · Spring Boot microservices · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A card issuer reviews suspicious transactions the next day, after the money has gone. Build a streaming service that scores each card transaction within milliseconds using windowed rules (velocity, impossible travel, unusual amount for the customer, new merchant category), blocks or flags it and sends alerts to an analyst queue.

**Business value.** Fraud is caught at authorisation time instead of the next day. Measure on a synthetic stream with labelled fraud: detection rate, false-positive rate and p99 decision latency.

**Implementation guidelines**

- Keep per-card state in Kafka Streams state stores with windowing.
- Make rules configurable and version them, and record which rule fired.
- Tune thresholds on a validation stream, then report on a separate test stream.
- Generate synthetic data only.

**Tech stack.** Java 21, Kafka, Kafka Streams (windowed aggregations, state stores), Spring Boot, PostgreSQL for alerts, a Python or Java transaction generator, Grafana (optional)

**Step-by-step**

1. Build a generator with normal customer behaviour and planted fraud patterns.
2. Implement rules: more than 5 transactions in 10 minutes, two cities too far apart for the time between them, amount above 5× the customer's average, first use in a risky category.
3. Combine rule outputs into a score with block, review and allow decisions.
4. Write alerts to an analyst queue with the evidence.
5. Measure latency at 1,000 transactions per second.
6. Tune on the validation stream and report detection and false positives on the test stream.
7. Present results and the business case.

**Deliverables.** Repository, generator, results report and business case.

**Stretch goals.** Add a machine-learning score as one more input and compare the results.

### T1-32 Product search with relevance tuning in OpenSearch

*E-commerce · search · Phase 2 · Spring Boot, JPA, REST · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An Indian fashion marketplace finds that many searches return nothing ("kurti cotton blue", "jutti", misspellings, Hinglish), and shoppers leave. Build a search service on OpenSearch (or Elasticsearch) with synonyms, typo tolerance, facets and boosting by popularity and stock, and measure relevance with a judged query set.

**Business value.** Fewer searches with no results and more relevant results. Measure: zero-result rate and NDCG@10 on a judged set of 100 queries, before and after tuning.

**Implementation guidelines**

- Keep PostgreSQL as the source of truth and sync the index from it.
- Build the judged query set before tuning, so improvements are measured, not felt.
- Tune one thing at a time: analysers, synonyms, fuzziness, boosts.
- Show facets with counts and keep them fast.

**Tech stack.** Java 21, Spring Boot 3, OpenSearch or Elasticsearch (Docker), the OpenSearch Java client, PostgreSQL as the source of truth, a change-data sync job

**Step-by-step**

1. Load 50,000 synthetic fashion products with attributes.
2. Create the index mapping and the sync job.
3. Build the search API with filters, facets and pagination.
4. Write 100 test queries and judge the top 10 results for each.
5. Measure the baseline zero-result rate and NDCG@10.
6. Add synonyms (including Hindi-English pairs), fuzziness and popularity and stock boosting; re-measure after each.
7. Report the improvements in the business case.

**Deliverables.** Repository, judged query set, before-and-after metrics and business case.

**Stretch goals.** Add autocomplete with completion suggesters.

### T1-33 High-volume policy statements with Spring Batch

*Insurance · operations · Phase 2 · Spring Boot · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An insurer must produce annual statements for 2 million policies within a nightly window, and its current job takes 14 hours and must restart from scratch if it fails. Build a Spring Batch pipeline that reads policies, calculates premiums, bonuses and tax certificates, writes PDFs to storage and can restart from where it stopped.

**Business value.** Statements produced inside the window, with no reruns from scratch. Measure: total run time for 2 million records, throughput per partition, and recovery time after a failure in the middle of the run.

**Implementation guidelines**

- Use chunk-oriented processing with a sensible commit interval.
- Partition by policy range and run partitions in parallel.
- Make writers idempotent so a restart does not duplicate output.
- Skip and log bad records instead of failing the job.

**Tech stack.** Java 21, Spring Batch 5, PostgreSQL, partitioned steps, OpenPDF, Azure Blob Storage, a data generator

**Step-by-step**

1. Generate 2 million synthetic policies.
2. Build a single-threaded job and measure its throughput.
3. Add calculation logic with tests.
4. Add partitioning and tune chunk size and thread count.
5. Write PDFs to Blob Storage with deterministic names.
6. Kill the job halfway, restart it and prove it resumes without duplicates.
7. Report the run-time improvements in the business case.

**Deliverables.** Repository, performance results, restart evidence and business case.

**Stretch goals.** Add an email-delivery step with tracking of bounces.

### T1-34 API gateway with rate limiting and observability

*Platform engineering · APIs · Phase 2 · Spring Boot microservices intro · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company exposes several internal services to partners, each with its own authentication and no limits, and one partner's bug once took the platform down. Build an API gateway that authenticates partners, applies per-partner rate limits and quotas, routes to services, and traces every request end to end.

**Business value.** One misbehaving partner can no longer take the platform down, and problems can be traced quickly. Measure: requests blocked during a simulated abusive client, p95 latency added by the gateway, and time to find the failing service from a trace.

**Implementation guidelines**

- Authenticate partners with OAuth 2.0 client credentials and scopes.
- Rate-limit per partner with a token bucket in Redis, and return 429 with Retry-After.
- Propagate trace context to every service.
- Keep the gateway stateless so it can scale out.

**Tech stack.** Spring Cloud Gateway, Redis (request rate limiter), Spring Security (OAuth2 client credentials), OpenTelemetry, Jaeger or Azure Application Insights, Docker Compose, Azure Container Apps

**Step-by-step**

1. Build two downstream services and an authorisation server (or use Keycloak).
2. Configure the gateway routes and token validation.
3. Add per-partner rate limits and monthly quotas.
4. Add OpenTelemetry tracing across the gateway and services.
5. Simulate an abusive client and show it is throttled while others are unaffected.
6. Measure the latency the gateway adds.
7. Deploy to Azure and write the business case.

**Deliverables.** Repository, configuration, test results, trace screenshots and business case.

**Stretch goals.** Add a developer portal page where partners see their usage.

### T1-35 Performance turnaround of a slow Spring Boot service

*Any industry · performance engineering · Phase 2 · Spring Boot, JPA, REST · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A trainer-provided order-history service has p95 latency of several seconds under load and times out at peak. Find and fix the causes using profiling and measurement, not guesswork: N+1 queries, missing indexes, oversized responses, a badly sized connection pool and missing caching.

**Business value.** Faster pages and fewer timeouts at peak on the same hardware. Measure: p95 latency and throughput at a fixed load before and after, and the error rate at peak.

**Implementation guidelines**

- Establish a repeatable load test and baseline before touching code.
- Change one thing at a time and re-measure.
- Use profiles and query plans as evidence for each change.
- Keep functional tests green throughout.

**Tech stack.** Java 21, Spring Boot 3, JDK Flight Recorder and JDK Mission Control or async-profiler, Hibernate statistics, PostgreSQL EXPLAIN ANALYZE, HikariCP metrics, Gatling or k6, Spring Boot Actuator and Micrometer

**Step-by-step**

1. Run the load test and record the baseline.
2. Profile with JFR and find the hot spots.
3. Turn on Hibernate statistics and fix N+1 queries with fetch joins or entity graphs.
4. Add the missing indexes after checking query plans.
5. Tune the connection pool and thread settings with metrics.
6. Add caching where reads dominate, with correct eviction.
7. Re-measure after each step and present the improvements in the business case.

**Deliverables.** Repository with the fix history, a measurements table, profiles and business case.

**Stretch goals.** Use virtual threads and compare.

### T1-36 Resilient integration with an unreliable logistics partner API

*Logistics · shipping integration · Phase 2 · Spring Boot, Cloud Deployment Essentials (Azure) · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce company books shipments with a courier partner whose API times out often and sends duplicate or out-of-order tracking webhooks. Orders get stuck and customers see wrong statuses. Build an integration layer with queues, retries, a circuit breaker, webhook deduplication and ordering, and a dashboard for stuck shipments.

**Business value.** Fewer stuck shipments and fewer "where is my order" support tickets. Measure in a simulation with a faulty mock partner: shipments booked successfully, status accuracy, and manual interventions needed.

**Implementation guidelines**

- Book shipments asynchronously through a queue so the order flow never waits on the partner.
- Deduplicate webhooks by event id and apply status changes only in a valid order.
- Dead-letter messages that keep failing and give operations a re-drive tool.
- Make the partner's faults configurable in the mock.

**Tech stack.** Java 21, Spring Boot 3, Resilience4j, Azure Service Bus (queues, dead-lettering), WireMock (faulty partner), PostgreSQL, Azure Container Apps

**Step-by-step**

1. Build the mock partner with configurable timeouts, errors and duplicate or out-of-order webhooks.
2. Build the booking worker reading from Service Bus with retries and a circuit breaker.
3. Build the webhook receiver with signature check, deduplication and a status state machine.
4. Build the dead-letter handling and re-drive tool.
5. Build the dashboard of stuck shipments by reason.
6. Run 10,000 simulated orders with faults and measure.
7. Write the business case.

**Deliverables.** Repository, simulation report, dashboard and business case.

**Stretch goals.** Add a second courier and fail over to it when the first is down.

### T1-37 B2B procurement portal

*Manufacturing · procurement · Capstone · Java Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A mid-size auto-components manufacturer buys from 300 suppliers through email and spreadsheets: requests for quotation go out by email, quotes are compared by hand and purchase orders are typed up. Build a procurement portal for requisitions, RFQs, supplier quotes, comparison, approvals, purchase orders and goods receipt, with a supplier-facing side.

**Business value.** Shorter purchase cycles, better prices from real competition, and an audit trail. Measure in a demo with seeded data: requisition-to-PO cycle time, number of quotes per RFQ, and savings against the last purchase price.

**Implementation guidelines**

- Separate internal and supplier portals with strict data isolation between suppliers.
- Build approval workflows by amount and category.
- Make three-way matching (PO, goods receipt, invoice) the basis for payment approval.
- Run discovery with the trainer as head of procurement.

**Tech stack.** React, Spring Boot 3, Spring Security (internal and supplier roles), PostgreSQL, Azure Blob Storage, an email sandbox, Azure, GitHub Actions

**Step-by-step**

1. Run discovery and write the process maps and stories.
2. Build requisitions with budget checks.
3. Build RFQs and the supplier portal for quotes.
4. Build the quote comparison with scoring (price, delivery, quality rating).
5. Build approvals and purchase-order generation.
6. Build goods receipt and three-way matching.
7. Build reports on cycle time and savings; deploy and present the business case.

**Deliverables.** Live demo, repository, process maps, measurements and presentation.

**Stretch goals.** Add supplier performance ratings from delivery and quality data.

### T1-38 Multi-warehouse order management system

*E-commerce and logistics · fulfilment · Capstone · Java Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A D2C brand ships from three warehouses but always fulfils from the main one, so delivery is slow and shipping costs are high. Build an order management system that allocates each order to the best warehouse by stock and distance, splits orders when needed, drives pick, pack and ship, integrates a mock courier and handles returns.

**Business value.** Faster delivery and lower shipping cost per order. Measure on 10,000 simulated orders: average shipping distance or zone, split-shipment rate and promised-date accuracy, compared with the single-warehouse baseline.

**Implementation guidelines**

- Make allocation a pluggable strategy and compare at least two.
- Reserve stock at allocation and release it on cancellation.
- Model order and shipment states explicitly.
- Simulate realistic order geography with PIN codes.

**Tech stack.** React, Spring Boot 3, PostgreSQL, Kafka or Azure Service Bus, a mock courier API, Azure, GitHub Actions

**Step-by-step**

1. Model warehouses, stock, orders, allocations, shipments and returns.
2. Build the allocation engine with two strategies.
3. Build pick, pack and ship screens for warehouse staff.
4. Integrate the mock courier for labels and tracking.
5. Build returns with restocking rules.
6. Simulate 10,000 orders and compare with the baseline.
7. Deploy and present the business case.

**Deliverables.** Live demo, repository, simulation report and presentation.

**Stretch goals.** Add same-day delivery promises based on cut-off times.

### T1-39 Digital lending platform from application to disbursal

*Fintech · digital lending · Capstone · Java Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A fintech partnering with an NBFC wants a digital personal-loan journey: application, KYC, credit check, offer, e-agreement, disbursal and repayments, all in under 15 minutes for good applicants, while following the RBI digital lending guidelines (for example, disbursal only to the borrower's own account and a key fact statement before signing).

**Business value.** Faster loan journeys with compliance built in. Measure in a demo: end-to-end time for an approved applicant, drop-off at each step in a simulated funnel, and compliance checks passed.

**Implementation guidelines**

- Model the journey as a state machine with resumable steps.
- Show a key fact statement with all charges and the annual percentage rate before acceptance.
- Log every decision with the data used, for audit.
- Use mock external services only; no real KYC or bureau calls.

**Tech stack.** React, Spring Boot 3, Spring Security, PostgreSQL, mock KYC, credit bureau and payment APIs (WireMock), Azure Blob Storage, Azure, GitHub Actions

**Step-by-step**

1. Run discovery and map the journey and compliance requirements.
2. Build the application form and KYC step against the mock.
3. Build the credit decision using bureau data and the rules engine.
4. Build the offer, key fact statement and e-agreement acceptance.
5. Build disbursal to a verified account and the repayment schedule.
6. Build the operations console for manual review cases.
7. Simulate 1,000 applicants, measure the funnel and present the business case.

**Deliverables.** Live demo, repository, compliance checklist, funnel report and presentation.

**Stretch goals.** Add collections: reminders, overdue tracking and bucket reports.

### T1-40 Restaurant chain POS with kitchen display and central analytics

*Food and beverage · retail operations · Capstone · Java Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A 15-outlet quick-service restaurant chain uses separate billing software in each outlet, kitchens work from paper tickets, and head office sees sales a day late. Build a POS for counter and table orders, a kitchen display that shows tickets in real time, and a central dashboard with live sales, item mix and preparation times.

**Business value.** Faster kitchen service and same-day visibility for head office. Measure in a simulated lunch rush: average ticket preparation time, orders delayed beyond target, and delay of data reaching head office.

**Implementation guidelines**

- Keep each outlet working if the head-office link drops; queue events and sync later.
- Push tickets to the kitchen display instantly and track each item's status.
- Calculate GST correctly on bills and handle split payments.
- Simulate a lunch rush with an order generator.

**Tech stack.** React, Spring Boot 3, WebSocket (STOMP), PostgreSQL, Azure Service Bus or Kafka for outlet-to-head-office events, Azure, GitHub Actions

**Step-by-step**

1. Run discovery with the trainer as operations head.
2. Build the menu, modifiers and pricing by outlet.
3. Build the POS with GST billing and split payment.
4. Build the kitchen display with live tickets and bump actions.
5. Build outlet-to-head-office event sync with offline queueing.
6. Build the central dashboard.
7. Simulate a rush across 3 outlets, measure and present the business case.

**Deliverables.** Live demo, repository, simulation report and presentation.

**Stretch goals.** Add stock deduction by recipe and low-ingredient alerts.

## T2 .NET Full Stack

Cloud: AWS (fixed) · 30 h.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T2-21 | Motor insurance premium quote engine | Insurance · motor | Intermediate | 18–22 h |
| T2-22 | Bank statement analyser for credit underwriting | Lending · underwriting | Intermediate | 18–22 h |
| T2-23 | School fee collection with payment gateway and reconciliation | Education · finance operations | Intermediate | 18–22 h |
| T2-24 | Field-service work-order scheduling | Utilities and consumer durables · field service | Intermediate | 18–22 h |
| T2-25 | Vendor onboarding with document verification | Enterprise · procurement and compliance | Intermediate | 18–22 h |
| T2-26 | Real-time notification hub with SignalR | SaaS · platform services | Intermediate | 18–22 h |
| T2-27 | Lab results portal with secure sharing | Healthcare · diagnostics | Intermediate | 18–22 h |
| T2-28 | Stock exchange order-matching engine | Capital markets · trading | Advanced | 30–40 h |
| T2-29 | Multi-tenant payroll SaaS with statutory deductions | HR tech · payroll | Advanced | 30–40 h |
| T2-30 | Order processing microservices with MassTransit and Amazon SQS | E-commerce · order processing | Advanced | 30–40 h |
| T2-31 | Medicine batch traceability and recall | Pharma · supply chain | Advanced | 25–35 h |
| T2-32 | Bulk data import pipeline with validation | Enterprise · data operations | Advanced | 25–35 h |
| T2-33 | Analytics API with caching and materialised views | Retail · business intelligence | Advanced | 25–35 h |
| T2-34 | Hardening an ASP.NET Core API to OWASP ASVS Level 2 | BFSI · application security | Advanced | 25–35 h |
| T2-35 | Serverless policy document generation on AWS Lambda | Insurance · document operations | Advanced | 25–35 h |
| T2-36 | Observability and SLOs for a .NET service on AWS | SaaS · reliability engineering | Advanced | 25–35 h |
| T2-37 | Core banking lite | BFSI · cooperative and small finance banks | Capstone | 60–80 h |
| T2-38 | Hospital information system with insurance billing | Healthcare · hospital operations | Capstone | 60–80 h |
| T2-39 | Fleet management for a logistics company | Logistics · fleet operations | Capstone | 60–80 h |
| T2-40 | Property management and rent collection SaaS | Real estate · property management | Capstone | 60–80 h |

### T2-21 Motor insurance premium quote engine

*Insurance · motor · Phase 2 · ASP.NET Core, EF Core · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A general insurer's agents quote motor premiums from rate tables in spreadsheets, and quotes differ between branches. Build a quote engine that calculates own-damage and third-party premiums from the vehicle's insured declared value (IDV), depreciation by age, zone, no-claim bonus and add-ons, with versioned rate tables and a full breakdown on every quote.

**Business value.** Consistent, explainable quotes in seconds across all branches. Measure: quote time, and agreement with a set of hand-calculated reference quotes (target 100%).

**Implementation guidelines**

- Keep rate tables as versioned data with effective dates; a quote records the version it used.
- Use decimal throughout and apply rounding exactly where the rate manual says.
- Return a line-by-line breakdown (base rate, discounts, loadings, add-ons, GST).
- Validate inputs strictly (registration year, cubic capacity bands, zone).

**Tech stack.** .NET 8, ASP.NET Core Web API, EF Core, SQL Server or PostgreSQL, xUnit, Angular for the quote screen

**Step-by-step**

1. Write the rating rules from a sample rate manual (trainer-provided or modelled on the public IRDAI tariff structure).
2. Model vehicles, rate tables, discounts, add-ons and quotes.
3. Implement IDV with age-based depreciation.
4. Implement own-damage, third-party, NCB, add-on and GST calculations.
5. Version the rate tables and prove an old quote still reproduces after a rate change.
6. Test against 40 hand-calculated quotes.
7. Build the Angular quote screen and write the business case.

**Deliverables.** Repository, reference test results, the quote screen and business case.

**Stretch goals.** Add a comparison of three add-on bundles side by side.

### T2-22 Bank statement analyser for credit underwriting

*Lending · underwriting · Phase 2 · ASP.NET Core · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Credit analysts at a small-business lender read 6 months of bank statements per application to estimate income, spot bounced cheques and check EMI obligations. It takes an hour per file. Build a service that parses statement exports, categorises transactions and produces an underwriting summary.

**Business value.** Analysts spend minutes instead of an hour per application, with consistent checks. Measure: time per application (manual baseline vs tool) and categorisation accuracy on a labelled sample.

**Implementation guidelines**

- Support at least two bank export formats through a parser interface.
- Categorise by rules first (narration keywords, counterparties) and let analysts correct categories; learn from corrections.
- Show the evidence behind each summary figure.
- Use synthetic statements only.

**Tech stack.** .NET 8, ASP.NET Core, CsvHelper, a rules engine (your own or RulesEngine library), EF Core, xUnit, Angular

**Step-by-step**

1. Generate synthetic statements in two formats with salary, EMIs, bounces and cash deposits.
2. Implement the parsers and a common transaction model.
3. Implement categorisation rules and an override mechanism.
4. Compute the summary: average monthly balance, monthly credits, EMI outflows, bounces, cash share.
5. Flag risks (bounces, large cash deposits, circular transfers).
6. Label 500 transactions and measure categorisation accuracy.
7. Build the analyst screen and write the business case.

**Deliverables.** Repository, accuracy report, sample summaries and business case.

**Stretch goals.** Add PDF statement parsing for one bank's layout.

### T2-23 School fee collection with payment gateway and reconciliation

*Education · finance operations · Phase 2 · ASP.NET Core, EF Core · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A group of schools collects fees by cash and bank transfer, and the accounts team spends days matching payments to students. Build fee collection with fee structures, concessions, online payment through a gateway sandbox, automatic receipts and daily reconciliation against the gateway's settlement report.

**Business value.** Payments matched automatically and parents get receipts instantly. Measure: share of payments reconciled automatically and time spent on reconciliation per day.

**Implementation guidelines**

- Create payment orders on the server and verify webhook signatures.
- Handle partial payments, late fees and concessions with clear rules.
- Reconcile by gateway payment id, amount and date, and list exceptions.
- Never store card data.

**Tech stack.** .NET 8, ASP.NET Core, EF Core, PostgreSQL, a payment gateway sandbox (for example Razorpay test mode), QuestPDF for receipts, Angular, AWS Elastic Beanstalk

**Step-by-step**

1. Model schools, classes, students, fee heads, concessions and dues.
2. Build the parent payment page with server-created orders.
3. Handle webhooks idempotently and generate PDF receipts.
4. Apply late fees by a scheduled job.
5. Import a sandbox settlement report and reconcile it.
6. Build the accounts dashboard with dues, collections and exceptions.
7. Simulate a term's payments, measure and write the business case.

**Deliverables.** Repository, reconciliation report, deployment and business case.

**Stretch goals.** Add instalment plans with reminders before each due date.

### T2-24 Field-service work-order scheduling

*Utilities and consumer durables · field service · Phase 2 · ASP.NET Core, EF Core · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An air-conditioner service company assigns technicians by phone, so some technicians drive across the city while others sit idle, and many visits miss the promised slot. Build work-order scheduling that assigns jobs by skill, location and availability, sequences each technician's day and tracks job status from a mobile-friendly page.

**Business value.** More jobs per technician per day and more visits on time. Measure on a simulated day: jobs completed per technician, travel distance, and slots met, compared with first-come assignment.

**Implementation guidelines**

- Separate the assignment algorithm behind an interface so different strategies can be compared.
- Start with a greedy heuristic (nearest qualified technician with a free slot) and measure it before improving.
- Respect constraints: skills, shift hours, slot windows.
- Generate realistic job locations across a city.

**Tech stack.** .NET 8, ASP.NET Core, EF Core, PostgreSQL with PostGIS (or haversine distance), Angular, SignalR for live status

**Step-by-step**

1. Model technicians, skills, shifts, jobs, slots and visits.
2. Implement first-come assignment as the baseline.
3. Implement the greedy heuristic with distance and skill matching.
4. Sequence each technician's route with a nearest-neighbour ordering.
5. Build the technician page to start, complete and add notes and photos.
6. Push live status to the dispatcher screen with SignalR.
7. Simulate a day of 200 jobs, compare strategies and write the business case.

**Deliverables.** Repository, simulation comparison, screens and business case.

**Stretch goals.** Improve routes with 2-opt and measure the extra gain.

### T2-25 Vendor onboarding with document verification

*Enterprise · procurement and compliance · Phase 2 · ASP.NET Core, Identity / JWT · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A large company takes weeks to onboard a new supplier because forms, GST and PAN documents, bank details and approvals go back and forth by email. Build a vendor onboarding portal with self-registration, document upload, format and consistency checks, a multi-department approval workflow and status tracking for the vendor.

**Business value.** Suppliers onboarded in days rather than weeks, with fewer incomplete files. Measure: onboarding cycle time and the share of submissions needing rework, in a simulated batch.

**Implementation guidelines**

- Validate GSTIN and PAN formats and check that the PAN embedded in the GSTIN matches the PAN given.
- Route approvals in parallel (finance, compliance, procurement) and record each decision.
- Keep documents private in S3 with presigned access.
- Mask bank account numbers except for finance users.

**Tech stack.** .NET 8, ASP.NET Core, Identity, EF Core, SQL Server or PostgreSQL, Amazon S3, Angular, AWS

**Step-by-step**

1. Map the onboarding process and the checks each department makes.
2. Build vendor self-registration and document upload.
3. Implement the format and consistency checks with clear messages.
4. Build the parallel approval workflow with comments and rework requests.
5. Build the vendor status page and email notifications.
6. Simulate 50 vendors, some with errors, and measure.
7. Write the business case.

**Deliverables.** Repository, deployment, simulation results and business case.

**Stretch goals.** Add periodic re-verification and document expiry reminders.

### T2-26 Real-time notification hub with SignalR

*SaaS · platform services · Phase 2 · ASP.NET Core · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS product sends notifications from five services in five different ways, and users complain about noise and missed alerts. Build one notification hub that receives events, applies user preferences and quiet hours, delivers in-app (SignalR), by email and by push, and shows delivery and read status.

**Business value.** Fewer missed alerts and less notification noise, from one place to manage. Measure: delivery success rate, read rate, and duplicate notifications (target 0).

**Implementation guidelines**

- Accept events through a queue so producers never wait on delivery.
- Deduplicate by event id and batch low-priority notifications into digests.
- Respect per-user channel preferences and quiet hours.
- Scale SignalR with a backplane if running more than one instance.

**Tech stack.** .NET 8, ASP.NET Core, SignalR, Amazon SQS, EF Core, PostgreSQL, an email sandbox, Angular

**Step-by-step**

1. Define the event contract and priority levels.
2. Build the consumer that reads SQS and applies preferences.
3. Implement in-app delivery with SignalR and read receipts.
4. Implement email delivery and daily digests.
5. Build the preferences page.
6. Load-test with 10,000 events and check duplicates and delivery.
7. Write the business case.

**Deliverables.** Repository, load-test results and business case.

**Stretch goals.** Add a per-tenant template editor with previews.

### T2-27 Lab results portal with secure sharing

*Healthcare · diagnostics · Phase 2 · ASP.NET Core, Identity / JWT · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A diagnostics lab sends reports as email attachments, which get forwarded and lost, and doctors call the lab for old reports. Build a portal where patients see their reports, share them with a doctor through a time-limited link, and doctors see the trend of a test over time, with every access logged.

**Business value.** Fewer phone calls for reports and safer sharing of medical data. Measure: reports accessed through the portal versus calls in a simulated month, and access-log completeness.

**Implementation guidelines**

- Treat medical data as sensitive: encrypt at rest, use short-lived share links, log every view.
- Let patients revoke a share at any time.
- Show trends only for tests with comparable units and reference ranges.
- Use synthetic patients only.

**Tech stack.** .NET 8, ASP.NET Core, Identity with two-factor authentication, EF Core, PostgreSQL, Amazon S3 with server-side encryption, Angular with charts

**Step-by-step**

1. Model patients, reports, test results, reference ranges and shares.
2. Build patient login with OTP or authenticator-app two-factor authentication.
3. Build report listing, PDF download from S3 and abnormal-value highlighting.
4. Build time-limited share links with revocation.
5. Build the doctor view with trend charts.
6. Build the access log and a patient-facing "who viewed my report" page.
7. Test access rules thoroughly and write the business case.

**Deliverables.** Repository, security test results, deployment and business case.

**Stretch goals.** Add consent-based sharing with a hospital system via a FHIR-style API.

### T2-28 Stock exchange order-matching engine

*Capital markets · trading · Phase 2 · C# and .NET performance · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Exchanges and brokers match buy and sell orders in microseconds. Build a limit order book and matching engine in C# with price-time priority, market and limit orders, cancellations and partial fills, publish trades and market-data updates, and measure throughput and latency.

**Business value.** Shows the low-latency engineering that capital-markets employers hire for. Measure: orders per second and p99 matching latency, with correctness proven by tests.

**Implementation guidelines**

- Get correctness first with exhaustive tests, then optimise with measurements.
- Use one thread for matching per instrument to avoid locks; feed it through a channel.
- Avoid allocations in the hot path and measure them with BenchmarkDotNet.
- Record every event so the order book can be rebuilt by replay.

**Tech stack.** .NET 8, C# (structs, Span<T>, SortedDictionary or custom price levels), System.Threading.Channels, BenchmarkDotNet, xUnit

**Step-by-step**

1. Implement price levels with FIFO queues and the order book.
2. Implement limit and market orders, partial fills and cancellations.
3. Write tests for matching rules, including tricky sequences.
4. Publish trades and top-of-book updates.
5. Build an order generator and measure throughput and latency.
6. Profile and reduce allocations; re-measure.
7. Implement event logging and replay, and present the results.

**Deliverables.** Repository, tests, benchmark results and a write-up.

**Stretch goals.** Add stop orders and an auction at the open.

### T2-29 Multi-tenant payroll SaaS with statutory deductions

*HR tech · payroll · Phase 2 · ASP.NET Core, EF Core · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Small companies in India struggle with payroll compliance: PF, ESI, professional tax by state, TDS under the chosen tax regime. Build a multi-tenant payroll service that runs monthly payroll for many companies, calculates statutory deductions, produces payslips and statutory reports, and keeps tenants strictly isolated.

**Business value.** Accurate, compliant payroll for many small companies on one platform. Measure: accuracy against hand-calculated payslips, payroll run time for 50 tenants × 200 employees, and tenant-isolation tests passing.

**Implementation guidelines**

- Enforce tenancy with global query filters and test that no query can cross tenants.
- Keep statutory rates and slabs as dated configuration (they change by year and state).
- Make a payroll run reviewable and reversible before it is locked.
- Document every rule with its source and the year it applies to.

**Tech stack.** .NET 8, ASP.NET Core, EF Core global query filters for tenancy, PostgreSQL, a background job library (Hangfire or Quartz.NET), QuestPDF, xUnit

**Step-by-step**

1. Model tenants, employees, salary structures, attendance and statutory settings.
2. Implement gross pay from components and attendance (loss of pay).
3. Implement PF, ESI, professional tax by state and a simplified TDS calculation.
4. Build the payroll run: preview, approve, lock.
5. Generate payslips and statutory summary reports.
6. Test with hand-calculated payslips and tenant-isolation tests.
7. Run 50 tenants, measure and write the business case.

**Deliverables.** Repository, test evidence, performance results and business case.

**Stretch goals.** Add full-and-final settlement for leavers.

### T2-30 Order processing microservices with MassTransit and Amazon SQS

*E-commerce · order processing · Phase 2 · ASP.NET Core, Cloud Deployment Essentials on AWS · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An online grocery's monolith fails at peak and a slow payment provider blocks order placement. Split order processing into services that communicate through messages on Amazon SQS and SNS, coordinate with a saga, and keep working when one service is slow or down.

**Business value.** Orders keep flowing at peak even when a dependency is slow. Measure under load with a slowed payment service: orders accepted per minute, orders completed, and orders lost (target 0).

**Implementation guidelines**

- Use a MassTransit saga state machine for the order lifecycle.
- Use the transactional outbox so database changes and messages commit together.
- Make consumers idempotent and configure retries and error queues.
- Run locally with LocalStack before touching real AWS.

**Tech stack.** .NET 8, MassTransit (with the Amazon SQS/SNS transport), ASP.NET Core, EF Core, PostgreSQL per service, LocalStack for local AWS, Docker Compose, AWS

**Step-by-step**

1. Design the services (order, payment, inventory, delivery slots) and the messages.
2. Implement the saga with compensations (release stock, cancel slot).
3. Add the outbox and idempotent consumers.
4. Run everything locally with LocalStack.
5. Load-test with the payment service slowed and then stopped.
6. Deploy to AWS with real SQS and SNS and repeat a smaller test.
7. Write the business case.

**Deliverables.** Repository, saga diagram, load-test report and business case.

**Stretch goals.** Add a delivery-slot service with capacity per slot and overbooking protection.

### T2-31 Medicine batch traceability and recall

*Pharma · supply chain · Phase 2 · ASP.NET Core, EF Core · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** When a drug batch fails a quality test, a manufacturer must find every distributor, stockist and pharmacy that received it, fast. Today it takes days of phone calls. Build a traceability system that records batch movements through the supply chain and, given a batch number, produces the full recall list and tracks recall acknowledgements.

**Business value.** Recalls reach every holder of a bad batch in hours, not days. Measure in a simulated network: time to produce the complete recall list and the share of holders that acknowledged within 24 hours.

**Implementation guidelines**

- Record every movement (dispatch, receipt, return, transfer) as an event with quantities.
- Trace forward through the network with recursive queries and test them on deep chains.
- Track quantities, so the recall shows how much each holder should still have.
- Simulate a realistic network.

**Tech stack.** .NET 8, ASP.NET Core, EF Core, PostgreSQL (recursive CTEs), Angular, an email or SMS sandbox, AWS

**Step-by-step**

1. Model products, batches, parties and movement events.
2. Generate a network: 1 plant, 20 distributors, 300 stockists, 3,000 pharmacies.
3. Implement forward and backward tracing with recursive CTEs.
4. Build recall initiation, notifications and acknowledgement tracking.
5. Build the recall dashboard with outstanding quantities.
6. Measure trace time on the full network.
7. Write the business case.

**Deliverables.** Repository, trace performance results, dashboard and business case.

**Stretch goals.** Add serialised unit-level tracking with QR codes on packs.

### T2-32 Bulk data import pipeline with validation

*Enterprise · data operations · Phase 2 · ASP.NET Core, EF Core · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Business teams upload large spreadsheets (price lists, customer masters) that take hours to import and fail on one bad row with no explanation. Build an import pipeline that accepts files of a million rows, validates them row by row, imports good rows fast, and gives users a clear error report they can fix and re-upload.

**Business value.** Large imports finish in minutes, and business users fix errors themselves instead of raising tickets. Measure: import time for one million rows, and the share of errors explained clearly enough to fix without help.

**Implementation guidelines**

- Stream files; never load a million rows into memory.
- Validate in two passes: structure and types, then business rules and references.
- Insert in bulk, in batches, inside transactions that can be retried.
- Report errors per row with the column, the value and the rule broken.

**Tech stack.** .NET 8, ASP.NET Core, a background job library (Hangfire), CsvHelper and ClosedXML, EF Core with bulk insert (EFCore.BulkExtensions or SqlBulkCopy / PostgreSQL COPY), Amazon S3, SignalR for progress

**Step-by-step**

1. Define the import templates and validation rules.
2. Build upload to S3 and a background import job.
3. Implement streaming parsing and validation.
4. Implement bulk insert and upsert in batches.
5. Show progress with SignalR and produce the error report as Excel.
6. Measure time for one million rows with naive inserts and with bulk inserts.
7. Write the business case.

**Deliverables.** Repository, performance comparison, sample error report and business case.

**Stretch goals.** Add a dry-run mode and a rollback of the last import.

### T2-33 Analytics API with caching and materialised views

*Retail · business intelligence · Phase 2 · ASP.NET Core, EF Core · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retail chain's management dashboard runs heavy queries on the live sales database each time someone opens it, slowing the stores' billing. Build an analytics API that serves dashboard data from pre-aggregated materialised views and a Redis cache, refreshed on a schedule, with response times that stay low as data grows.

**Business value.** Fast dashboards that no longer slow down store billing. Measure: dashboard API p95 latency and load on the transactional database, before and after, on 50 million sales rows.

**Implementation guidelines**

- Separate analytical reads from transactional writes.
- Choose cache keys and expiry deliberately, and invalidate after refreshes.
- Refresh materialised views concurrently so reads are not blocked.
- Measure with realistic data volumes.

**Tech stack.** .NET 8, ASP.NET Core, PostgreSQL materialised views, Dapper or EF Core raw SQL, Redis (Amazon ElastiCache or local), output caching, k6

**Step-by-step**

1. Generate 50 million synthetic sales rows.
2. Build the dashboard queries directly on raw tables and measure them.
3. Create materialised views for daily, store and category aggregates.
4. Schedule concurrent refreshes.
5. Add Redis caching with sensible keys and expiry.
6. Load-test again and compare latency and database load.
7. Write the business case.

**Deliverables.** Repository, performance comparison and business case.

**Stretch goals.** Add incremental refresh for the current day's data.

### T2-34 Hardening an ASP.NET Core API to OWASP ASVS Level 2

*BFSI · application security · Phase 2 · ASP.NET Core, Identity / JWT · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's partner API must pass a security assessment against the OWASP Application Security Verification Standard (ASVS) Level 2 before going live. Take a trainer-provided API with planted weaknesses, assess it against selected ASVS requirements, fix what fails, and produce the evidence an assessor would ask for.

**Business value.** The API passes its security review the first time, avoiding launch delays. Measure: ASVS requirements checked, failures found and fixed, and scanner findings before and after.

**Implementation guidelines**

- Pick the relevant ASVS chapters (authentication, session, access control, validation, cryptography, error handling, logging).
- Write a failing test for each weakness before fixing it.
- Check dependencies for known vulnerabilities.
- Keep an evidence table: requirement, test, result, fix.

**Tech stack.** .NET 8, ASP.NET Core, OWASP ASVS 4.0, OWASP ZAP, dotnet list package --vulnerable, Security Code Scan or Roslyn analysers, xUnit

**Step-by-step**

1. Select 40 ASVS Level 2 requirements that apply.
2. Assess the API manually and with ZAP; record failures.
3. Fix broken object-level authorisation with resource-based checks.
4. Fix input validation, error leakage, weak token settings and missing security headers.
5. Add security logging without sensitive data.
6. Update vulnerable packages and add analysers to CI.
7. Re-assess and write the evidence report and business case.

**Deliverables.** Repository, evidence table, scan reports before and after, and business case.

**Stretch goals.** Add mutual TLS for the partner connection.

### T2-35 Serverless policy document generation on AWS Lambda

*Insurance · document operations · Phase 2 · Cloud Deployment Essentials on AWS · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An insurer generates policy documents on its main application servers, which slows everything at month end when volumes spike tenfold. Move document generation to a serverless pipeline: requests go to a queue, .NET Lambda functions render PDFs from templates, store them in S3 and notify the requesting system.

**Business value.** Month-end spikes no longer slow the core system, and cost follows volume. Measure: documents per minute at peak, end-to-end time per document, and cost per thousand documents.

**Implementation guidelines**

- Use SQS with batch processing and partial-batch failure reporting.
- Make generation idempotent by deterministic document keys.
- Tune memory size and measure cold starts; consider Native AOT if cold starts matter.
- Set a budget alert and delete everything after the review.

**Tech stack.** .NET 8 on AWS Lambda, Amazon SQS, Amazon S3, Amazon SNS, QuestPDF, AWS SAM, CloudWatch

**Step-by-step**

1. Design templates for two policy types.
2. Write the Lambda that renders a PDF from a JSON request.
3. Connect SQS to Lambda with batching and a dead-letter queue.
4. Store PDFs in S3 and publish completion to SNS.
5. Deploy with AWS SAM.
6. Load-test with 10,000 requests and measure throughput, latency and cost.
7. Write the business case.

**Deliverables.** SAM template, code, load-test and cost report, business case.

**Stretch goals.** Add digital signing of the PDFs.

### T2-36 Observability and SLOs for a .NET service on AWS

*SaaS · reliability engineering · Phase 2 · Cloud Deployment Essentials on AWS · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS team finds out about outages from customers. Define service level objectives for its .NET API, instrument it with OpenTelemetry, build dashboards and alerts on error-budget burn rate in CloudWatch, and run a game day to test that alerts fire for real problems and stay quiet for noise.

**Business value.** Problems are detected before customers report them, with fewer false alarms. Measure in the game day: time to detect each injected fault, and alerts that fired without a real problem.

**Implementation guidelines**

- Define SLIs from the user's view: availability and latency of key endpoints.
- Alert on burn rate over two windows, not on single spikes.
- Use structured logs with trace ids.
- Write runbooks for each alert.

**Tech stack.** .NET 8, OpenTelemetry .NET, AWS Distro for OpenTelemetry, Amazon CloudWatch (metrics, Logs Insights, alarms, dashboards), AWS X-Ray, Amazon SNS

**Step-by-step**

1. Agree SLOs (for example 99.5% of requests succeed and 95% complete under 400 ms, over 28 days).
2. Instrument the API with OpenTelemetry traces, metrics and logs.
3. Export to CloudWatch and X-Ray.
4. Build SLO dashboards and burn-rate alarms.
5. Write runbooks.
6. Run a game day with injected latency, errors and a dependency outage.
7. Record detection times and write the business case.

**Deliverables.** Repository, dashboards, alarm definitions, runbooks, game-day report and business case.

**Stretch goals.** Add a synthetic canary for the login journey.

### T2-37 Core banking lite

*BFSI · cooperative and small finance banks · Capstone · .NET Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Small cooperative banks need affordable core banking: customer onboarding, savings and fixed-deposit accounts, daily interest accrual, standing instructions, end-of-day processing and statements. Build a "core banking lite" with correct accounting, maker-checker controls and an audit trail.

**Business value.** Correct, auditable banking operations at small-bank scale. Measure: end-of-day run time for 100,000 accounts, interest accuracy against reference calculations, and audit checks passed.

**Implementation guidelines**

- Use double-entry accounting for every transaction.
- Apply maker-checker (two people) for sensitive operations.
- Make end-of-day processing restartable and idempotent.
- Calculate interest daily on balances and credit it quarterly, matching reference calculations.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, PostgreSQL, a background job library, QuestPDF, AWS (ECS or Elastic Beanstalk, RDS), GitHub Actions

**Step-by-step**

1. Run discovery with the trainer as the bank's operations head.
2. Build customer onboarding with KYC fields and document upload.
3. Build savings and fixed-deposit accounts and transactions with double entry.
4. Build daily interest accrual and quarterly crediting.
5. Build standing instructions and end-of-day processing.
6. Build statements and the maker-checker approval screens.
7. Run end of day for 100,000 synthetic accounts, test accuracy and present the business case.

**Deliverables.** Live demo, repository, accuracy and performance results, and presentation.

**Stretch goals.** Add recurring deposits and premature withdrawal rules.

### T2-38 Hospital information system with insurance billing

*Healthcare · hospital operations · Capstone · .NET Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A 100-bed hospital runs registration, OPD, pharmacy and billing on separate systems, and cashless insurance claims are delayed by missing paperwork. Build a hospital information system covering patient registration, OPD visits, prescriptions, pharmacy dispensing with stock, billing, and pre-authorisation and claims to insurance third-party administrators (TPAs).

**Business value.** Shorter patient waits and faster cashless claims. Measure in a simulated day: registration-to-consultation time, pharmacy stock-outs, and claims submitted complete the first time.

**Implementation guidelines**

- Give every patient one record across departments.
- Use role-based access (front desk, doctor, pharmacist, billing, insurance desk) and log access to medical data.
- Build the claim checklist from the TPA's required documents.
- Use synthetic patients only.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, SQL Server or PostgreSQL, Identity with roles, Amazon S3 for documents, AWS, GitHub Actions

**Step-by-step**

1. Run discovery and map patient flows.
2. Build registration and OPD queueing.
3. Build doctor consultation with prescriptions.
4. Build pharmacy dispensing with batch and expiry stock.
5. Build billing with packages and insurance pre-authorisation.
6. Build claim submission with document checklist and status tracking.
7. Simulate a day, measure and present the business case.

**Deliverables.** Live demo, repository, simulation results and presentation.

**Stretch goals.** Add inpatient admission, bed management and discharge summaries.

### T2-39 Fleet management for a logistics company

*Logistics · fleet operations · Capstone · .NET Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A trucking company with 200 vehicles tracks trips, fuel, tolls and maintenance on paper, and cannot tell which trucks or routes make money. Build a fleet management system with trip planning, a driver API for trip events and expenses, fuel and maintenance tracking, and profitability by truck and route.

**Business value.** Visibility of cost and profit per truck and route, and fewer breakdowns through planned maintenance. Measure on 3 months of simulated data: cost per kilometre by truck, maintenance overdue counts, and profit by route.

**Implementation guidelines**

- Record trip events (start, checkpoints, delivery, expenses) through an API a mobile app could use.
- Flag fuel anomalies (litres per kilometre outside the truck's normal range).
- Schedule maintenance by kilometres and by date, whichever comes first.
- Simulate realistic trips and costs.

**Tech stack.** Angular, ASP.NET Core 8, EF Core, PostgreSQL, a minimal API for the driver app, Amazon S3 for receipts, SignalR, AWS, GitHub Actions

**Step-by-step**

1. Run discovery and define trip, cost and maintenance rules.
2. Build vehicles, drivers, customers and trip planning.
3. Build the driver API for trip events and expense receipts.
4. Build fuel tracking with anomaly flags.
5. Build maintenance schedules and alerts.
6. Build profitability reports by truck, route and customer.
7. Simulate 3 months, measure and present the business case.

**Deliverables.** Live demo, repository, simulation results and presentation.

**Stretch goals.** Add live location tracking on a map from simulated GPS pings.

### T2-40 Property management and rent collection SaaS

*Real estate · property management · Capstone · .NET Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Property managers handling hundreds of flats track leases, rent, deposits and maintenance requests in spreadsheets and chase tenants by phone. Build a multi-tenant SaaS for property managers: properties and units, leases with escalation, monthly rent invoices and online payment, maintenance tickets and owner statements.

**Business value.** Rent collected on time with less chasing, and owners get clear monthly statements. Measure in a simulated portfolio: on-time collection rate, days to resolve maintenance tickets, and time to produce owner statements.

**Implementation guidelines**

- Isolate each property-management company's data and test it.
- Generate rent invoices on schedule with lease escalation and late fees.
- Keep deposits as liabilities and handle move-out deductions.
- Produce owner statements that reconcile with collections and expenses.

**Tech stack.** Angular, ASP.NET Core 8, EF Core with tenant filters, PostgreSQL, a payment gateway sandbox, QuestPDF, Amazon S3, AWS, GitHub Actions

**Step-by-step**

1. Run discovery and define lease and billing rules.
2. Build properties, units, tenants and leases.
3. Build monthly invoicing, online payment and reminders.
4. Build the maintenance ticket flow with vendor assignment and photos.
5. Build owner statements and payouts.
6. Build the manager dashboard: occupancy, collections and arrears.
7. Simulate a year for 300 units, measure and present the business case.

**Deliverables.** Live demo, repository, simulation results and presentation.

**Stretch goals.** Add lease renewal workflows with reminders 60 days before expiry.

## T3 JavaScript Full Stack (MERN + TypeScript)

Cloud: Azure (default) · 30 h.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T3-21 | Restaurant reservations with a live waitlist | Hospitality · restaurants | Intermediate | 18–22 h |
| T3-22 | Multilingual storefront tuned for search and Core Web Vitals | E-commerce · growth | Intermediate | 18–22 h |
| T3-23 | Embeddable feedback widget with NPS analytics | SaaS · customer experience | Intermediate | 18–22 h |
| T3-24 | Coupon and promotions engine | Retail · marketing | Intermediate | 18–22 h |
| T3-25 | Reliable webhook delivery service | SaaS · developer platform | Intermediate | 18–22 h |
| T3-26 | Internal operations console with roles and audit | Fintech · internal tools | Intermediate | 18–22 h |
| T3-27 | Offline-first sales app for distributors | FMCG · distribution | Intermediate | 20–25 h |
| T3-28 | Live shipment tracking with geofencing | Logistics · last-mile delivery | Advanced | 25–35 h |
| T3-29 | Collaborative document editor with CRDTs | SaaS · productivity | Advanced | 30–40 h |
| T3-30 | Multi-tenant SaaS foundation: organisations, roles and billing | SaaS · platform | Advanced | 30–40 h |
| T3-31 | GraphQL back end-for-front end for an OTT app | Media · streaming | Advanced | 25–35 h |
| T3-32 | Video platform with adaptive streaming | EdTech · video learning | Advanced | 30–40 h |
| T3-33 | Marketing automation workflows with BullMQ | Marketing technology · CRM | Advanced | 25–35 h |
| T3-34 | Front-end performance turnaround for a product listing page | E-commerce · conversion | Advanced | 25–35 h |
| T3-35 | Public API with keys, usage metering and a developer portal | API economy · data services | Advanced | 25–35 h |
| T3-36 | End-to-end observability for a Node and React application | SaaS · reliability engineering | Advanced | 25–35 h |
| T3-37 | Quick-commerce ordering with live rider tracking | Quick commerce · grocery | Capstone | 60–80 h |
| T3-38 | Tele-consultation platform with e-prescriptions | Healthtech · telemedicine | Capstone | 60–80 h |
| T3-39 | CRM for small businesses | SaaS · sales software | Capstone | 60–80 h |
| T3-40 | Online assessment platform with integrity signals | EdTech · assessments | Capstone | 60–80 h |

### T3-21 Restaurant reservations with a live waitlist

*Hospitality · restaurants · Phase 2 · Node.js and Express · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A busy restaurant group loses walk-in diners who give up when told "45 minutes", and its tables sit empty when booked guests do not show. Build reservations with table-capacity rules, a live waitlist with honest wait estimates, SMS-style notifications when a table is ready and a host screen to seat guests.

**Business value.** More covers per evening from fuller tables and fewer walk-aways. Measure on a simulated Saturday: table utilisation, average quoted versus actual wait, and guests lost from the waitlist.

**Implementation guidelines**

- Model tables, combinations (two 2-tops make a 4-top) and turn times by party size.
- Estimate waits from current table states and average turn times, and update estimates live.
- Hold a no-show booking for 15 minutes, then release the table.
- Keep the host screen usable on a tablet.

**Tech stack.** Node.js, Express, TypeScript, PostgreSQL with Prisma, Socket.IO, React, an SMS sandbox, Azure

**Step-by-step**

1. Model tables, combinations, bookings, waitlist entries and turn times.
2. Build online booking with slot availability.
3. Build the waitlist with wait estimates.
4. Build the host screen with live table states over Socket.IO.
5. Send "table ready" notifications and handle no-shows.
6. Simulate a Saturday evening and measure.
7. Deploy and write the business case.

**Deliverables.** Repository, simulation results, deployment and business case.

**Stretch goals.** Add deposits for large parties through a payment sandbox.

### T3-22 Multilingual storefront tuned for search and Core Web Vitals

*E-commerce · growth · Phase 2 · Node.js, React · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A D2C brand's single-page React store ranks poorly on Google and loads slowly on mid-range phones, and it wants Hindi and Tamil versions. Rebuild the storefront with server-side rendering and static generation, structured data, multilingual routes and fast loading, and prove the improvement with measurements.

**Business value.** More organic traffic and better conversion on mobile. Measure: Lighthouse performance and SEO scores, Largest Contentful Paint and Interaction to Next Paint on a throttled mobile profile, before and after.

**Implementation guidelines**

- Generate product and category pages statically and revalidate them on change.
- Optimise images (sizes, formats, lazy loading) and fonts.
- Use hreflang and localised URLs for each language.
- Measure with the same throttling profile every time.

**Tech stack.** Next.js (App Router), React, TypeScript, next-intl or similar, schema.org Product markup, Lighthouse CI, Azure Static Web Apps or App Service

**Step-by-step**

1. Measure the existing client-rendered store as the baseline.
2. Build the Next.js store with static generation for catalogue pages.
3. Add English, Hindi and Tamil with localised routes and hreflang.
4. Add structured data, sitemaps and meta tags.
5. Optimise images, fonts and JavaScript bundles.
6. Run Lighthouse CI in GitHub Actions with performance budgets.
7. Compare results and write the business case.

**Deliverables.** Repository, Lighthouse reports before and after, deployment and business case.

**Stretch goals.** Add a product-listing A/B test with an edge-based split.

### T3-23 Embeddable feedback widget with NPS analytics

*SaaS · customer experience · Phase 2 · Node.js and Express · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company wants to know why customers leave, but its survey emails get few replies. Build a lightweight feedback widget any website can embed with one script tag: Net Promoter Score and comments at the right moment, sent to an API, with a dashboard showing NPS trends and comment themes.

**Business value.** Higher response rates and earlier warning of unhappy customers. Measure: widget bundle size and load impact, response capture reliability, and time from response to dashboard.

**Implementation guidelines**

- Keep the widget tiny (under 15 KB gzipped) and load it asynchronously so it never slows the host page.
- Isolate styles with Shadow DOM.
- Authenticate by site key and rate-limit submissions.
- Do not collect personal data unless the host site passes it explicitly.

**Tech stack.** TypeScript, a framework-free widget bundled with Vite (Shadow DOM for style isolation), Node.js, Express, PostgreSQL, React dashboard, Azure

**Step-by-step**

1. Build the widget with configurable triggers (after N page views, on exit intent).
2. Bundle it as one script with a site key.
3. Build the collection API with validation and rate limits.
4. Build the dashboard: NPS over time, by segment and comment list.
5. Group comments into themes with keyword rules (or an LLM API, optionally).
6. Test on two sample host sites and measure the load impact.
7. Deploy and write the business case.

**Deliverables.** Repository, the embeddable script, dashboard and business case.

**Stretch goals.** Add webhook alerts to Slack for detractor responses.

### T3-24 Coupon and promotions engine

*Retail · marketing · Phase 2 · Node.js, MongoDB and PostgreSQL · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retailer's marketing team wants campaigns like "Buy 2 get 1", "10% off above ₹1,999 for first orders", and bank-card offers, but each one needs a developer and some have been abused. Build a promotions engine with configurable rules, stacking policies, usage limits and abuse controls, and an API the checkout calls.

**Business value.** Marketing launches campaigns without developers, and abuse is limited. Measure: campaigns configured without code changes, correct discount on a test basket set (target 100%), and abuse attempts blocked in tests.

**Implementation guidelines**

- Model promotions as data: conditions, actions, priority, stacking rules, limits.
- Calculate discounts deterministically and explain each applied promotion.
- Enforce per-user and global usage limits atomically.
- Write tests for every rule type and combinations.

**Tech stack.** Node.js, TypeScript, Express, PostgreSQL with Prisma, json-rules-engine or your own rule model, Redis for usage counters, Vitest

**Step-by-step**

1. Design the rule model for conditions and actions.
2. Implement the evaluation engine for a basket.
3. Implement stacking and priority rules.
4. Implement usage limits with atomic counters.
5. Build the admin UI to create and schedule campaigns.
6. Test 60 baskets with expected discounts and abuse scenarios.
7. Write the business case.

**Deliverables.** Repository, test basket results, admin UI and business case.

**Stretch goals.** Add simulation: show expected discount cost of a campaign on last month's orders.

### T3-25 Reliable webhook delivery service

*SaaS · developer platform · Phase 2 · Node.js and Express · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS platform notifies customers' systems by webhooks, but deliveries are lost when a customer's endpoint is down and customers cannot verify that a webhook is genuine. Build a webhook delivery service with signed payloads, retries with back-off, per-endpoint queues, a delivery log and a replay button.

**Business value.** Customers' integrations stay in sync, and support tickets about missing webhooks drop. Measure in a simulation with flaky endpoints: eventual delivery rate, deliveries out of order, and time to replay a failed batch.

**Implementation guidelines**

- Sign each payload with a per-endpoint secret and a timestamp to stop replay attacks.
- Retry with exponential back-off and jitter for up to 24 hours, then mark as failed.
- Disable endpoints that fail continuously and notify their owners.
- Never let a slow endpoint delay others.

**Tech stack.** Node.js, TypeScript, BullMQ with Redis, PostgreSQL, HMAC-SHA256 signing, a flaky test endpoint, React for the delivery log, Azure

**Step-by-step**

1. Model endpoints, subscriptions, events and delivery attempts.
2. Build event intake and fan-out to subscribed endpoints.
3. Build delivery workers with signing, timeouts and retries.
4. Build the delivery log and replay.
5. Write a verification snippet customers can use.
6. Simulate 100 endpoints with various failure patterns and measure.
7. Write the business case.

**Deliverables.** Repository, simulation results, verification snippet and business case.

**Stretch goals.** Add per-endpoint ordering guarantees as an option.

### T3-26 Internal operations console with roles and audit

*Fintech · internal tools · Phase 2 · Node.js, React · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A fintech's support and operations staff fix customer issues by running database queries, which is risky and leaves no trace. Build an internal console with search, safe actions (resend statement, unlock account, refund under a limit), role-based permissions, approval for risky actions and a complete audit log.

**Business value.** Faster issue resolution with fewer risky database changes. Measure: time to resolve common tickets with the console versus queries, and actions performed without an audit record (target 0).

**Implementation guidelines**

- Define permissions per action, not just per page.
- Require a second person to approve high-risk actions.
- Write every action to an append-only audit log with before and after values.
- Mask sensitive fields by role.

**Tech stack.** React, TypeScript, Node.js, Express, PostgreSQL, CASL or a custom permission layer, an SSO-style login (OAuth with a test identity provider such as Keycloak), Azure

**Step-by-step**

1. List the 10 most common support tasks and their risks.
2. Design roles and the permission matrix.
3. Build customer search and the detail view with masking.
4. Build the safe actions with validation and limits.
5. Build two-person approval for risky actions.
6. Build the audit log viewer with filters.
7. Time common tasks before and after, and write the business case.

**Deliverables.** Repository, permission matrix, audit samples and business case.

**Stretch goals.** Add a weekly report of unusual console activity.

### T3-27 Offline-first sales app for distributors

*FMCG · distribution · Phase 2 · React, Node.js · Intermediate · 20–25 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Sales representatives for an FMCG distributor visit small shops where mobile data is weak, so they write orders on paper and enter them at night, with mistakes. Build an offline-first progressive web app for taking orders, recording visits and collecting payments, which syncs reliably when the network returns.

**Business value.** Orders reach the warehouse the same day with fewer entry errors. Measure: orders synced without loss in tests with network drops, sync conflicts resolved correctly, and order-entry time per shop.

**Implementation guidelines**

- Store everything locally first and sync in the background with a queue.
- Give each record a client-generated id so retries never duplicate.
- Resolve conflicts with clear rules (for example, the server wins on price, the client wins on quantity).
- Test with the browser's offline mode and throttling.

**Tech stack.** React, TypeScript, Workbox (service worker), IndexedDB (Dexie), Node.js, Express, PostgreSQL, Azure

**Step-by-step**

1. Build the product catalogue and price list cached for offline use.
2. Build order entry, visit logging and payment collection stored in IndexedDB.
3. Build the sync queue with retries and back-off.
4. Build the sync API with idempotency and conflict handling.
5. Show sync status clearly to the representative.
6. Test with simulated network drops and conflicting price updates.
7. Write the business case.

**Deliverables.** Repository, installable PWA, sync test results and business case.

**Stretch goals.** Add route planning for the day's shop visits.

### T3-28 Live shipment tracking with geofencing

*Logistics · last-mile delivery · Phase 2 · Node.js and Express · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A last-mile delivery company's customers phone to ask where their parcel is, and dispatchers cannot see which riders are delayed. Build live tracking: rider apps send location pings, the server detects geofence events (arrived at hub, near customer), shows riders on a live map and sends customers an ETA link.

**Business value.** Fewer "where is my order" calls and earlier action on delays. Measure in a simulation: ping processing latency, ETA accuracy against simulated arrival, and delayed deliveries flagged before the promised time.

**Implementation guidelines**

- Ingest pings efficiently and keep the latest positions in Redis.
- Detect geofence entry and exit on the server, with debouncing for GPS noise.
- Compute ETAs simply first (distance and average speed), then improve.
- Share customer tracking links that expire and show only that shipment.

**Tech stack.** Node.js, TypeScript, Socket.IO, Redis (geospatial commands and pub/sub), PostgreSQL with PostGIS, React with Leaflet or MapLibre, a rider simulator, Azure

**Step-by-step**

1. Build a simulator for 500 riders moving along routes.
2. Build ping ingestion and latest-position storage.
3. Build geofence detection for hubs and customer zones.
4. Build the dispatcher live map with delay highlighting.
5. Build the customer tracking page with ETA.
6. Measure latency at full simulation load and ETA accuracy.
7. Write the business case.

**Deliverables.** Repository, simulator, measurements and business case.

**Stretch goals.** Add automatic reassignment suggestions when a rider is badly delayed.

### T3-29 Collaborative document editor with CRDTs

*SaaS · productivity · Phase 2 · Node.js, React · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A SaaS product wants multiple people to edit the same document at once without locking, conflicts or lost work, including people who edit offline and reconnect. Build a collaborative rich-text editor using conflict-free replicated data types (CRDTs), with presence, cursors, persistence and version history.

**Business value.** Real-time collaboration, a feature customers expect and pay for. Measure: convergence of all clients after concurrent and offline edits (in tests), sync latency, and storage growth per document.

**Implementation guidelines**

- Let Yjs handle merging; focus on persistence, authentication and scaling.
- Persist document updates and snapshot regularly to keep loading fast.
- Authorise each connection to a document.
- Test convergence with automated multi-client scripts.

**Tech stack.** React, TipTap or ProseMirror, Yjs (CRDT), y-websocket or Hocuspocus, Node.js, PostgreSQL for snapshots, Azure

**Step-by-step**

1. Set up the editor with Yjs and a WebSocket provider.
2. Add presence and live cursors.
3. Persist updates and snapshots to PostgreSQL.
4. Add authentication and per-document permissions.
5. Add version history with named versions and restore.
6. Write tests with simulated clients editing concurrently and offline.
7. Measure latency and storage, and write the business case.

**Deliverables.** Repository, convergence tests, measurements and business case.

**Stretch goals.** Add comments anchored to text ranges.

### T3-30 Multi-tenant SaaS foundation: organisations, roles and billing

*SaaS · platform · Phase 2 · Node.js, MongoDB and PostgreSQL · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Every B2B SaaS start-up rebuilds the same foundation: sign-up, organisations, invitations, roles, plans, billing and usage limits. Build that foundation properly once, with strict tenant isolation, subscription billing through a payment sandbox and plan limits enforced in the API.

**Business value.** A start-up can launch a product weeks sooner on a secure base. Measure: tenant-isolation tests passing, plan limits enforced in tests, and time to add a new feature behind a plan.

**Implementation guidelines**

- Enforce isolation in the database with PostgreSQL row-level security, not only in application code.
- Handle billing through webhooks and keep subscription state in your database.
- Check plan limits in one middleware.
- Write isolation tests that try to read other tenants' data.

**Tech stack.** Node.js, TypeScript, Express or NestJS, PostgreSQL with Prisma and row-level security, a payment sandbox with subscriptions (for example Stripe test mode or Razorpay subscriptions), React, Azure

**Step-by-step**

1. Build sign-up, organisations and invitations by email.
2. Build roles (owner, admin, member) and permissions.
3. Turn on row-level security and set the tenant per request.
4. Integrate subscription billing with webhooks.
5. Enforce plan limits (seats, projects, API calls).
6. Write isolation and limit tests.
7. Write the business case.

**Deliverables.** Repository, test results, demo and business case.

**Stretch goals.** Add single sign-on with SAML or OpenID Connect for enterprise plans.

### T3-31 GraphQL back end-for-front end for an OTT app

*Media · streaming · Phase 2 · Node.js and Express · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An OTT streaming app's home screen calls eight services and is slow on mobile networks. Build a GraphQL back end-for-front end that serves the home, title and watch-history screens in one request, batches and caches calls to the underlying services, and protects itself from expensive queries.

**Business value.** Faster app screens and fewer calls to back-end services. Measure: requests per screen, p95 latency on a throttled mobile profile, and calls to downstream services per screen, before and after.

**Implementation guidelines**

- Design the schema around screens, not around back-end services.
- Use DataLoader to batch and deduplicate calls within a request.
- Limit query depth and complexity, and allow persisted queries.
- Return partial data with errors when one service fails.

**Tech stack.** Node.js, TypeScript, Apollo Server or GraphQL Yoga, DataLoader, Redis, mock downstream services (catalogue, recommendations, history, entitlements), Azure

**Step-by-step**

1. Build the mock services with realistic latency.
2. Measure the REST baseline for the home screen.
3. Design the GraphQL schema for three screens.
4. Implement resolvers with DataLoader and caching.
5. Add depth and complexity limits and persisted queries.
6. Measure again and test partial failures.
7. Write the business case.

**Deliverables.** Repository, schema, measurements and business case.

**Stretch goals.** Add subscriptions for "continue watching" updates across devices.

### T3-32 Video platform with adaptive streaming

*EdTech · video learning · Phase 2 · Node.js, Cloud Deployment Essentials (Azure) · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An ed-tech company's lecture videos buffer on student phones because it serves one large MP4 file. Build a video pipeline: uploads are transcoded into several resolutions and packaged for HTTP Live Streaming (HLS), and the player switches quality with network speed.

**Business value.** Less buffering and lower data use for students on slow connections. Measure: start-up time and rebuffering at 3G and 4G throttling, compared with the single MP4, and storage per hour of video.

**Implementation guidelines**

- Transcode in a background worker, never in the API process.
- Produce a bitrate ladder (for example 240p, 480p, 720p) and an HLS master playlist.
- Store segments in Blob Storage and serve them with caching headers.
- Protect premium videos with signed URLs.

**Tech stack.** Node.js, FFmpeg, a job queue (BullMQ), Azure Blob Storage, Azure Container Apps jobs (or a worker container), hls.js in React, Azure CDN (optional)

**Step-by-step**

1. Build upload directly to Blob Storage.
2. Build the transcoding worker with FFmpeg and the HLS packaging.
3. Track job status and show it in the UI.
4. Build the player with hls.js and quality display.
5. Add signed URLs for protected content.
6. Measure playback with throttled networks and compare with the MP4.
7. Write the business case with storage and compute costs.

**Deliverables.** Repository, measurements, cost estimate and business case.

**Stretch goals.** Add automatic subtitles with a speech-to-text service.

### T3-33 Marketing automation workflows with BullMQ

*Marketing technology · CRM · Phase 2 · Node.js and Express · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A marketing team wants customer journeys like "welcome email, wait 2 days, if no purchase send a coupon, then WhatsApp after 5 days", built without developers. Build a workflow engine with a visual builder, delayed steps, branches based on events, per-user state, frequency caps and analytics per step.

**Business value.** Marketing runs journeys without developer time and measures conversion per step. Measure: workflow steps executed on time at 100,000 enrolled users, and conversion by step on simulated data.

**Implementation guidelines**

- Store each user's position in a workflow so it survives restarts.
- Use delayed jobs for waits and event listeners for branches.
- Enforce frequency caps and quiet hours across all workflows.
- Make every step idempotent.

**Tech stack.** Node.js, TypeScript, BullMQ with Redis (delayed jobs), PostgreSQL, React Flow for the builder, email and messaging sandboxes, Azure

**Step-by-step**

1. Define the workflow model (triggers, waits, conditions, actions).
2. Build the visual builder with React Flow.
3. Build the engine: enrolment, delayed steps, branching on events.
4. Implement actions (email, message, add tag) with sandboxes.
5. Add frequency caps and per-step analytics.
6. Enrol 100,000 simulated users and measure timeliness.
7. Write the business case.

**Deliverables.** Repository, builder demo, load-test results and business case.

**Stretch goals.** Add A/B split steps with significance reporting.

### T3-34 Front-end performance turnaround for a product listing page

*E-commerce · conversion · Phase 2 · React · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A marketplace's product listing page takes over five seconds to become usable on a mid-range Android phone, and the team suspects it costs sales. Take a trainer-provided slow React page and make it fast, using measurement at every step: bundle analysis, code splitting, image optimisation, list virtualisation and render profiling.

**Business value.** Faster pages, which retailers link to higher conversion. Measure: Largest Contentful Paint, Interaction to Next Paint, total JavaScript size and React render counts, before and after, on a fixed mobile profile.

**Implementation guidelines**

- Fix a measurement profile and repeat it after every change.
- Address the largest cost first, as shown by data.
- Keep functionality identical; run the existing tests after each change.
- Record each change and its effect in a table.

**Tech stack.** React, Vite, rollup-plugin-visualizer, React Profiler, Lighthouse and WebPageTest, react-window, responsive images

**Step-by-step**

1. Measure the baseline with Lighthouse and the Profiler.
2. Analyse the bundle and remove or replace heavy dependencies.
3. Split code by route and lazy-load below-the-fold components.
4. Optimise images (sizes, formats, priority hints).
5. Virtualise the long product list.
6. Remove unnecessary re-renders with memoisation where the Profiler shows a need.
7. Present the change table and write the business case.

**Deliverables.** Repository with change history, measurements table and business case.

**Stretch goals.** Add performance budgets to CI that fail the build when exceeded.

### T3-35 Public API with keys, usage metering and a developer portal

*API economy · data services · Phase 2 · Node.js and Express · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company wants to sell access to its PIN-code and address-validation data through an API. Build the commercial wrapper: self-service sign-up, API keys, plans with rate limits and monthly quotas, usage metering, invoices from usage and a developer portal with interactive documentation.

**Business value.** A new revenue line with self-service onboarding. Measure: time from sign-up to first successful call, metering accuracy against a request log, and plan limits enforced in tests.

**Implementation guidelines**

- Store API keys hashed and show them only once.
- Rate-limit per key with a sliding window and count usage asynchronously.
- Return standard headers for limits and remaining quota.
- Make usage counts reconcile exactly with the request log.

**Tech stack.** Node.js, TypeScript, Fastify or Express, Redis (rate limits and counters), PostgreSQL, OpenAPI with Redoc or Swagger UI, React portal, Azure

**Step-by-step**

1. Build the address-validation API on a public PIN-code dataset.
2. Build sign-up, key creation, rotation and revocation.
3. Implement plans, rate limits and quotas.
4. Implement usage metering and monthly usage invoices.
5. Build the developer portal with docs, keys and usage charts.
6. Reconcile metering with logs after a load test.
7. Write the business case.

**Deliverables.** Repository, portal, reconciliation results and business case.

**Stretch goals.** Add client SDK generation from the OpenAPI file.

### T3-36 End-to-end observability for a Node and React application

*SaaS · reliability engineering · Phase 2 · Node.js, Cloud Deployment Essentials (Azure) · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** When users report "the app is slow", a SaaS team cannot tell whether the browser, the API or the database is at fault. Instrument the whole stack: traces from the browser through Node services to the database, front-end performance and error data from real users, dashboards and alerts.

**Business value.** Faster diagnosis of user-reported problems. Measure in an exercise with planted faults: time to find the cause of each fault, with and without the new instrumentation.

**Implementation guidelines**

- Propagate trace context from the browser to the API and on to downstream calls.
- Capture real-user metrics (Core Web Vitals) and front-end errors with source maps.
- Correlate logs with traces through the trace id.
- Alert on user-visible symptoms.

**Tech stack.** OpenTelemetry for Node.js and the browser, Azure Monitor Application Insights (or Grafana, Tempo and Loki), pino logs with trace ids, React, Azure

**Step-by-step**

1. Instrument the Node services with OpenTelemetry auto-instrumentation plus custom spans.
2. Instrument the React app for traces, errors and web vitals.
3. Send everything to Application Insights and build dashboards.
4. Add alerts on error rate and latency.
5. Plant 5 faults (slow query, memory leak, front-end error, third-party timeout, bad deployment).
6. Ask a classmate to diagnose them with and without the tools; record the times.
7. Write the business case.

**Deliverables.** Repository, dashboards, fault exercise results and business case.

**Stretch goals.** Add session replay for error sessions, with personal data masked.

### T3-37 Quick-commerce ordering with live rider tracking

*Quick commerce · grocery · Capstone · JavaScript Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A regional quick-commerce start-up promises 20-minute grocery delivery from dark stores. Build the platform: a customer app with store-level availability, ordering and payment sandbox, a dark-store picking screen, rider assignment and live tracking, and an operations dashboard showing orders at risk of missing the promise.

**Business value.** More orders delivered within the promise and fewer cancellations for out-of-stock items. Measure in a simulated peak hour: orders delivered within 20 minutes, picking time, and order lines cancelled for stock.

**Implementation guidelines**

- Show availability from the nearest dark store's live stock, and reserve stock at checkout.
- Assign riders by proximity and current load.
- Track each order's timeline and flag those at risk.
- Simulate customers, pickers and riders together.

**Tech stack.** React (PWA), Node.js, TypeScript, PostgreSQL, Redis, Socket.IO, a payment sandbox, a rider simulator, Azure, GitHub Actions

**Step-by-step**

1. Run discovery with the trainer as operations head.
2. Build the catalogue with store-level stock and serviceable PIN codes.
3. Build cart, checkout, stock reservation and sandbox payment.
4. Build the picking screen with item scanning (simulated).
5. Build rider assignment and live tracking.
6. Build the operations dashboard with at-risk orders.
7. Simulate a peak hour, measure and present the business case.

**Deliverables.** Live demo, repository, simulation results and presentation.

**Stretch goals.** Add substitution suggestions when an item runs out during picking.

### T3-38 Tele-consultation platform with e-prescriptions

*Healthtech · telemedicine · Capstone · JavaScript Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A network of clinics wants to offer video consultations so patients in smaller towns can see specialists. Build booking with doctor availability, payment, a video consultation room, consultation notes and digital prescriptions in line with India's Telemedicine Practice Guidelines, and follow-up reminders.

**Business value.** Specialists reach more patients, and patients save travel. Measure in a pilot simulation: booking completion rate, consultation start delay, and prescriptions issued with all required fields.

**Implementation guidelines**

- Follow the Telemedicine Practice Guidelines: patient identity and consent, doctor registration number on the prescription, restricted drug lists.
- Protect consultation data: encryption in transit and at rest, access limited to the patient and the treating doctor.
- Handle poor networks (audio-only fallback, reconnection).
- Use synthetic data and test accounts only.

**Tech stack.** React, Node.js, TypeScript, PostgreSQL, WebRTC through a managed service or open-source server (for example LiveKit or Jitsi), a payment sandbox, PDF generation, Azure

**Step-by-step**

1. Run discovery and list the guideline requirements.
2. Build doctor profiles, availability and booking with payment.
3. Integrate the video room with waiting-room and reconnection handling.
4. Build consultation notes and prescription generation with required fields.
5. Build reminders and follow-up booking.
6. Build access logs and test access rules.
7. Run a simulated clinic day, measure and present the business case.

**Deliverables.** Live demo, repository, compliance checklist, results and presentation.

**Stretch goals.** Add lab-test ordering from the consultation.

### T3-39 CRM for small businesses

*SaaS · sales software · Capstone · JavaScript Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Small businesses (coaching institutes, real-estate brokers, interior designers) lose leads in WhatsApp chats and notebooks. Build a simple multi-tenant CRM: lead capture from web forms, a pipeline board, follow-up reminders, call and message logging, quotations and conversion reports.

**Business value.** Fewer lost leads and better follow-up discipline. Measure in a simulated month: leads without a follow-up within 24 hours, conversion by source, and time to create a quotation.

**Implementation guidelines**

- Make lead capture work from any website with an embeddable form.
- Keep the pipeline simple and configurable per business.
- Isolate tenants and test it.
- Design for phone screens first.

**Tech stack.** React, Node.js, TypeScript, PostgreSQL with row-level security, BullMQ for reminders, PDF quotations, Azure, GitHub Actions

**Step-by-step**

1. Run discovery with two "customers" from different industries.
2. Build tenants, users, pipelines and stages.
3. Build lead capture forms and import from CSV.
4. Build the pipeline board and lead timeline.
5. Build reminders and the overdue follow-up list.
6. Build quotations and conversion reports.
7. Simulate a month, measure and present the business case.

**Deliverables.** Live demo, repository, simulation results and presentation.

**Stretch goals.** Add WhatsApp click-to-chat links with message templates.

### T3-40 Online assessment platform with integrity signals

*EdTech · assessments · Capstone · JavaScript Full Stack · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A university runs internal tests for 5,000 students at once and needs an online platform that stays up under load, randomises questions, saves answers continuously, flags suspicious behaviour for review and publishes results with analytics on question quality.

**Business value.** Reliable large-scale online tests and data to improve question banks. Measure: answer-save success at 5,000 concurrent users in a load test, recovery after disconnection, and item-analysis reports produced.

**Implementation guidelines**

- Save answers continuously and recover the session after a disconnection.
- Grade on the server and never send answers to the browser.
- Record integrity signals (tab switches, copy-paste, unusual timing) for human review, not automatic penalties.
- Load-test at full scale before any real use.

**Tech stack.** React, Node.js, TypeScript, PostgreSQL, Redis, k6, Azure, GitHub Actions

**Step-by-step**

1. Run discovery with the trainer as the examinations head.
2. Build question banks with tags, difficulty and randomised paper generation.
3. Build the test-taking interface with timer, autosave and recovery.
4. Build server-side grading and result publication.
5. Record integrity signals and build the review screen.
6. Build item analysis (difficulty and discrimination index per question).
7. Load-test 5,000 concurrent users, fix bottlenecks and present the business case.

**Deliverables.** Live demo, repository, load-test report and presentation.

**Stretch goals.** Add coding questions with a sandboxed code runner.

## T4 Software Testing & SDET with AI

Cloud: Azure (default) · 15 h.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T4-21 | Test suite for a UPI-style payment flow | Fintech · payments | Intermediate | 18–22 h |
| T4-22 | Accessibility audit and automated accessibility regression | Government and public services · digital accessibility | Intermediate | 18–22 h |
| T4-23 | Visual regression testing for a design system | Retail · digital product | Intermediate | 15–20 h |
| T4-24 | Test data management with synthetic data and masking | BFSI · test environments | Intermediate | 18–22 h |
| T4-25 | Flaky test detection and tracking dashboard | SaaS · developer productivity | Intermediate | 18–22 h |
| T4-26 | Risk-based cross-browser and device test matrix | E-commerce · quality strategy | Intermediate | 15–20 h |
| T4-27 | Testing a reporting ETL with SQL validation | Insurance · data and reporting | Intermediate | 18–22 h |
| T4-28 | Flash-sale performance engineering | E-commerce · peak readiness | Advanced | 30–40 h |
| T4-29 | Contract testing across microservices with a Pact Broker | Fintech · microservices | Advanced | 25–35 h |
| T4-30 | Resilience testing with fault injection | SaaS · reliability | Advanced | 25–35 h |
| T4-31 | Security testing gates in CI | BFSI · DevSecOps | Advanced | 25–35 h |
| T4-32 | Parallel mobile automation for a food-delivery app | Food delivery · mobile apps | Advanced | 30–40 h |
| T4-33 | Evaluation suite for an AI customer-service chatbot | Customer service · AI quality assurance | Advanced | 25–35 h |
| T4-34 | Ephemeral test environments for every pull request | SaaS · delivery speed | Advanced | 25–35 h |
| T4-35 | Test impact analysis to shorten regression runs | Enterprise software · developer productivity | Advanced | 25–35 h |
| T4-36 | Data quality testing for an analytics pipeline | Analytics · data quality | Advanced | 25–35 h |
| T4-37 | Release quality programme for a banking app | BFSI · digital banking | Capstone | 60–80 h |
| T4-38 | Shared test automation platform for multiple teams | Enterprise · quality engineering | Capstone | 60–80 h |
| T4-39 | Sale-day readiness programme for an online retailer | Retail · peak events | Capstone | 60–80 h |
| T4-40 | Compliance and reliability testing for a healthcare booking system | Healthcare · digital services | Capstone | 60–80 h |

### T4-21 Test suite for a UPI-style payment flow

*Fintech · payments · Phase 2 · API testing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A payments app's money-transfer flow has failed in production in ways the tests never covered: timeouts with money debited but not credited, duplicate requests, reversals. Build an API test suite for a trainer-provided payment service that covers these real failure modes, using mocks for the bank and switch.

**Business value.** Payment failures caught before release, when they are cheap to fix. Measure: failure scenarios covered, defects found in the service under test, and suite run time in CI.

**Implementation guidelines**

- Model the transaction states (initiated, pending, success, failed, reversed) and test every transition.
- Simulate timeouts, late responses and duplicate callbacks with WireMock.
- Assert on money: debits and credits must balance after every scenario.
- Make tests independent with fresh accounts per test.

**Tech stack.** Java with RestAssured (or Playwright API testing in TypeScript), WireMock (bank and switch simulators), TestNG or JUnit 5, Allure, GitHub Actions

**Step-by-step**

1. List the failure modes with the trainer acting as product owner.
2. Draw the state model and derive test cases.
3. Build WireMock stubs for the bank and switch with fault scenarios.
4. Automate happy paths, then each failure mode.
5. Add balance checks after every scenario.
6. Run in CI with Allure reports.
7. Log defects found and write a short quality report.

**Deliverables.** Repository, state model, Allure report, defect list and quality report.

**Stretch goals.** Add tests for the daily settlement and reconciliation file.

### T4-22 Accessibility audit and automated accessibility regression

*Government and public services · digital accessibility · Phase 2 · Framework design · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Public-facing websites in India are expected to meet the Guidelines for Indian Government Websites (GIGW), which require WCAG 2.1 Level AA, and inaccessible sites shut out users with disabilities. Audit a demo public-services site manually and with tools, report issues by severity, and add automated accessibility checks to its regression suite.

**Business value.** An accessible service for all citizens and protection from compliance failures. Measure: WCAG issues found by type, issues caught automatically versus only manually, and regressions blocked in CI.

**Implementation guidelines**

- Combine automated checks with manual testing; automation finds only some issues.
- Map each issue to a WCAG success criterion and give a fix.
- Prioritise by user impact.
- Fail CI on new serious or critical violations.

**Tech stack.** axe-core with Playwright, Lighthouse, NVDA screen reader, keyboard-only testing, WCAG 2.1 AA checklist, GitHub Actions

**Step-by-step**

1. Select 10 key pages and journeys of a demo site.
2. Run automated scans and record violations.
3. Test manually with the keyboard and a screen reader.
4. Check colour contrast, zoom to 200%, form labels and error messages.
5. Write the audit report with severities and fixes.
6. Add axe checks to the Playwright journeys with a CI gate.
7. Write the business case.

**Deliverables.** Audit report, automated checks in CI and business case.

**Stretch goals.** Test one journey with a user who relies on a screen reader and record findings.

### T4-23 Visual regression testing for a design system

*Retail · digital product · Phase 2 · Framework design · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retailer's UI changes keep breaking layouts on pages nobody checked: a CSS change in a button moves the checkout. Set up visual regression testing for its component library and key pages across browsers and viewports, with a review workflow for intended changes.

**Business value.** Layout bugs caught before customers see them. Measure: planted visual regressions detected, false alarms per run, and review time per pull request.

**Implementation guidelines**

- Render in Docker so fonts and anti-aliasing match across machines.
- Mask dynamic content (dates, prices, ads) to avoid false alarms.
- Test key viewports (mobile, tablet, desktop).
- Make updating baselines a deliberate, reviewed step.

**Tech stack.** Playwright screenshot assertions (or Storybook with a visual testing tool), a demo React component library, Docker for consistent rendering, GitHub Actions

**Step-by-step**

1. Select components and pages to cover.
2. Set up screenshot tests with stable test data.
3. Run in Docker and create baselines.
4. Add masks and thresholds to cut false alarms.
5. Plant 10 visual regressions and check which are caught.
6. Add the CI workflow with a baseline-update process.
7. Write the business case.

**Deliverables.** Repository, detection results and business case.

**Stretch goals.** Add dark-mode and right-to-left layout checks.

### T4-24 Test data management with synthetic data and masking

*BFSI · test environments · Phase 2 · Framework design · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's testers copy production data into test environments, which risks customer privacy and breaks DPDP obligations, while purely random data misses real edge cases. Build a test-data service that masks a production-like database while keeping relationships intact, and generates synthetic data for specific test scenarios on demand.

**Business value.** Realistic test data with no customer data exposed. Measure: personal fields left unmasked (target 0), referential integrity checks passing, and time to provision a test dataset.

**Implementation guidelines**

- Classify every column (direct identifier, quasi-identifier, sensitive, safe) first.
- Mask consistently: the same input always gives the same masked value, so joins still work.
- Keep formats valid (PAN, phone, account numbers pass validation).
- Verify with automated checks after masking.

**Tech stack.** Python or Java, PostgreSQL, Faker or Datafaker, SQL, a data-classification sheet, Docker

**Step-by-step**

1. Build a production-like schema with synthetic "production" data.
2. Classify all columns.
3. Implement deterministic masking per type.
4. Implement scenario generators (dormant accounts, joint holders, overdrawn).
5. Verify integrity, formats and absence of original values.
6. Package as a command that provisions a test database.
7. Write the business case.

**Deliverables.** Repository, classification sheet, verification results and business case.

**Stretch goals.** Add subsetting: extract a consistent 5% slice of the database.

### T4-25 Flaky test detection and tracking dashboard

*SaaS · developer productivity · Phase 2 · CI/CD and cloud test environments · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A product team's CI fails often for reasons unrelated to code changes, so developers re-run pipelines and ignore real failures. Build a system that collects test results from every CI run, scores each test's flakiness, finds likely causes and tracks fixes on a dashboard.

**Business value.** Developers trust CI again and waste less time on re-runs. Measure: flaky tests identified, re-runs per week before and after fixes, and causes found.

**Implementation guidelines**

- Define flakiness clearly: a test that both passes and fails on the same commit.
- Track flaky tests and fix their causes; do not hide failures with blind retries.
- Record environment data (runner, browser, duration) to help find causes.
- Use a demo suite with planted flaky tests.

**Tech stack.** JUnit XML or Playwright JSON reports, Python or Node.js for ingestion, PostgreSQL, Grafana or a React dashboard, GitHub Actions API

**Step-by-step**

1. Build a demo suite with tests that are flaky for known reasons (timing, order dependence, shared data).
2. Collect results from repeated CI runs into the database.
3. Compute flakiness scores per test.
4. Build the dashboard: worst tests, trends and owners.
5. Investigate the top flaky tests and fix their causes.
6. Measure re-runs before and after.
7. Write the business case.

**Deliverables.** Repository, dashboard, fix log and business case.

**Stretch goals.** Add an automatic issue for each newly flaky test.

### T4-26 Risk-based cross-browser and device test matrix

*E-commerce · quality strategy · Phase 2 · CI/CD and cloud test environments · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Testing every browser and device combination is impossible, but customers on older Android browsers keep hitting bugs. Use (synthetic) analytics on the store's visitors to build a risk-based browser and device matrix, automate the key journeys across it, and show the coverage achieved for the effort.

**Business value.** The most customer traffic covered for the least test effort. Measure: share of visitor traffic covered by the matrix, run time and cost of the matrix, and browser-specific defects found.

**Implementation guidelines**

- Rank combinations by traffic and by revenue, not by guesswork.
- Run the full matrix nightly and a smaller set on every pull request.
- Separate genuine browser bugs from test issues.
- Document what is not covered and why.

**Tech stack.** Playwright projects (Chromium, Firefox, WebKit, mobile emulation), optional cloud device trial (for example BrowserStack), a synthetic analytics export, GitHub Actions

**Step-by-step**

1. Create a synthetic analytics export of browsers, devices and conversions.
2. Rank combinations and choose tiers.
3. Automate the key journeys.
4. Configure the matrix for pull requests and nightly runs.
5. Run it and record defects by browser.
6. Calculate traffic coverage and run cost.
7. Write the strategy and the business case.

**Deliverables.** Matrix strategy, automation repository, run results and business case.

**Stretch goals.** Add real-device runs for the top two Android devices.

### T4-27 Testing a reporting ETL with SQL validation

*Insurance · data and reporting · Phase 2 · Framework design · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An insurer's regulatory reports come from an ETL job, and a recent wrong figure was found only by the regulator. Build an automated test suite for a trainer-provided ETL that checks completeness, transformation rules, aggregations and reconciliation from source to report, with SQL.

**Business value.** Wrong report figures caught before submission. Measure: planted transformation defects detected and suite run time.

**Implementation guidelines**

- Test at each stage: source to staging, staging to warehouse, warehouse to report.
- Reconcile counts and totals between stages.
- Test each transformation rule with targeted data.
- Make tests repeatable with controlled input data.

**Tech stack.** SQL (PostgreSQL), Python with pytest (or Java with TestNG), a trainer-provided ETL and source data, dbt tests (optional), GitHub Actions

**Step-by-step**

1. Read the ETL mapping document and list the rules.
2. Write completeness and count reconciliation tests.
3. Write transformation tests per rule with crafted rows.
4. Write aggregation and report-figure tests.
5. Add data-quality checks (nulls, duplicates, ranges).
6. Plant defects in a copy of the ETL and measure detection.
7. Write the business case.

**Deliverables.** Repository, rule-to-test mapping, detection results and business case.

**Stretch goals.** Add tests for slowly changing dimensions.

### T4-28 Flash-sale performance engineering

*E-commerce · peak readiness · Phase 2 · Performance and mobile basics · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce company's site slowed to a crawl in its last flash sale. Plan and run a performance engineering exercise on a demo store: model the sale traffic, run load, stress, spike and soak tests, find bottlenecks with monitoring, work with "developers" on fixes and produce a capacity recommendation.

**Business value.** The next sale survives its peak, with known headroom. Measure: maximum throughput at the response-time target, the breaking point, and improvement after fixes.

**Implementation guidelines**

- Model traffic from the sale scenario: arrival rate, user journeys and their mix.
- Monitor server, database and application metrics during every test.
- Change one thing between test runs.
- Report results against agreed objectives.

**Tech stack.** k6 or JMeter, Azure Load Testing (optional), a demo store deployed on Azure or locally, Grafana or Azure Monitor, a database profiler

**Step-by-step**

1. Agree performance objectives and the traffic model.
2. Script the journeys with realistic data and think times.
3. Run baseline and load tests; find the first bottleneck.
4. Work through fixes (indexes, caching, pool sizes) and re-test.
5. Run spike and 2-hour soak tests.
6. Find the breaking point and recommend capacity.
7. Write the report and business case.

**Deliverables.** Test scripts, results, bottleneck analysis, capacity recommendation and business case.

**Stretch goals.** Add a queue-based "virtual waiting room" and test it.

### T4-29 Contract testing across microservices with a Pact Broker

*Fintech · microservices · Phase 2 · API testing · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A fintech's teams deploy services independently, and integrations break when one team changes a field. Introduce consumer-driven contract testing across four services: consumers publish contracts, providers verify them in their pipelines and a "can I deploy" check blocks breaking releases.

**Business value.** Teams release independently without breaking each other. Measure: breaking changes blocked in a demo, integration defects found before deployment, and pipeline time added.

**Implementation guidelines**

- Write contracts from the consumer's real needs, not the full provider API.
- Use provider states to set up test data.
- Tag versions by environment and gate deployments with can-i-deploy.
- Keep contract tests fast and separate from end-to-end tests.

**Tech stack.** Pact (JVM or JS), Pact Broker (Docker), four demo services, GitHub Actions

**Step-by-step**

1. Run the Pact Broker in Docker.
2. Write consumer tests for each service pair and publish contracts.
3. Add provider verification to each provider's pipeline.
4. Add can-i-deploy checks before deployment.
5. Demonstrate a breaking change being blocked.
6. Demonstrate a safe change passing.
7. Write the business case.

**Deliverables.** Repository, broker screenshots, pipeline runs and business case.

**Stretch goals.** Add bi-directional contracts using the provider's OpenAPI file.

### T4-30 Resilience testing with fault injection

*SaaS · reliability · Phase 2 · CI/CD and cloud test environments · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS product's services claim to handle failures with retries, timeouts and fallbacks, but nobody has tested them. Design experiments that inject faults (latency, dropped connections, a dead database, a slow dependency) into a demo system, observe behaviour and report weaknesses with fixes.

**Business value.** Outages prevented by finding weak points in a controlled way. Measure: experiments run, weaknesses found, and user-visible errors during each fault before and after fixes.

**Implementation guidelines**

- Write a hypothesis for each experiment ("if the payment service adds 2 seconds of latency, checkout still completes within 5 seconds").
- Start small and stop experiments that cause unexpected damage.
- Run with background load so effects are realistic.
- Turn every weakness into a fix and a regression test.

**Tech stack.** Toxiproxy, Docker Compose, a demo microservice system, k6 for background load, Grafana or logs

**Step-by-step**

1. Map the system's dependencies.
2. Write 8 hypotheses.
3. Insert Toxiproxy between services and dependencies.
4. Run each experiment under load and record results.
5. Report weaknesses with evidence.
6. Fix two of them (timeouts, fallbacks) and re-run.
7. Write the business case.

**Deliverables.** Experiment plans, results, fixes and business case.

**Stretch goals.** Automate one experiment as a scheduled CI job.

### T4-31 Security testing gates in CI

*BFSI · DevSecOps · Phase 2 · CI/CD and cloud test environments · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's quality team is asked to make security part of every build, not an annual audit. Add static analysis, dependency scanning, secret scanning and dynamic scanning to the pipeline of a trainer-provided web app, tune the rules to cut noise and block releases with serious findings.

**Business value.** Vulnerabilities found within minutes of being introduced, at lower cost to fix. Measure: planted vulnerabilities detected, false positives after tuning, and pipeline time added.

**Implementation guidelines**

- Start with a baseline of existing findings and fail only on new serious ones.
- Triage each rule's findings and suppress false positives with a reason.
- Run dynamic scans against a temporary deployment, never production.
- Report results where developers will see them (the pull request).

**Tech stack.** Semgrep or SonarQube Community (SAST), OWASP Dependency-Check or npm audit or Trivy (dependencies), Gitleaks (secrets), OWASP ZAP baseline and API scans (DAST), GitHub Actions

**Step-by-step**

1. Plant 10 known vulnerabilities (injection, hard-coded secret, vulnerable library, missing headers).
2. Add each scanner to the pipeline.
3. Record detections and false positives.
4. Tune rules and set quality gates.
5. Show a pull request blocked by a new serious finding.
6. Measure the time added to the pipeline.
7. Write the business case.

**Deliverables.** Pipeline configuration, detection matrix, tuning log and business case.

**Stretch goals.** Add infrastructure-as-code scanning with Checkov.

### T4-32 Parallel mobile automation for a food-delivery app

*Food delivery · mobile apps · Phase 2 · Performance and mobile basics · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A food-delivery company releases its Android app weekly, and manual regression on devices takes three days. Build an Appium framework that runs the key journeys (search, add to cart, apply coupon, checkout, track order) in parallel on several emulators, with reports and screenshots, to cut regression time.

**Business value.** Faster weekly releases with consistent regression coverage. Measure: regression time manually versus automated, flaky-test rate over 10 runs, and defects found.

**Implementation guidelines**

- Use accessibility ids as locators, agreed with the "developers".
- Use page objects for screens and share flows.
- Run sessions in parallel on separate emulators with separate test data.
- Reset app state between tests reliably.

**Tech stack.** Appium 2 (UiAutomator2), Java or TypeScript (WebdriverIO), Android emulators, Appium Grid or parallel sessions, Allure, a demo app

**Step-by-step**

1. Set up emulators with different Android versions and screen sizes.
2. Build the framework with screen objects and configuration.
3. Automate the key journeys.
4. Add API-based test-data setup.
5. Run in parallel and fix isolation problems.
6. Measure run time and flakiness over 10 runs.
7. Write the business case.

**Deliverables.** Repository, reports, measurements and business case.

**Stretch goals.** Add network-condition tests (slow 3G) for the tracking screen.

### T4-33 Evaluation suite for an AI customer-service chatbot

*Customer service · AI quality assurance · Phase 2 · AI-Assisted Engineering: AI test generation and maintenance · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A telecom company is launching an AI chatbot to answer billing and plan questions. Testers cannot check AI output with exact assertions. Build an evaluation suite for a trainer-provided chatbot: golden questions with expected facts, checks for hallucination, refusal of out-of-scope requests, prompt-injection attempts and tone, run on every change.

**Business value.** The chatbot is safe to launch, and quality is tracked over time. Measure: share of golden questions answered correctly, hallucination and policy-violation rates, and injection attempts resisted.

**Implementation guidelines**

- Write expected facts for each question rather than exact answers.
- Check an LLM judge against human labels before relying on it.
- Include adversarial cases: injection, off-topic requests, requests for other customers' data.
- Report trends across versions.

**Tech stack.** Python, pytest, an LLM API for judging, a trainer-provided chatbot (RAG over plan documents), promptfoo or DeepEval (optional), GitHub Actions

**Step-by-step**

1. Write 100 golden questions with expected facts and sources.
2. Write 30 out-of-scope and 30 adversarial prompts.
3. Build automated checks: fact presence, citation, refusal.
4. Build an LLM judge for tone and correctness, and validate it on 40 human-labelled answers.
5. Run the suite against two chatbot versions and compare.
6. Add it to CI with thresholds.
7. Write the business case.

**Deliverables.** Test sets, the suite, comparison report and business case.

**Stretch goals.** Add multilingual cases (Hindi and Hinglish).

### T4-34 Ephemeral test environments for every pull request

*SaaS · delivery speed · Phase 2 · CI/CD and cloud test environments · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Several teams share one QA environment, so tests collide, data is corrupted and teams wait for their turn. Build pipelines that create a fresh, isolated environment for each pull request on Azure, seed test data, run the suites, post the results and destroy the environment.

**Business value.** No waiting for a shared environment and fewer false failures from shared data. Measure: environment creation time, cost per pull request, and test failures caused by environment conflicts (target 0).

**Implementation guidelines**

- Name every resource after the pull request number and tag it.
- Seed data with scripts so each environment starts identical.
- Always tear down, including when the pipeline fails or is cancelled.
- Add a nightly clean-up job for anything left behind.

**Tech stack.** GitHub Actions, Docker, Azure Container Apps (or Docker Compose on a runner), Azure Database for PostgreSQL or a containerised database, Azure CLI with OpenID Connect

**Step-by-step**

1. Containerise the application and its dependencies.
2. Write scripts to create and destroy a pull-request environment.
3. Seed test data.
4. Run API and UI suites against the environment.
5. Post the environment URL and results on the pull request.
6. Add teardown and nightly clean-up.
7. Measure time and cost, and write the business case.

**Deliverables.** Workflows, scripts, cost and time measurements, and business case.

**Stretch goals.** Add a manual "keep alive" label for exploratory testing.

### T4-35 Test impact analysis to shorten regression runs

*Enterprise software · developer productivity · Phase 2 · Framework design · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An enterprise product's full regression takes four hours, so developers wait or skip it. Build test impact analysis: map each test to the code it exercises using coverage data, and on each change run only the tests affected by it, with a safety net of full runs nightly.

**Business value.** Much faster feedback on most changes with the same safety. Measure: average tests run per change, pipeline time, and defects missed by the selection that the nightly run caught.

**Implementation guidelines**

- Build the map from per-test coverage in a scheduled full run.
- Select tests from changed files and methods; always include tests for changed tests themselves.
- Fall back to the full suite for risky changes (build files, configuration, shared libraries).
- Measure misses honestly.

**Tech stack.** Java with JaCoCo (per-test coverage) or JavaScript with Istanbul, Git diff, Python or Java for the mapping tool, GitHub Actions

**Step-by-step**

1. Collect per-test coverage on a full run.
2. Build the test-to-code map.
3. Implement selection from a Git diff.
4. Integrate selection into the pull-request pipeline.
5. Keep the nightly full run and compare its failures with selected runs.
6. Replay 30 historical commits and measure time saved and misses.
7. Write the business case.

**Deliverables.** Repository, selection tool, replay results and business case.

**Stretch goals.** Prioritise selected tests by historical failure rate.

### T4-36 Data quality testing for an analytics pipeline

*Analytics · data quality · Phase 2 · Framework design · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's dashboards sometimes show wrong numbers because upstream data changes silently: a new null column, duplicated rows, a currency switch. Build data-quality tests for a pipeline with expectations at each stage, alerts on failure and a report business users can read.

**Business value.** Wrong numbers stopped before they reach decision-makers. Measure: planted data issues detected, time to detect, and false alerts.

**Implementation guidelines**

- Define expectations from business rules, not just technical types.
- Check freshness, volume, schema, uniqueness and value ranges.
- Quarantine bad batches instead of publishing them.
- Publish readable data-quality reports.

**Tech stack.** Great Expectations (or dbt tests or Soda Core), Python, PostgreSQL, Airflow (optional), GitHub Actions

**Step-by-step**

1. Map the pipeline stages and the business rules.
2. Write expectations for each stage.
3. Run them in the pipeline and stop on critical failures.
4. Generate data docs as the readable report.
5. Plant 10 realistic data issues and measure detection.
6. Tune thresholds to reduce false alerts.
7. Write the business case.

**Deliverables.** Expectation suites, detection results, reports and business case.

**Stretch goals.** Add anomaly detection on daily volumes.

### T4-37 Release quality programme for a banking app

*BFSI · digital banking · Capstone · SDET · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A bank is releasing a new version of its retail banking web app and wants evidence that it is ready. Act as the quality engineering team: write the test strategy, automate UI and API regression, run performance and security tests, track defects and produce a go/no-go recommendation with evidence.

**Business value.** A confident release decision backed by evidence. Measure: requirement coverage, defects found by severity and phase, automation pass rate over runs, and performance and security results against agreed criteria.

**Implementation guidelines**

- Agree exit criteria with the "release manager" at the start.
- Prioritise testing by risk to customers and the bank.
- Report daily with clear metrics.
- Base the recommendation only on evidence.

**Tech stack.** Playwright or Selenium, RestAssured, k6 or JMeter, OWASP ZAP, Jira, Allure, GitHub Actions, a trainer-provided banking app

**Step-by-step**

1. Write the test strategy and exit criteria.
2. Build traceability from requirements to tests.
3. Automate UI and API regression.
4. Run performance and security tests.
5. Manage defects through triage to closure.
6. Produce daily reports and the final release-readiness report.
7. Present the go/no-go recommendation to a panel.

**Deliverables.** Strategy, automation repository, reports, defect log and presentation.

**Stretch goals.** Add an accessibility audit of the key journeys.

### T4-38 Shared test automation platform for multiple teams

*Enterprise · quality engineering · Capstone · SDET · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** In a large company each team built its own test framework, so skills do not transfer and results cannot be compared. Build a shared platform: a reusable framework library, project templates, a results service that collects runs from all teams and a portal with quality trends.

**Business value.** Faster automation for new teams and one view of quality across products. Measure: time for a new team to get its first tests running, adoption by demo teams, and trend reports produced.

**Implementation guidelines**

- Design the library for extension, not modification.
- Use a standard result format so any runner can report.
- Write documentation and a quick-start guide.
- Pilot with two demo teams and act on their feedback.

**Tech stack.** Java or TypeScript framework library (Playwright and API clients), project templates, a results API (Node.js or Spring Boot), PostgreSQL, React portal, GitHub Actions

**Step-by-step**

1. Interview the "teams" and collect requirements.
2. Build the framework library and templates.
3. Build the results service and ingestion.
4. Build the portal: pass rates, flakiness, duration and coverage by team.
5. Onboard two demo teams and measure time to first tests.
6. Improve based on feedback.
7. Present the platform and the business case.

**Deliverables.** Library, templates, portal, onboarding results and presentation.

**Stretch goals.** Add notifications when a team's pass rate drops.

### T4-39 Sale-day readiness programme for an online retailer

*Retail · peak events · Capstone · SDET · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An online retailer's biggest sale of the year is in six weeks. Run the readiness programme for a demo store: traffic modelling, performance and spike tests, resilience experiments, monitoring checks, a frozen regression suite and a war-room runbook, ending in a go/no-go review.

**Business value.** The sale runs without outages, protecting the year's biggest revenue day. Measure: capacity headroom at the forecast peak, weaknesses found and fixed, and runbook drills completed.

**Implementation guidelines**

- Plan backwards from the sale date with clear checkpoints.
- Test the whole system, including third parties (payments, SMS) with mocks.
- Rehearse the war room with a drill.
- Make the go/no-go decision against criteria agreed in advance.

**Tech stack.** k6 or JMeter, Toxiproxy, Playwright, Grafana or Azure Monitor, a demo store, GitHub Actions

**Step-by-step**

1. Write the readiness plan and criteria.
2. Model forecast traffic and run load and spike tests.
3. Run resilience experiments on key dependencies.
4. Verify monitoring and alerting with injected faults.
5. Freeze and harden the regression suite.
6. Write the war-room runbook and run a drill.
7. Present the go/no-go review and business case.

**Deliverables.** Readiness plan, test results, runbook, drill report and presentation.

**Stretch goals.** Add a post-event analysis template and fill it from a simulated event.

### T4-40 Compliance and reliability testing for a healthcare booking system

*Healthcare · digital services · Capstone · SDET · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A hospital chain's online appointment system handles personal health data and must work for elderly and disabled patients. Test it end to end: functional and API automation, access-control and privacy tests, accessibility, performance on booking days, and a compliance checklist against the DPDP Act and the hospital's policies.

**Business value.** A booking system patients can rely on, with privacy and access protected. Measure: requirement coverage, access-control and privacy test results, accessibility issues by severity, and performance at peak booking load.

**Implementation guidelines**

- Write privacy and access-control tests as carefully as functional ones.
- Test with personas, including elderly and screen-reader users.
- Use synthetic patient data only.
- Map each compliance requirement to evidence.

**Tech stack.** Playwright, RestAssured or Playwright API testing, axe-core, k6, OWASP ZAP, Jira, a trainer-provided booking system

**Step-by-step**

1. Write the strategy, personas and compliance checklist.
2. Automate booking, rescheduling and cancellation journeys.
3. Test access control (patient, doctor, admin) and data exposure in APIs.
4. Run accessibility audits with tools and manual checks.
5. Run performance tests for the morning booking peak.
6. Track defects and retest fixes.
7. Present the quality and compliance report.

**Deliverables.** Strategy, automation, compliance evidence, reports and presentation.

**Stretch goals.** Add tests for consent capture and withdrawal.

## T5 Data Analytics & Engineering

Cloud: Engineer lane: Azure (default) · 10 h · analyst lane: none.

> Projects 21–22 suit both lanes. Analyst lane: 23–25, 28–31 and capstones 37–38. Engineer lane: 26–27, 32–36 and capstones 39–40, on Azure by default. The analyst lane needs no cloud.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T5-21 | Margin leakage analysis for a retail chain | Retail and FMCG · profitability | Intermediate | 18–22 h |
| T5-22 | Credit card spend analysis for customer insights | BFSI · cards | Intermediate | 18–22 h |
| T5-23 | Store performance scorecard and target setting | Retail · operations management | Intermediate | 18–22 h |
| T5-24 | OTIF supply performance dashboard | Manufacturing · supply chain | Intermediate | 18–22 h |
| T5-25 | Hospital bed occupancy and patient flow analysis | Healthcare · hospital operations | Intermediate | 18–22 h |
| T5-26 | Data contracts between product and data teams | E-commerce · data platform | Intermediate | 18–22 h |
| T5-27 | Storage layout optimisation for a data lake | Any industry · data platform cost | Intermediate | 18–22 h |
| T5-28 | Price elasticity and markdown optimisation | Retail · pricing | Advanced | 25–35 h |
| T5-29 | Marketing mix modelling for a D2C brand | D2C · marketing analytics | Advanced | 25–35 h |
| T5-30 | Credit scorecard with weight of evidence | BFSI · credit risk | Advanced | 25–35 h |
| T5-31 | SKU-store demand forecasting with machine learning | FMCG · demand planning | Advanced | 30–40 h |
| T5-32 | Change data capture pipeline with Debezium and Kafka | E-commerce · data engineering | Advanced | 30–40 h |
| T5-33 | Predictive maintenance pipeline for factory sensors | Manufacturing · Industry 4.0 | Advanced | 30–40 h |
| T5-34 | Data governance with Unity Catalog | BFSI · data governance | Advanced | 25–35 h |
| T5-35 | Spark performance tuning on telecom call records | Telecom · big data | Advanced | 25–35 h |
| T5-36 | Feature pipeline and MLOps for churn prediction | Telecom · MLOps | Advanced | 30–40 h |
| T5-37 | Customer 360 and retention strategy for a bank | BFSI · retail banking | Capstone | 60–80 h |
| T5-38 | Category management and assortment optimisation | Retail · category management | Capstone | 60–80 h |
| T5-39 | Lakehouse migration from an on-premises warehouse | Manufacturing · data modernisation | Capstone | 60–80 h |
| T5-40 | Real-time operations analytics for a delivery platform | Food delivery · operations | Capstone | 60–80 h |

### T5-21 Margin leakage analysis for a retail chain

*Retail and FMCG · profitability · Phase 2 · Advanced SQL · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A supermarket chain's sales grow but margins fall, and management suspects leakage: unauthorised discounts, price overrides at the till, returns without receipts, and promotions that run past their end dates. Find and size the leakage with SQL on a year of transaction data and recommend controls.

**Business value.** Recovering even a small share of revenue lost to leakage goes straight to profit. Measure: leakage found by type and store in rupees, with the queries that prove it, and the estimated recovery from each recommended control.

**Implementation guidelines**

- Define each leakage type precisely before querying.
- Compare each store and cashier with peers to find outliers.
- Separate likely errors from likely abuse, and be careful with accusations.
- Quantify everything in rupees.

**Tech stack.** PostgreSQL, SQL (window functions, CTEs), a synthetic transaction dataset with planted leakage, Power BI or Excel for the summary

**Step-by-step**

1. Generate a year of transactions for 30 stores with planted leakage patterns.
2. Write queries for discounts above policy, overrides, returns without receipts and promotions out of date range.
3. Rank stores and cashiers by leakage against peers.
4. Size total leakage by type.
5. Recommend controls (approval thresholds, return rules, promotion end-date checks).
6. Estimate recovery for each control with stated assumptions.
7. Present findings to a "CFO" panel.

**Deliverables.** SQL scripts, findings report, summary dashboard and business case.

**Stretch goals.** Build a daily exception report that flags new cases automatically.

### T5-22 Credit card spend analysis for customer insights

*BFSI · cards · Phase 2 · Python for data, Advanced SQL · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's card team wants to grow spending by understanding customers: who spends on what, when, and who is drifting away. Analyse a year of synthetic card transactions to build spend profiles, find life events (new city, new baby, travel), detect declining customers and propose targeted offers.

**Business value.** Better-targeted offers that lift spend at lower cost than blanket campaigns. Measure: segments found and their size and value, customers flagged as declining, and projected uplift with stated response-rate assumptions.

**Implementation guidelines**

- Use merchant category codes to group spending meaningfully.
- Detect change, not just levels: compare recent months with each customer's own history.
- Protect privacy: aggregated, synthetic data only.
- Turn insights into specific offers with an expected cost and return.

**Tech stack.** Python (pandas), SQL, merchant category codes, Seaborn or Plotly, a synthetic transaction generator

**Step-by-step**

1. Generate transactions for 20,000 customers with realistic patterns and planted life events.
2. Build monthly spend profiles by category.
3. Segment customers by spend mix and value.
4. Detect declining customers and likely life events.
5. Propose offers per segment and event.
6. Estimate campaign return with stated assumptions.
7. Present the findings and the business case.

**Deliverables.** Notebook, segment profiles, offer proposals and business case.

**Stretch goals.** Design an A/B test to validate the top offer.

### T5-23 Store performance scorecard and target setting

*Retail · operations management · Phase 2 · Analyst lane · Power BI and DAX in depth · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A fashion retailer sets the same growth target for every store, so strong stores coast and weak ones give up. Build a Power BI scorecard that compares stores fairly (adjusting for size, location type and footfall), sets targets from each store's potential and shows managers where they stand each week.

**Business value.** Fairer targets that motivate and lift sales across the network. Measure: spread of target achievement under the old and new method on historical data, and adoption of the scorecard in a user test.

**Implementation guidelines**

- Compare like with like: group stores by format and location type.
- Use sales per square foot, conversion rate (bills ÷ footfall) and average bill value, not only total sales.
- Show managers their own store with peer benchmarks under row-level security.
- Explain the target method so managers trust it.

**Tech stack.** Power BI (DAX, what-if parameters, row-level security), SQL, Excel for target modelling, a synthetic store dataset

**Step-by-step**

1. Build the store data model with sales, footfall, area and attributes.
2. Create peer groups and KPIs.
3. Design the target method (for example peer-group percentile of the KPIs).
4. Back-test it on last year: how many stores would have hit target.
5. Build the scorecard with store, region and national views and row-level security.
6. Test with two "store managers" and improve.
7. Present and write the business case.

**Deliverables.** Power BI file, target model, back-test results and business case.

**Stretch goals.** Add weekly commentary generated from the data for each store.

### T5-24 OTIF supply performance dashboard

*Manufacturing · supply chain · Phase 2 · Analyst lane · Analytics cases and storytelling · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A consumer-goods manufacturer's biggest retail customer fines it for orders not delivered on time and in full (OTIF). Build an OTIF analysis and dashboard that measures performance by customer, plant, product and carrier, finds the root causes of failures and estimates the penalties avoided by fixing them.

**Business value.** Lower penalties and better standing with key customers. Measure: OTIF by dimension, failures broken down by cause, and penalties at stake per cause.

**Implementation guidelines**

- Agree definitions: on time by which date (requested or promised), in full by line or by order.
- Classify each failure by cause (stock-out, late dispatch, carrier delay, order change).
- Use a Pareto view to focus on the few causes behind most failures.
- Quantify penalties per cause.

**Tech stack.** SQL, Python or Power Query, Power BI, a synthetic order and shipment dataset

**Step-by-step**

1. Generate a year of orders, lines and shipments with cause patterns.
2. Calculate OTIF at line and order level.
3. Classify failures and build the Pareto analysis.
4. Build the dashboard with drill-down by customer, plant, SKU and carrier.
5. Estimate penalties and the savings from fixing the top causes.
6. Write recommendations.
7. Present the business case.

**Deliverables.** Dashboard, analysis, recommendations and business case.

**Stretch goals.** Add a forecast of next month's OTIF risk by customer.

### T5-25 Hospital bed occupancy and patient flow analysis

*Healthcare · hospital operations · Phase 2 · Analyst lane · Python analytics · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A hospital's emergency patients wait hours for a bed while some wards have empty beds by evening, because discharges happen late in the day. Analyse admission and discharge data to show occupancy by hour, the cost of late discharges and the effect of a "discharge before noon" policy.

**Business value.** Shorter emergency waits and more admissions with the same beds. Measure: average emergency boarding time and bed-hours lost, now and under the simulated policy.

**Implementation guidelines**

- Model occupancy by the hour, not just daily averages.
- Link emergency waiting times to bed availability.
- Simulate the policy change with stated assumptions.
- Use synthetic patient data only.

**Tech stack.** Python (pandas, Matplotlib), SimPy for a simple simulation (optional), Power BI, a synthetic admissions dataset

**Step-by-step**

1. Generate a year of admissions and discharges by ward with realistic timing.
2. Build hourly occupancy curves by ward and weekday.
3. Measure emergency boarding times and relate them to bed availability.
4. Simulate earlier discharges and estimate the effect.
5. Estimate extra admissions possible and their value.
6. Build a dashboard for the medical superintendent.
7. Present the business case.

**Deliverables.** Notebook, simulation, dashboard and business case.

**Stretch goals.** Add a next-day bed demand forecast.

### T5-26 Data contracts between product and data teams

*E-commerce · data platform · Phase 2 · Engineer lane · Data modelling and warehousing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce company's dashboards break every few weeks when product engineers rename or retype fields in their events. Introduce data contracts: schemas agreed between producers and the data team, checked automatically in the producers' pipelines and at ingestion, with clear rules for evolving them.

**Business value.** Fewer broken dashboards and less firefighting by the data team. Measure: breaking changes blocked before release in a demo, and incidents caused by schema changes before and after (simulated).

**Implementation guidelines**

- Version every schema and define compatibility rules (backward compatible changes allowed).
- Check contracts in the producer's CI and again at ingestion.
- Quarantine events that break the contract.
- Give ownership of each contract to a named team.

**Tech stack.** JSON Schema or Avro, a schema registry (Confluent Schema Registry or a Git-based registry), Python, pytest, GitHub Actions, PostgreSQL or Delta tables

**Step-by-step**

1. Pick three event types and write their contracts.
2. Set up the registry and compatibility rules.
3. Add contract checks to a producer's CI.
4. Add validation at ingestion with quarantine.
5. Demonstrate a blocked breaking change and an allowed compatible change.
6. Write the contract process for teams.
7. Write the business case.

**Deliverables.** Contracts, registry set-up, CI checks, demo and business case.

**Stretch goals.** Generate documentation and sample data from the contracts.

### T5-27 Storage layout optimisation for a data lake

*Any industry · data platform cost · Phase 2 · Engineer lane · Databricks with a cloud data lake · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's data-lake queries are slow and its cloud bill is rising, because data is stored as many small CSV files with no partitioning. Redesign the storage layout with columnar formats, partitioning, file sizing, compaction and Z-ordering, and measure the effect on query time and cost.

**Business value.** Faster queries and lower compute and storage costs. Measure: query time and data scanned for 10 benchmark queries, storage size, and estimated monthly cost before and after.

**Implementation guidelines**

- Choose partition columns from how data is queried, and avoid too many small partitions.
- Aim for file sizes in the hundreds of megabytes.
- Benchmark the same queries each time.
- Set a budget alert and delete resources after the review.

**Tech stack.** Azure Data Lake Storage Gen2, Databricks or Spark, Delta Lake (OPTIMIZE, Z-ORDER), Parquet, a benchmark query set

**Step-by-step**

1. Load a large dataset as many small CSV files.
2. Run 10 benchmark queries and record time and data scanned.
3. Convert to Parquet and then Delta; re-run.
4. Add partitioning and re-run.
5. Compact files and apply Z-ordering; re-run.
6. Estimate costs from the measurements.
7. Write the business case.

**Deliverables.** Notebooks, benchmark table, cost estimate and business case.

**Stretch goals.** Add liquid clustering and compare with partitioning.

### T5-28 Price elasticity and markdown optimisation

*Retail · pricing · Phase 2 · Analyst lane · Machine learning for analysts · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A fashion retailer clears end-of-season stock with deep blanket discounts and still ends up with unsold inventory. Estimate price elasticity by category from sales history and build a markdown plan that sells through the stock by season end at the highest possible margin.

**Business value.** Higher margin on end-of-season stock and less left unsold. Measure: margin and sell-through of the optimised plan against the blanket-discount baseline, in a simulation using the estimated elasticities.

**Implementation guidelines**

- Estimate elasticity with log-log regression controlling for seasonality and promotions.
- Check estimates for sense (negative, plausible size) before using them.
- Optimise markdown depth and timing under stock and season-end constraints.
- State assumptions and limits clearly.

**Tech stack.** Python (pandas, statsmodels, SciPy optimisation), a synthetic sales and price history, Power BI or Plotly

**Step-by-step**

1. Generate sales history with price changes and known elasticities.
2. Estimate elasticities by category and check them against the known values.
3. Build the demand model under price changes.
4. Optimise a weekly markdown schedule per category.
5. Simulate the season under the baseline and the optimised plan.
6. Compare margin and sell-through.
7. Present the business case to a "merchandising head".

**Deliverables.** Notebook, elasticity estimates, markdown plan, simulation and business case.

**Stretch goals.** Add store clusters with different elasticities.

### T5-29 Marketing mix modelling for a D2C brand

*D2C · marketing analytics · Phase 2 · Analyst lane · Machine learning for analysts · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A D2C skincare brand spends across search, social, influencers and TV, and each channel claims credit for the same sales. Build a marketing mix model from weekly spend and sales to estimate each channel's contribution and return, and recommend how to reallocate next quarter's budget.

**Business value.** Better return on marketing spend through evidence-based allocation. Measure: estimated return per channel with uncertainty, and projected sales from the reallocated budget versus the current split.

**Implementation guidelines**

- Model carry-over (adstock) and diminishing returns (saturation) for each channel.
- Control for seasonality, price and promotions.
- Validate the model by recovering known effects in the synthetic data and with a hold-out period.
- Show uncertainty; do not present point estimates as facts.

**Tech stack.** Python, statsmodels or PyMC (or Meta's Robyn or Google's Meridian as references), pandas, Plotly, a synthetic weekly dataset with known effects

**Step-by-step**

1. Generate 3 years of weekly data with known channel effects.
2. Transform spend with adstock and saturation.
3. Fit the regression (or Bayesian) model.
4. Check recovered effects against the known values and the hold-out fit.
5. Compute contribution and return per channel.
6. Optimise the budget split under constraints.
7. Present the recommendation and the business case.

**Deliverables.** Notebook, model validation, budget recommendation and business case.

**Stretch goals.** Compare with a simple last-click attribution and explain the differences.

### T5-30 Credit scorecard with weight of evidence

*BFSI · credit risk · Phase 2 · Analyst lane · Machine learning for analysts · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A small-finance bank wants an application scorecard for two-wheeler loans that its credit team can understand and regulators can review. Build a points-based scorecard with weight of evidence (WoE) and information value (IV), validate it properly and set cut-offs that balance approval rate and bad rate.

**Business value.** Faster, consistent credit decisions with controlled default risk. Measure: Gini and KS statistic on a hold-out set, stability over time (PSI), and the approval-rate versus bad-rate trade-off at the chosen cut-off.

**Implementation guidelines**

- Bin variables monotonically and check that WoE trends make business sense.
- Select variables by IV and correlation, and keep the model simple.
- Validate out of time, not just out of sample.
- Check for variables that could discriminate unfairly, and exclude protected attributes.

**Tech stack.** Python (pandas, scikit-learn, optbinning or your own binning), a public credit dataset (for example the German credit or Home Credit dataset), Matplotlib

**Step-by-step**

1. Explore the data and define "bad" (for example 90+ days past due).
2. Bin variables and compute WoE and IV.
3. Select variables and fit logistic regression on WoE values.
4. Scale to points (for example 600 points at 50:1 odds, 20 points to double the odds).
5. Validate with Gini, KS and PSI on an out-of-time sample.
6. Set cut-offs with an approval and bad-rate table.
7. Write the model document and business case.

**Deliverables.** Notebook, scorecard table, validation report, model document and business case.

**Stretch goals.** Compare with a gradient-boosting model and discuss explainability.

### T5-31 SKU-store demand forecasting with machine learning

*FMCG · demand planning · Phase 2 · Analyst lane · Python analytics · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A beverage company must forecast weekly demand for 200 products across 500 outlets to plan production and distribution. Classical models per series are slow and weak for sparse series. Build a global machine-learning forecast with promotions, holidays and weather as features, and compare it with classical baselines.

**Business value.** Better forecasts mean fewer stock-outs and less excess stock. Measure: weighted MAPE and bias against seasonal-naive and exponential-smoothing baselines on a time-based hold-out, by product segment.

**Implementation guidelines**

- Use time-based validation with several cut-off dates.
- Build lag and rolling features carefully to avoid leaking future data.
- Report accuracy by segment (fast movers, slow movers, new items).
- Translate accuracy into stock implications.

**Tech stack.** Python, pandas, LightGBM, statsmodels, a public multi-series dataset (for example the M5 Walmart dataset, sampled) or synthetic data

**Step-by-step**

1. Prepare the data and calendar, promotion and holiday features.
2. Build seasonal-naive and exponential-smoothing baselines.
3. Build lag and rolling features without leakage.
4. Train the global LightGBM model with rolling-origin validation.
5. Compare accuracy and bias by segment.
6. Estimate the effect on safety stock.
7. Present the business case to a "supply chain head".

**Deliverables.** Notebook, accuracy comparison, stock impact estimate and business case.

**Stretch goals.** Add prediction intervals with quantile regression.

### T5-32 Change data capture pipeline with Debezium and Kafka

*E-commerce · data engineering · Phase 2 · Engineer lane · Spark and PySpark · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce company's analytics refreshes once a night from full database dumps, which take hours and load the production database. Replace it with change data capture: stream row-level changes from PostgreSQL with Debezium into Kafka and merge them into Delta tables within minutes.

**Business value.** Near-real-time analytics with much less load on production. Measure: end-to-end latency from database change to Delta table, correctness against the source after inserts, updates and deletes, and load on the source database compared with full dumps.

**Implementation guidelines**

- Handle inserts, updates and deletes, including the order of changes per key.
- Use Delta MERGE with deduplication by the latest change.
- Checkpoint streams so restarts do not lose or repeat changes.
- Verify correctness by comparing the target with the source.

**Tech stack.** PostgreSQL (logical replication), Debezium, Kafka (Docker), Spark Structured Streaming, Delta Lake (MERGE), Docker Compose

**Step-by-step**

1. Run PostgreSQL, Kafka and Debezium with Docker Compose.
2. Configure the Debezium connector for the orders tables.
3. Read change events with Structured Streaming.
4. Merge changes into Delta tables, handling deletes.
5. Generate a workload of inserts, updates and deletes.
6. Verify the target matches the source and measure latency.
7. Write the business case.

**Deliverables.** Repository, compose file, correctness and latency results, and business case.

**Stretch goals.** Handle a schema change in the source table without stopping the pipeline.

### T5-33 Predictive maintenance pipeline for factory sensors

*Manufacturing · Industry 4.0 · Phase 2 · Engineer lane · Cloud for data pipelines · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A plant's machines fail without warning and each breakdown stops a production line. Build a pipeline that ingests sensor readings (vibration, temperature, current) from simulated machines through Azure Event Hubs, computes rolling features in Spark, flags anomalies and serves a maintenance dashboard.

**Business value.** Fewer unplanned breakdowns through early warnings. Measure on simulated data with planted failures: failures flagged in advance and how far in advance, false alerts per week, and end-to-end latency.

**Implementation guidelines**

- Simulate realistic sensors with noise and gradual degradation before failures.
- Compute rolling features over event-time windows with watermarks.
- Start with simple statistical thresholds, then compare with an isolation forest.
- Set a budget alert and delete resources after the review.

**Tech stack.** Python simulator, Azure Event Hubs (Kafka endpoint), Spark Structured Streaming (Databricks), Delta Lake, Power BI or Grafana

**Step-by-step**

1. Build the simulator for 50 machines with planted degradation.
2. Stream readings to Event Hubs.
3. Process with Structured Streaming into bronze and silver Delta tables.
4. Compute rolling features and anomaly flags.
5. Build the maintenance dashboard.
6. Measure lead time, false alerts and latency.
7. Write the business case.

**Deliverables.** Repository, simulator, dashboards, results and business case.

**Stretch goals.** Add a remaining-useful-life estimate per machine.

### T5-34 Data governance with Unity Catalog

*BFSI · data governance · Phase 2 · Engineer lane · Databricks with a cloud data lake · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's data lake has grown without control: anyone can read customer data, nobody knows where a report's numbers come from, and auditors are asking. Put governance in place with Unity Catalog: catalogs and schemas by domain, role-based access, column masking for personal data, row filters, lineage and an access audit.

**Business value.** Audit-ready data access and faster answers to "where does this number come from". Measure: personal columns masked for unauthorised roles (tested), lineage coverage for key reports, and time to answer an auditor's access question.

**Implementation guidelines**

- Design the catalog structure by domain and environment.
- Grant access to groups, never to individuals.
- Tag personal data and apply masks by tag.
- Test access as each role.

**Tech stack.** Azure Databricks with Unity Catalog, Delta Lake, SQL (GRANT, column masks, row filters), system tables for audit

**Step-by-step**

1. Design catalogs, schemas and groups.
2. Load customer, account and transaction tables.
3. Tag personal columns and apply column masks.
4. Apply row filters (for example branch managers see only their branch).
5. Build a report and check its lineage.
6. Query the audit system tables to answer sample auditor questions.
7. Write the business case.

**Deliverables.** Governance design, configuration scripts, access tests, lineage screenshots and business case.

**Stretch goals.** Add data-quality expectations to the governed tables.

### T5-35 Spark performance tuning on telecom call records

*Telecom · big data · Phase 2 · Engineer lane · Spark and PySpark · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A telecom operator's daily job that joins billions of call detail records with subscriber and tower data misses its time window. Take a scaled-down version of the job, find the bottlenecks in the Spark UI (skew, shuffles, spills, small files) and tune it, recording the effect of each change.

**Business value.** The job finishes inside its window at lower compute cost. Measure: run time, shuffle size and cluster cost per run, before and after each change.

**Implementation guidelines**

- Read the Spark UI before changing anything.
- Tackle skew with salting or adaptive query execution, and small tables with broadcast joins.
- Change one setting at a time and record its effect.
- Keep results identical; check with row counts and checksums.

**Tech stack.** PySpark (Databricks or local), Spark UI, a synthetic call-record generator with skew (a few towers with heavy traffic)

**Step-by-step**

1. Generate skewed call records and dimension tables.
2. Run the baseline job and record the metrics.
3. Find the bottleneck stages in the Spark UI.
4. Apply broadcast joins, adaptive query execution and skew handling.
5. Tune shuffle partitions, caching and file output sizes.
6. Verify results match after each change.
7. Present the change table and business case.

**Deliverables.** Notebooks, change table, Spark UI evidence and business case.

**Stretch goals.** Rewrite the job with Spark SQL and compare plans.

### T5-36 Feature pipeline and MLOps for churn prediction

*Telecom · MLOps · Phase 2 · Engineer lane · Airflow and dbt · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A data science team's churn model was built in a notebook and has never been refreshed, so its predictions have drifted. Build the engineering around it: a feature pipeline with point-in-time correct features, model training and registration with MLflow, batch scoring on a schedule and drift monitoring.

**Business value.** Predictions that stay accurate and arrive on time for the retention team. Measure: pipeline reliability over repeated runs, model performance over time windows, and drift detected when it is planted in the data.

**Implementation guidelines**

- Compute features as of each prediction date to avoid leakage.
- Track every training run and register models with stages.
- Score in batch on a schedule and write results with the model version.
- Monitor data and prediction drift and alert on thresholds.

**Tech stack.** Python, Spark or pandas, Delta Lake, MLflow (tracking and model registry), Airflow or Databricks Workflows, Evidently (drift reports)

**Step-by-step**

1. Build the feature pipeline from usage, billing and complaints data.
2. Create point-in-time training sets.
3. Train and register the model with MLflow.
4. Build scheduled batch scoring.
5. Add drift reports and alerts.
6. Plant drift in the data and show it detected and the model retrained.
7. Write the business case.

**Deliverables.** Repository, pipeline runs, MLflow screenshots, drift reports and business case.

**Stretch goals.** Add a champion-challenger comparison before promoting a new model.

### T5-37 Customer 360 and retention strategy for a bank

*BFSI · retail banking · Capstone · Analyst lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A private bank's product teams each see only their own product, so a customer with a home loan, a card and a falling savings balance gets three unrelated sales calls. Build a customer 360 view from synthetic data, find customers at risk of leaving, size the value at risk and design a retention strategy with a test plan.

**Business value.** Retain high-value customers and cut wasted outreach. Measure: value at risk identified, model lift in the top decile, and projected retention gain with stated assumptions.

**Implementation guidelines**

- Build a single customer view with consistent identifiers across products.
- Define attrition clearly (for example balance falling by 80% or account closure).
- Prioritise customers by value at risk, not just probability.
- Design the retention test before claiming results.

**Tech stack.** SQL, Python (pandas, scikit-learn), Power BI, PowerPoint, a synthetic multi-product banking dataset

**Step-by-step**

1. Run discovery with the trainer as head of retail banking.
2. Build the customer 360 data model and dashboard.
3. Analyse attrition patterns and early signals.
4. Build and validate an attrition-risk model.
5. Size value at risk by segment.
6. Design retention actions and an A/B test plan.
7. Present to a panel with the business case.

**Deliverables.** Dashboard, model, analysis, strategy deck and presentation.

**Stretch goals.** Add next-best-product recommendations.

### T5-38 Category management and assortment optimisation

*Retail · category management · Capstone · Analyst lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A supermarket chain stocks too many slow-selling variants in some categories and runs out of best-sellers in others, with limited shelf space. Analyse category performance, find products that could be removed with little lost sales, and recommend an assortment and shelf-space plan by store cluster.

**Business value.** Higher sales per shelf metre and fewer stock-outs. Measure: projected sales and margin per shelf metre after the change, sales at risk from delisting (with demand transfer), and stock-out reduction for best-sellers.

**Implementation guidelines**

- Estimate demand transfer: when a product is removed, some buyers switch to similar products.
- Cluster stores by customer profile and sales mix.
- Balance sales, margin, customer loyalty to products and supplier terms.
- Present recommendations with clear trade-offs.

**Tech stack.** SQL, Python, Power BI, a synthetic transaction dataset with store attributes and product hierarchy

**Step-by-step**

1. Run discovery with the trainer as category manager.
2. Analyse category performance and product rankings.
3. Estimate demand transfer from basket and substitution patterns.
4. Cluster stores.
5. Recommend delistings, additions and shelf space by cluster.
6. Project the results with stated assumptions.
7. Present to a panel with the business case.

**Deliverables.** Analysis, recommendations, projections, dashboard and presentation.

**Stretch goals.** Design a pilot in a few stores to test the plan.

### T5-39 Lakehouse migration from an on-premises warehouse

*Manufacturing · data modernisation · Capstone · Engineer lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A manufacturer's reporting runs on an ageing on-premises SQL Server warehouse with nightly SSIS jobs that often fail. Plan and execute a migration of a representative slice to an Azure lakehouse: inventory the existing objects, migrate the data and transformations, run both in parallel, reconcile results and cut over.

**Business value.** More reliable, scalable reporting at a known running cost. Measure: reconciliation results between old and new (target: exact match), job reliability, run time and the estimated monthly cost.

**Implementation guidelines**

- Inventory and prioritise before migrating anything.
- Run old and new in parallel and reconcile automatically.
- Keep infrastructure and jobs in source control.
- Plan the cut-over and rollback.

**Tech stack.** SQL Server (Docker) as the source, Azure Data Lake Storage Gen2, Azure Databricks or Synapse, Delta Lake, dbt (optional), Azure Data Factory or Databricks Workflows, Power BI

**Step-by-step**

1. Build a source warehouse with representative tables and stored procedures.
2. Inventory objects, dependencies and reports.
3. Design the target lakehouse layers.
4. Migrate data loads and transformations.
5. Run in parallel and reconcile daily outputs.
6. Rewire a report to the new platform.
7. Present the cut-over plan, results and business case.

**Deliverables.** Repository, inventory, reconciliation reports, cost estimate and presentation.

**Stretch goals.** Add automated regression tests for every migrated transformation.

### T5-40 Real-time operations analytics for a delivery platform

*Food delivery · operations · Capstone · Engineer lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A food-delivery platform's city operations team needs to see, minute by minute, where orders are piling up, which restaurants are slow and where riders are short, so it can act during the dinner peak. Build a streaming analytics platform with live metrics, alerts and a historical store for analysis.

**Business value.** Faster operational decisions during peaks, fewer late deliveries. Measure in a simulated dinner peak: metric latency, alerts raised before late-delivery spikes, and the late-delivery rate with and without simulated interventions.

**Implementation guidelines**

- Design the event model (order placed, accepted, prepared, picked up, delivered; rider location).
- Compute live metrics in short windows with watermarks.
- Serve current metrics from a fast store; keep history in Delta.
- Make alerts actionable (zone, restaurant, suggested action).

**Tech stack.** Python event simulator, Azure Event Hubs, Spark Structured Streaming (Databricks), Delta Lake, a low-latency serving store (Azure SQL or Redis), Power BI or Grafana

**Step-by-step**

1. Run discovery with the trainer as city operations head.
2. Build the simulator with a dinner peak and planted problems.
3. Build the streaming pipeline and live metrics.
4. Build alerts and the operations dashboard.
5. Store history and build a post-peak analysis.
6. Run the simulation, measure and test interventions.
7. Present the platform and business case.

**Deliverables.** Repository, simulator, dashboards, results and presentation.

**Stretch goals.** Add a demand forecast for the next 30 minutes by zone.

## T6 Enterprise Platforms & Solutions Consulting

Cloud: None (platforms are hosted SaaS).

> Project 21 suits both lanes. Salesforce developer lane: 22–24, 28–32 and capstones 37–38. ServiceNow lane: 25–27, 33–36 and capstones 39–40. Free Salesforce Developer Edition orgs and ServiceNow personal developer instances are enough; where a licensed product is not available in them, the project builds a simpler custom version.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T6-21 | Fit-gap analysis and solution blueprint for a platform rollout | Consulting · pre-sales | Intermediate | 18–22 h |
| T6-22 | B2B sales pipeline with forecasting and territories | Manufacturing · B2B sales | Intermediate | 18–22 h |
| T6-23 | Dealer portal on Experience Cloud | Automotive · dealer network | Intermediate | 18–22 h |
| T6-24 | Data migration into Salesforce with quality controls | Insurance · data migration | Intermediate | 18–22 h |
| T6-25 | Change management with risk assessment and CAB approval | BFSI · IT operations | Intermediate | 18–22 h |
| T6-26 | CMDB with service mapping and impact analysis | Enterprise IT · configuration management | Intermediate | 18–22 h |
| T6-27 | HR case management as a scoped application | HR shared services | Intermediate | 18–22 h |
| T6-28 | Loan origination with Flow Orchestration | BFSI · lending | Advanced | 30–40 h |
| T6-29 | Event-driven integration with Platform Events and Change Data Capture | Retail · order management integration | Advanced | 25–35 h |
| T6-30 | Configure-price-quote for configurable equipment | Manufacturing · sales operations | Advanced | 30–40 h |
| T6-31 | Salesforce DevOps pipeline with scratch orgs and quality gates | Any industry · Salesforce delivery | Advanced | 25–35 h |
| T6-32 | Large-data-volume performance in Salesforce | Telecom · customer service | Advanced | 25–35 h |
| T6-33 | Customer complaints management with regulatory timelines | BFSI · customer grievance redressal | Advanced | 30–40 h |
| T6-34 | Event management and alert noise reduction | IT operations · monitoring | Advanced | 25–35 h |
| T6-35 | ServiceNow quality pipeline with ATF and instance scans | Any industry · platform governance | Advanced | 25–35 h |
| T6-36 | Software asset and licence compliance | Enterprise IT · asset management | Advanced | 25–35 h |
| T6-37 | Field service and warranty management on Salesforce | Consumer durables · after-sales service | Capstone | 60–80 h |
| T6-38 | Student lifecycle CRM from enquiry to alumni | Higher education · student engagement | Capstone | 60–80 h |
| T6-39 | IT service management rollout for a mid-size company | Enterprise IT · ITSM implementation | Capstone | 60–80 h |
| T6-40 | Third-party vendor risk assessment application | BFSI · governance, risk and compliance | Capstone | 60–80 h |

### T6-21 Fit-gap analysis and solution blueprint for a platform rollout

*Consulting · pre-sales · Phase 2 · Consulting and solutioning · Intermediate · 18–22 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A mid-size insurer wants to replace its home-grown service-desk and customer-complaints tools with an enterprise platform, and has asked for a fit-gap analysis and solution blueprint. Gather requirements, test the key ones in a developer org or instance, classify each as standard, configuration, customisation or gap, and recommend an approach with effort and risks.

**Business value.** A client decides on facts, and the project starts with a realistic scope and budget. Measure: requirements classified, key requirements proved in a demo, and an effort estimate with stated assumptions.

**Implementation guidelines**

- Write requirements so they can be tested, with acceptance criteria.
- Prefer standard features; justify every customisation.
- Prove the riskiest requirements hands-on instead of assuming.
- State assumptions behind every estimate; do not invent licence prices.

**Tech stack.** Salesforce Developer Edition org and/or ServiceNow personal developer instance, a requirements spreadsheet, draw.io, slide software

**Step-by-step**

1. Run requirement workshops with the trainer as the client.
2. Write 40 requirements with priorities and acceptance criteria.
3. Classify each as standard, configuration, customisation or gap.
4. Build proof-of-concept demos for the 5 riskiest requirements.
5. Draw the target architecture and integration points.
6. Estimate effort and phases, and list risks with mitigations.
7. Present the blueprint to the client panel.

**Deliverables.** Requirements and fit-gap sheet, proof-of-concept demos, blueprint document and presentation.

**Stretch goals.** Add a data-migration approach for the legacy tools.

### T6-22 B2B sales pipeline with forecasting and territories

*Manufacturing · B2B sales · Phase 2 · Salesforce developer lane · Salesforce administration and declarative build · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An industrial-equipment maker's sales heads cannot trust the quarterly forecast because each region tracks deals differently. Configure Salesforce for consistent B2B selling: opportunity stages with entry criteria, products and price books, territory-based access, collaborative forecasting and a pipeline-health dashboard.

**Business value.** A forecast management can rely on, and fewer surprises at quarter end. Measure in a demo dataset: share of opportunities with complete required fields at each stage, forecast versus actual on a simulated quarter, and stale deals flagged.

**Implementation guidelines**

- Define stage entry criteria and enforce them with validation rules or guided paths.
- Use price books per region and currency where needed.
- Flag stale opportunities (no activity in 30 days) automatically.
- Build dashboards around decisions, not vanity numbers.

**Tech stack.** Salesforce Developer Edition (opportunities, products and price books, Collaborative Forecasts, Enterprise Territory Management where available), Flow, validation rules, reports and dashboards

**Step-by-step**

1. Run discovery with the trainer as sales head.
2. Configure stages, sales processes and paths with guidance.
3. Set up products, price books and discount approvals.
4. Configure territories (or role-based access if territories are not enabled).
5. Enable forecasting by territory or role.
6. Build automation for stale deals and pipeline-health dashboards.
7. Load a simulated quarter, measure and write the business case.

**Deliverables.** Configuration documentation, dashboards, simulation results and business case.

**Stretch goals.** Add opportunity scoring from a simple formula of deal attributes.

### T6-23 Dealer portal on Experience Cloud

*Automotive · dealer network · Phase 2 · Salesforce developer lane · Salesforce development: Apex and LWC · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A two-wheeler manufacturer's 200 dealers order spare parts and raise warranty claims by email and phone, and the head office keeps re-typing them. Build a dealer portal on Experience Cloud where dealers place parts orders, submit warranty claims with photos and see status, with each dealer seeing only its own records.

**Business value.** Less manual re-entry at head office and faster responses to dealers. Measure: processing steps removed per order or claim, and claim turnaround in a simulated month.

**Implementation guidelines**

- Design the external sharing model first and test it with two dealer users.
- Build forms as LWCs with validation and file upload.
- Route warranty claims through an approval process.
- Keep the portal simple and mobile-friendly.

**Tech stack.** Salesforce Developer Edition, Experience Cloud (a customer or partner site as the edition allows), Lightning Web Components, Apex, sharing sets or sharing rules, Flow

**Step-by-step**

1. Model dealers, parts, orders and warranty claims.
2. Create the Experience Cloud site and dealer users.
3. Configure sharing so each dealer sees only its own records.
4. Build the order and claim LWCs.
5. Build claim approval and status notifications.
6. Test as two dealers and an internal user.
7. Write the business case.

**Deliverables.** Site, components, sharing test results and business case.

**Stretch goals.** Add a parts catalogue with stock availability from an external API.

### T6-24 Data migration into Salesforce with quality controls

*Insurance · data migration · Phase 2 · Salesforce developer lane · Integrations and APIs · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An insurer is moving 50,000 customers, policies and claims from a legacy system into Salesforce. Legacy data has duplicates, missing fields and inconsistent formats. Plan and run the migration with cleansing, deduplication, external ids for upserts, load order, error handling and reconciliation.

**Business value.** A clean start on the new system without lost or duplicated records. Measure: records loaded versus expected, duplicates removed, error rate per load, and reconciliation results.

**Implementation guidelines**

- Map every source field to a target field, with transformation rules.
- Load in dependency order (accounts, contacts, policies, claims) using external ids.
- Turn off or bypass automation during loads where appropriate, and turn it back on.
- Reconcile counts and key totals after each load.

**Tech stack.** Salesforce Developer Edition, Data Loader or Salesforce CLI (data import bulk), Python (pandas) for cleansing, external id fields, a synthetic legacy extract

**Step-by-step**

1. Profile the legacy extract and list quality issues.
2. Write the mapping and transformation rules.
3. Cleanse and deduplicate with Python.
4. Do a trial load of 5% and fix errors.
5. Run the full load with the Bulk API.
6. Reconcile counts and totals, and resolve errors.
7. Write the runbook and business case.

**Deliverables.** Mapping document, cleansing scripts, load logs, reconciliation report and business case.

**Stretch goals.** Add a delta load for records changed after the main load.

### T6-25 Change management with risk assessment and CAB approval

*BFSI · IT operations · Phase 2 · ServiceNow lane · ServiceNow administration and development · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's IT changes are approved by a weekly meeting that reviews every change in the same way, so routine changes wait and risky ones get little attention. Configure change management with standard, normal and emergency changes, an automatic risk score, conflict detection and approval by the change advisory board (CAB) only where the risk calls for it.

**Business value.** Routine changes move faster and risky changes get proper review, with fewer change-related incidents. Measure in a simulated month: approval lead time by change type, conflicts detected, and the share of changes needing CAB review.

**Implementation guidelines**

- Define change types and which approvals each needs.
- Calculate risk from the services affected, timing and change history.
- Detect conflicts with blackout windows and other changes on the same items.
- Keep standard changes in a catalogue of pre-approved templates.

**Tech stack.** ServiceNow Change Management, change models, risk assessment, Flow Designer, CAB Workbench (if available), reports

**Step-by-step**

1. Run discovery with the trainer as head of IT operations.
2. Configure change types and states.
3. Build the risk assessment and approval rules.
4. Create standard change templates.
5. Configure conflict detection and blackout windows.
6. Build reports on lead time and change success.
7. Simulate a month of changes, measure and write the business case.

**Deliverables.** Update set, configuration document, simulation results and business case.

**Stretch goals.** Link failed changes to the incidents they caused and report it.

### T6-26 CMDB with service mapping and impact analysis

*Enterprise IT · configuration management · Phase 2 · ServiceNow lane · ServiceNow administration and development · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** When a database server fails, a company's IT team cannot tell which business services are affected, so the wrong people are woken up. Build a configuration management database (CMDB) for a sample estate: configuration item classes, relationships from servers to applications to business services, data loaded and reconciled, and impact shown on incidents.

**Business value.** Faster diagnosis and the right people informed during outages. Measure: CIs with complete relationships, time to identify affected services for test incidents, and duplicate CIs after reconciliation.

**Implementation guidelines**

- Model only what supports decisions; do not load everything.
- Use identification rules so imports do not create duplicates.
- Keep relationships from infrastructure up to business services.
- Assign an owner to every business service.

**Tech stack.** ServiceNow CMDB, CI classes, relationships, Import Sets and Transform Maps, Identification and Reconciliation Engine, dependency views

**Step-by-step**

1. Define the scope: business services, applications, servers and databases.
2. Prepare import files for a sample estate of 300 CIs.
3. Load them with import sets and identification rules.
4. Create relationships and check them in dependency views.
5. Show affected services on incidents.
6. Build CMDB health reports (completeness, duplicates, staleness).
7. Test with outage scenarios and write the business case.

**Deliverables.** Update set, import files, health reports, test results and business case.

**Stretch goals.** Add a scheduled import that updates CIs from a mock discovery feed.

### T6-27 HR case management as a scoped application

*HR shared services · Phase 2 · ServiceNow lane · ServiceNow administration and development · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's HR team answers payroll, leave-policy and document requests from a shared mailbox, and employees chase replies. Build an HR case management scoped application with request types, confidential handling, assignment by topic, SLAs, knowledge articles and an employee portal.

**Business value.** Faster answers for employees and less HR time spent on repeat questions. Measure in a simulated month: case resolution time, cases answered by knowledge articles, and SLA breaches.

**Implementation guidelines**

- Build in a scoped application with its own roles.
- Restrict confidential case types (for example grievances) to named HR staff with ACLs.
- Suggest knowledge articles before a case is raised.
- Test access as employees and HR staff.

**Tech stack.** ServiceNow App Engine Studio or Studio, scoped tables, ACLs, Flow Designer, SLAs, Knowledge Management, Service Portal

**Step-by-step**

1. Run discovery with the trainer as HR head.
2. Design case types, fields and confidentiality rules.
3. Build the tables, forms and ACLs in a scoped app.
4. Build assignment flows and SLAs.
5. Build the portal with knowledge suggestions.
6. Test access rules thoroughly.
7. Simulate a month, measure and write the business case.

**Deliverables.** Scoped application, access test results, simulation and business case.

**Stretch goals.** Add employee document generation (for example an employment letter) from a template.

### T6-28 Loan origination with Flow Orchestration

*BFSI · lending · Phase 2 · Salesforce developer lane · Salesforce development: Apex and LWC · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A housing-finance company's loan applications pass through sales, credit, legal, technical valuation and operations, and nobody can see where a file is stuck. Build loan origination in Salesforce with Flow Orchestration (or a custom stage engine), parallel work items, document checklists, credit rules in Apex, turnaround-time tracking and an escalation path.

**Business value.** Shorter loan turnaround and fewer lost applications. Measure in a simulated batch: average turnaround, time spent waiting at each stage, and files escalated before their deadline.

**Implementation guidelines**

- Model the process as stages with parallel steps and clear owners.
- Keep credit rules in Apex with tests, and policy values in Custom Metadata.
- Track the time each file spends in each stage.
- Show every user only the work that is theirs.

**Tech stack.** Salesforce Developer Edition, Flow Orchestration (where available) or record-triggered flows with a stage object, Apex, LWC, approval processes, reports

**Step-by-step**

1. Map the loan process with the trainer as operations head.
2. Model applications, applicants, documents, valuations and decisions.
3. Build the orchestration with parallel steps for legal and technical checks.
4. Implement credit rules in Apex with Custom Metadata.
5. Build an LWC timeline showing stage, owner and time spent.
6. Add escalations for files at risk.
7. Simulate 200 applications, measure and write the business case.

**Deliverables.** Metadata in a Salesforce DX project, tests, simulation results and business case.

**Stretch goals.** Add a customer-facing status page on Experience Cloud.

### T6-29 Event-driven integration with Platform Events and Change Data Capture

*Retail · order management integration · Phase 2 · Salesforce developer lane · Integrations and APIs · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retailer's Salesforce and its order system disagree about customer and order data because they sync by nightly batch. Build near-real-time integration: Change Data Capture streams customer changes out of Salesforce to a Node.js or Java subscriber, and the order system publishes order events into Salesforce as Platform Events, handled reliably.

**Business value.** Both systems agree within seconds, and service agents see current orders. Measure: end-to-end latency, events lost or duplicated in a failure test (target 0), and records out of sync after a day of simulated traffic.

**Implementation guidelines**

- Use replay ids so a subscriber that restarts picks up where it left off.
- Make event handlers idempotent.
- Handle errors in platform-event triggers with retries and an error log.
- Respect event allocation limits.

**Tech stack.** Salesforce Change Data Capture, Platform Events, the Pub/Sub API (gRPC) or CometD, Apex triggers on platform events, Node.js or Java subscriber, a mock order system

**Step-by-step**

1. Enable Change Data Capture for contacts and accounts.
2. Build the external subscriber with replay-id storage.
3. Define the order Platform Event and publish from the mock order system.
4. Build the Apex trigger that upserts orders idempotently.
5. Run a day of simulated traffic with subscriber restarts.
6. Measure latency and check consistency.
7. Write the business case.

**Deliverables.** Repository (Salesforce DX and subscriber), test results and business case.

**Stretch goals.** Add a reconciliation job that detects and repairs drift.

### T6-30 Configure-price-quote for configurable equipment

*Manufacturing · sales operations · Phase 2 · Salesforce developer lane · Salesforce development: Apex and LWC · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An HVAC equipment maker's sales engineers build quotes in spreadsheets; invalid configurations reach the factory and discounts are inconsistent. Build a configure-price-quote tool in Salesforce: guided configuration with compatibility rules, pricing with volume tiers and discount approvals, and PDF quotes.

**Business value.** No invalid configurations reaching the factory, consistent pricing and faster quotes. Measure: invalid configurations blocked in tests, quote creation time, and discounts outside policy caught.

**Implementation guidelines**

- Express compatibility and pricing rules as data in Custom Metadata.
- Validate configurations on the server, not only in the UI.
- Route discounts above thresholds to the right approver.
- Version price lists with effective dates.

**Tech stack.** Salesforce Developer Edition, Apex (rule engine), LWC (configurator), Custom Metadata for rules, approval processes, Visualforce or a PDF service for quote documents

**Step-by-step**

1. Model products, options, rules, price tiers and quotes.
2. Build the rule engine in Apex with tests.
3. Build the guided configurator LWC.
4. Implement pricing with tiers and discounts.
5. Add approvals for discounts above policy.
6. Generate PDF quotes.
7. Test 50 configurations, measure and write the business case.

**Deliverables.** Salesforce DX project, rule tests, demo and business case.

**Stretch goals.** Add a margin calculation visible only to sales managers.

### T6-31 Salesforce DevOps pipeline with scratch orgs and quality gates

*Any industry · Salesforce delivery · Phase 2 · Salesforce developer lane · Salesforce development: Apex and LWC · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A Salesforce team makes changes directly in production and copies them between orgs by hand, so releases break things. Set up source-driven development: a Salesforce DX project in Git, scratch orgs or sandboxes for each feature, static analysis, automatic Apex tests and validation deployments in GitHub Actions.

**Business value.** Fewer broken releases and faster, repeatable deployments. Measure: deployment success rate in demo releases, defects caught by the pipeline, and deployment time compared with manual change sets.

**Implementation guidelines**

- Keep all metadata in source control and treat orgs as disposable.
- Run static analysis and all tests on every pull request.
- Use validation-only deployments before real deployments.
- Store authentication securely (JWT flow with a connected app and a secret in GitHub).

**Tech stack.** Salesforce CLI, Salesforce DX, a Dev Hub (Developer Edition), GitHub Actions, PMD (Apex rules) or Salesforce Code Analyzer, Jest for LWC

**Step-by-step**

1. Convert an existing org's metadata into a Salesforce DX project.
2. Set up the Dev Hub and scratch-org definitions.
3. Write the pull-request workflow: create scratch org, deploy, test, analyse.
4. Add the deployment workflow with validation and quick deploy.
5. Plant a failing test and a code-quality issue and show them blocked.
6. Compare times with manual change sets.
7. Write the business case.

**Deliverables.** Repository, workflows, pipeline runs and business case.

**Stretch goals.** Add unlocked packages for a modular structure.

### T6-32 Large-data-volume performance in Salesforce

*Telecom · customer service · Phase 2 · Salesforce developer lane · Salesforce development: Apex and LWC · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A telecom operator's Salesforce org holds millions of service records, and agents' pages and reports have become slow, with some Apex jobs hitting governor limits. Load a large dataset into a developer org (within its storage limit, scaled down), find the slow queries and processes, and fix them with selective queries, indexing strategy, asynchronous processing and archiving.

**Business value.** Faster agent screens and jobs that complete reliably as data grows. Measure: query and page times, governor-limit failures, and batch-job completion before and after.

**Implementation guidelines**

- Make queries selective: filter on indexed fields and avoid leading wildcards.
- Move heavy processing to asynchronous Apex.
- Avoid data skew (too many child records under one parent or owner).
- Archive old records with a clear policy.

**Tech stack.** Salesforce Developer Edition, Query Plan tool, Apex (Batch, Queueable), Bulk API, debug logs, Big Objects (overview)

**Step-by-step**

1. Load the largest dataset the org's storage allows, with realistic skew.
2. Find slow queries with the Query Plan tool and debug logs.
3. Rewrite non-selective queries and request custom indexes conceptually (external ids, filters).
4. Refactor a synchronous process into Batch and Queueable Apex.
5. Fix ownership and parent skew.
6. Design archiving and test it.
7. Measure before and after and write the business case.

**Deliverables.** Analysis, code changes, measurements and business case.

**Stretch goals.** Prototype archiving to a Big Object.

### T6-33 Customer complaints management with regulatory timelines

*BFSI · customer grievance redressal · Phase 2 · ServiceNow lane · ServiceNow administration and development · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Under the RBI Integrated Ombudsman Scheme, a bank customer can escalate to the Ombudsman if a complaint is not resolved within 30 days. A bank wants every complaint logged from every channel, classified, resolved inside internal targets, escalated in time and reported. Build this as a scoped ServiceNow application.

**Business value.** Fewer complaints escalated to the Ombudsman and complete reporting for the regulator. Measure in a simulated quarter: complaints resolved within internal targets, complaints reaching day 30 unresolved, and reporting effort.

**Implementation guidelines**

- Capture complaints from email, portal and API into one record type.
- Classify by category and set internal SLAs well inside the 30-day limit.
- Escalate through levels automatically and record every action.
- Produce regulator-style reports by category and turnaround.

**Tech stack.** ServiceNow scoped application, Flow Designer, SLAs, inbound email actions, a Scripted REST API for other channels, Service Portal, reports and dashboards

**Step-by-step**

1. Run discovery with the trainer as head of customer service.
2. Build the complaint model, categories and channels.
3. Build intake from email, portal and API.
4. Build assignment, SLAs and escalation flows.
5. Build root-cause tagging and reports.
6. Simulate a quarter of complaints, measure and adjust.
7. Write the business case.

**Deliverables.** Scoped application, simulation results, reports and business case.

**Stretch goals.** Add sentiment tagging of complaint text with an AI service.

### T6-34 Event management and alert noise reduction

*IT operations · monitoring · Phase 2 · ServiceNow lane · Integrations and APIs · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's monitoring tools send thousands of alerts a day, mostly duplicates and symptoms of the same problem, and the operations team creates incidents by hand. Build event handling in ServiceNow: receive events through an API, deduplicate and correlate them using CMDB relationships, and create one incident per real problem.

**Business value.** Less alert fatigue and faster response to real problems. Measure in a replayed alert stream: events per incident (compression), incidents created for planted real problems, and problems missed.

**Implementation guidelines**

- Deduplicate by a message key (source, node, metric).
- Correlate alerts that share an upstream CI within a time window.
- Create incidents only when correlated events cross a severity threshold.
- Keep the raw events for analysis.

**Tech stack.** ServiceNow Scripted REST API, scoped tables, business rules or Flow Designer, script includes, the CMDB from project 26 (or a sample one), a Python alert generator

**Step-by-step**

1. Build the event table and the intake API.
2. Build the alert generator with storms and planted real problems.
3. Implement deduplication and counting.
4. Implement correlation through CMDB relationships and time windows.
5. Implement incident creation and auto-close when alerts clear.
6. Replay the stream and measure compression and misses.
7. Write the business case.

**Deliverables.** Scoped application or update set, generator, results and business case.

**Stretch goals.** Add a maintenance-window rule that suppresses alerts during planned changes.

### T6-35 ServiceNow quality pipeline with ATF and instance scans

*Any industry · platform governance · Phase 2 · ServiceNow lane · ServiceNow administration and development · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's ServiceNow upgrades and releases keep breaking customisations because nothing is tested automatically. Set up a quality process: an Automated Test Framework (ATF) regression suite for key processes, instance scan checks for bad practices, update-set rules and a release checklist.

**Business value.** Safer releases and upgrades with less manual testing. Measure: processes covered by ATF, defects caught by ATF and instance scan in a planted-defect exercise, and regression time manually versus automated.

**Implementation guidelines**

- Cover the most critical processes end to end first.
- Make tests independent and self-contained with their own data.
- Write instance scan checks for your team's rules (for example no hard-coded sys_ids).
- Run the suite before every release.

**Tech stack.** ServiceNow Automated Test Framework, Instance Scan, update sets or application repository, the ServiceNow CI/CD REST API (optional) with GitHub Actions

**Step-by-step**

1. List the critical processes (incident, request, change, a custom app).
2. Build ATF tests and suites with test data.
3. Configure instance scan checks and run a scan.
4. Plant defects in a copy of the configuration and measure detection.
5. Write the release checklist and update-set rules.
6. Optionally trigger ATF runs from GitHub Actions.
7. Write the business case.

**Deliverables.** ATF suites, scan results, release checklist and business case.

**Stretch goals.** Add performance checks for slow business rules.

### T6-36 Software asset and licence compliance

*Enterprise IT · asset management · Phase 2 · ServiceNow lane · ServiceNow administration and development · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company pays for software licences nobody uses and risks penalties in vendor audits for others it is under-licensed for. Build a software asset management application: entitlements, installations from a discovery feed, normalisation of software names, a compliance position per product and reclamation of unused licences.

**Business value.** Lower licence spend and readiness for vendor audits. Measure on sample data: products with a known compliance position, unused licences identified for reclamation, and audit-report preparation time.

**Implementation guidelines**

- Normalise software names and versions before counting.
- Compare entitlements with installations by licence metric (per user, per device).
- Reclaim licences through an approval flow with the user's manager.
- Never delete installation data; keep history.

**Tech stack.** ServiceNow scoped application, Import Sets and Transform Maps, scheduled jobs, Flow Designer, reports and dashboards, a synthetic installation feed

**Step-by-step**

1. Design entitlement, installation and product tables.
2. Load a synthetic installation feed with messy names.
3. Build normalisation rules.
4. Calculate compliance per product.
5. Find unused installations (no use in 90 days) and run reclamation flows.
6. Build the compliance dashboard and audit report.
7. Write the business case.

**Deliverables.** Scoped application, data, dashboard, audit report and business case.

**Stretch goals.** Add renewal reminders 90 days before contracts expire.

### T6-37 Field service and warranty management on Salesforce

*Consumer durables · after-sales service · Capstone · Salesforce developer lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A home-appliance brand's customers wait days for a technician and warranty checks are done by phone. Build after-sales service on Salesforce: service requests from web and a call centre, automatic warranty validation, technician scheduling by skill and area, spare-parts tracking, a technician mobile view and customer feedback.

**Business value.** Faster repairs, fewer repeat visits and controlled warranty costs. Measure in a simulated month: time to first visit, first-time fix rate, and invalid warranty claims caught.

**Implementation guidelines**

- Validate warranty from product serial numbers through an integration.
- Schedule technicians with a simple, explainable assignment rule.
- Track parts used per job for warranty cost reporting.
- Run discovery and user acceptance testing with the "client".

**Tech stack.** Salesforce Developer Edition, Service Cloud features available in it, Flow, Apex, LWC (mobile-friendly technician view), Experience Cloud or Web-to-Case, an integration with a mock serial-number API

**Step-by-step**

1. Run discovery with the trainer as service head.
2. Build request intake and warranty validation.
3. Build technician assignment and scheduling.
4. Build the technician mobile view for job updates and parts.
5. Build feedback surveys and service dashboards.
6. Run UAT and fix issues.
7. Simulate a month, measure and present the business case.

**Deliverables.** Org, Salesforce DX project, UAT log, simulation results and presentation.

**Stretch goals.** Add preventive maintenance contracts with scheduled visits.

### T6-38 Student lifecycle CRM from enquiry to alumni

*Higher education · student engagement · Capstone · Salesforce developer lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A private university manages enquiries, admissions, student support and alumni in separate systems, and cannot see a student's whole journey. Build a student lifecycle CRM: enquiry capture and nurturing, application and admission, student support cases, placement tracking and alumni engagement, with dashboards for leadership.

**Business value.** Higher enquiry-to-admission conversion and better student support. Measure in a simulated cycle: conversion by source and stage, case resolution time, and alumni engagement rates.

**Implementation guidelines**

- Keep one person record across the whole lifecycle.
- Automate nurturing journeys by programme interest.
- Protect student data with a clear sharing model.
- Design dashboards for the decisions leaders make.

**Tech stack.** Salesforce Developer Edition, Flow, Apex, LWC, Experience Cloud (student portal where available), reports and dashboards, email templates

**Step-by-step**

1. Run discovery with the trainer as registrar.
2. Design the data model across the lifecycle.
3. Build enquiry capture and nurturing automation.
4. Build application, admission and enrolment.
5. Build student support cases and placement tracking.
6. Build alumni engagement and leadership dashboards.
7. Simulate a cycle, measure and present the business case.

**Deliverables.** Org, Salesforce DX project, simulation results and presentation.

**Stretch goals.** Add an AI agent that answers programme questions from approved content.

### T6-39 IT service management rollout for a mid-size company

*Enterprise IT · ITSM implementation · Capstone · ServiceNow lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A 2,000-employee company runs IT support on email and spreadsheets. Act as the implementation partner: run discovery, design and configure incident, request, problem, change and knowledge management, a self-service portal, SLAs and reporting, migrate open tickets, train users and run a go-live with hypercare.

**Business value.** Measurable IT service levels and less effort per ticket. Measure in a simulated month after go-live: SLA attainment, tickets resolved through self-service and knowledge, and backlog trend.

**Implementation guidelines**

- Follow ITIL practices and keep configuration close to standard.
- Migrate only open tickets and recent history, with a clear mapping.
- Train users with short role-based guides.
- Use ATF tests as the go-live gate.

**Tech stack.** ServiceNow personal developer instance (ITSM applications), Service Portal, Knowledge, SLAs, Import Sets, ATF, update sets, slide software

**Step-by-step**

1. Run discovery and write the design document.
2. Configure incident, request, problem and change.
3. Build the catalogue, knowledge base and portal.
4. Configure SLAs, notifications and dashboards.
5. Migrate open tickets from a spreadsheet.
6. Run UAT, ATF regression and training sessions.
7. Run a simulated go-live and hypercare month, and present the business case.

**Deliverables.** Design document, update sets, migration log, training guides, results and presentation.

**Stretch goals.** Add a continual-improvement register with the first three improvements.

### T6-40 Third-party vendor risk assessment application

*BFSI · governance, risk and compliance · Capstone · ServiceNow lane · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Banks must manage the risks of outsourcing to vendors (IT providers, collection agencies, cloud services) under RBI outsourcing guidelines. A bank tracks vendor assessments in spreadsheets. Build a vendor risk application: vendor inventory, risk tiering, questionnaires sent to vendors, evidence review, issues and remediation, periodic reassessment and board reports.

**Business value.** Complete, timely oversight of vendor risk that stands up to inspection. Measure in a simulated year: vendors assessed on schedule, high-risk issues tracked to closure, and time to produce the board report.

**Implementation guidelines**

- Tier vendors by criticality and data access, and set assessment depth by tier.
- Give vendors a portal to answer questionnaires and upload evidence, seeing only their own records.
- Track issues with owners and deadlines through to closure.
- Schedule reassessments automatically.

**Tech stack.** ServiceNow scoped application, Survey or Assessment designer (or custom questionnaire tables), Flow Designer, Service Portal for vendors, reports and dashboards

**Step-by-step**

1. Run discovery with the trainer as chief risk officer.
2. Design vendor, tier, questionnaire, response, issue and review tables.
3. Build tiering rules and the questionnaire engine.
4. Build the vendor portal with evidence upload.
5. Build review, issue and remediation flows.
6. Build reassessment scheduling and board reports.
7. Simulate a year for 100 vendors, measure and present the business case.

**Deliverables.** Scoped application, simulation results, reports and presentation.

**Stretch goals.** Add continuous monitoring signals (for example certificate expiry dates) that trigger reviews.

## T7 DSA, DevOps & Cloud

Cloud: AWS (default) · ~65 h.

> Cloud projects use AWS by default (Azure equivalents are in the table at the front). Kubernetes projects run locally on kind or k3d first; a managed cluster (Amazon EKS) is optional because it costs money from the first hour.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T7-21 | Centralised logging with retention and search | SaaS · operations | Intermediate | 18–22 h |
| T7-22 | Configuration management and patching with Ansible | Enterprise IT · server operations | Intermediate | 18–22 h |
| T7-23 | Automatic secrets rotation | BFSI · security operations | Intermediate | 18–22 h |
| T7-24 | Reusable Terraform modules for a standard application stack | Platform engineering · infrastructure as code | Intermediate | 20–25 h |
| T7-25 | Backup and cross-region disaster recovery | Healthcare · business continuity | Intermediate | 18–22 h |
| T7-26 | Hardened static website with CDN and web application firewall | Media · digital publishing | Intermediate | 15–20 h |
| T7-27 | Heavy hitters and percentiles for monitoring data | Observability · applied algorithms | Intermediate | 18–22 h |
| T7-28 | Kubernetes deployment with Helm and autoscaling | SaaS · container platforms | Advanced | 30–40 h |
| T7-29 | GitOps delivery with Argo CD | Platform engineering · continuous delivery | Advanced | 25–35 h |
| T7-30 | Canary releases with automatic rollback on ECS | E-commerce · release engineering | Advanced | 25–35 h |
| T7-31 | Cloud cost audit and optimisation | Start-ups · FinOps | Advanced | 25–35 h |
| T7-32 | Policy as code and cloud security guardrails | BFSI · cloud governance | Advanced | 25–35 h |
| T7-33 | Self-healing operations with EventBridge and Systems Manager | IT operations · automation | Advanced | 25–35 h |
| T7-34 | Multi-region failover for a booking service | Travel · online booking | Advanced | 30–40 h |
| T7-35 | CI build-queue scheduler | Developer platforms · applied algorithms | Advanced | 25–35 h |
| T7-36 | Software supply-chain security for containers | Fintech · DevSecOps | Advanced | 25–35 h |
| T7-37 | Internal developer platform with self-service environments | Platform engineering · developer experience | Capstone | 60–80 h |
| T7-38 | Zero-downtime migration of a monolith to containers | Retail · modernisation | Capstone | 60–80 h |
| T7-39 | DevSecOps pipeline for a regulated fintech | Fintech · regulated delivery | Capstone | 60–80 h |
| T7-40 | Observability platform on Kubernetes | SaaS · site reliability engineering | Capstone | 60–80 h |

### T7-21 Centralised logging with retention and search

*SaaS · operations · Phase 2 · Monitoring and release practices · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company's logs are scattered across containers and servers, so engineers SSH into machines to debug, and old logs fill disks. Build centralised logging: ship logs from containers and EC2 to CloudWatch Logs (or OpenSearch), parse them into structured fields, set retention by log type and build saved queries for common investigations.

**Business value.** Faster debugging and controlled log-storage costs. Measure: time to answer five common investigation questions before and after, and monthly storage under the retention policy compared with keeping everything.

**Implementation guidelines**

- Log in JSON at the source so parsing is reliable.
- Set retention by value: debug logs days, audit logs years.
- Never log secrets or personal data; mask them at the source or in Fluent Bit.
- Set a budget alert first.

**Tech stack.** Fluent Bit, Amazon CloudWatch Logs and Logs Insights (or Amazon OpenSearch Service), Docker, EC2, IAM, AWS CLI

**Step-by-step**

1. Make two sample services log structured JSON with request ids.
2. Deploy Fluent Bit as a sidecar or daemon to ship logs.
3. Create log groups with retention policies.
4. Parse and mask fields in the pipeline.
5. Write saved queries (errors by service, slow requests, one request's journey).
6. Time the five investigation questions before and after.
7. Estimate storage cost and write the business case.

**Deliverables.** Configuration, saved queries, timing results, cost estimate and business case.

**Stretch goals.** Export old audit logs to S3 with a lifecycle rule to Glacier.

### T7-22 Configuration management and patching with Ansible

*Enterprise IT · server operations · Phase 2 · Linux and shell scripting, Cloud deployment foundations · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An IT team patches and configures 50 Linux servers by hand, so they drift apart and some miss security updates for months. Automate it with Ansible: roles for baseline hardening, users and packages, rolling patching with health checks, and a compliance report.

**Business value.** Servers stay patched and consistent with less manual work. Measure on a fleet of VMs or containers: time to patch the fleet, servers out of compliance before and after, and failed patches rolled back.

**Implementation guidelines**

- Write idempotent roles: running them twice changes nothing the second time.
- Patch in batches with health checks, and stop if a batch fails.
- Keep secrets in Ansible Vault.
- Test roles with Molecule before running them on the fleet.

**Tech stack.** Ansible (roles, inventories, handlers, Vault), EC2 instances or local VMs and containers, AWS Systems Manager (optional comparison), Molecule for role testing

**Step-by-step**

1. Build an inventory of 10 to 20 servers (small EC2 instances or containers).
2. Write roles for baseline hardening, users and packages.
3. Test roles with Molecule.
4. Write the rolling patch playbook with serial batches and health checks.
5. Introduce drift by hand and show Ansible correcting it.
6. Produce a compliance report from Ansible facts.
7. Measure, clean up and write the business case.

**Deliverables.** Repository, Molecule tests, run logs, compliance report and business case.

**Stretch goals.** Compare with AWS Systems Manager Patch Manager.

### T7-23 Automatic secrets rotation

*BFSI · security operations · Phase 2 · Cloud deployment foundations · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A fintech's database passwords and API keys have not changed in years and are copied into several config files. Move them to AWS Secrets Manager, rotate the database password automatically with a Lambda function, and change applications to fetch secrets at run time so rotation causes no downtime.

**Business value.** Lower risk from leaked credentials and audit-ready secret handling. Measure: secrets removed from code and config, rotation success, and application errors during rotation (target 0).

**Implementation guidelines**

- Scan repositories for existing secrets first and plan their removal.
- Use the alternating-users or single-user rotation strategy, and understand the trade-off.
- Cache secrets in the application with a short lifetime and refresh on authentication failure.
- Restrict who and what can read each secret with IAM.

**Tech stack.** AWS Secrets Manager, AWS Lambda (rotation function), Amazon RDS, IAM, an application in Python or Java, Gitleaks

**Step-by-step**

1. Scan the codebase with Gitleaks and list secrets.
2. Move them to Secrets Manager with tight IAM policies.
3. Change the application to fetch secrets at start-up and refresh them.
4. Configure automatic rotation for the RDS password.
5. Rotate under load and check for errors.
6. Audit secret access with CloudTrail.
7. Write the business case.

**Deliverables.** Scan results, code changes, rotation logs, load-test evidence and business case.

**Stretch goals.** Add rotation for a third-party API key with a custom Lambda.

### T7-24 Reusable Terraform modules for a standard application stack

*Platform engineering · infrastructure as code · Phase 2 · Container registry and hosting · Intermediate · 20–25 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Each team in a company builds its own VPC, container service and database differently, and reviews keep finding the same mistakes. Write reusable Terraform modules for a standard stack (network, ECS service with load balancer, RDS, alarms) with secure defaults, remote state and documentation, so a new service gets correct infrastructure in minutes.

**Business value.** New services launch faster and with fewer infrastructure mistakes. Measure: time to create a new service's infrastructure with the modules, and security-scan findings in module output versus a hand-built stack.

**Implementation guidelines**

- Give modules clear inputs and outputs, with secure defaults (encryption, private subnets, least privilege).
- Store state remotely with locking, and never commit state files.
- Run fmt, validate, tflint and Checkov in CI.
- Destroy everything after the review.

**Tech stack.** Terraform, AWS provider, S3 backend with state locking, tflint, Checkov, terraform-docs, GitHub Actions

**Step-by-step**

1. Design the module interfaces.
2. Write the network, service, database and alarm modules.
3. Compose them in an example service.
4. Set up the remote state backend.
5. Add CI checks and generated documentation.
6. Create a second service from the modules and time it.
7. Destroy, write up costs and the business case.

**Deliverables.** Module repository, example, CI runs, scan results and business case.

**Stretch goals.** Add module versioning and a changelog.

### T7-25 Backup and cross-region disaster recovery

*Healthcare · business continuity · Phase 2 · Cloud deployment foundations · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A diagnostics company's reporting platform runs in one AWS region with no tested recovery plan, and its contracts with hospitals require recovery within 4 hours with at most 1 hour of data loss. Design and test a disaster recovery set-up: backups, cross-region copies and a scripted restore, and measure the recovery time (RTO) and data loss (RPO) actually achieved.

**Business value.** A recovery capability proven by tests, meeting contractual commitments. Measure: RTO and RPO achieved in a recovery drill against the 4-hour and 1-hour targets.

**Implementation guidelines**

- Define RTO and RPO first; they drive the design.
- Automate the recovery so it does not depend on one person's memory.
- Test the restore end to end, including the application, not just the database.
- Delete the drill resources afterwards.

**Tech stack.** AWS Backup, RDS automated backups and cross-region snapshot copy, S3 cross-region replication, CloudFormation or Terraform for the recovery stack, Route 53 (optional)

**Step-by-step**

1. Document the system and its recovery objectives.
2. Configure backup plans and cross-region copies.
3. Configure S3 replication for uploaded files.
4. Write infrastructure as code for the recovery region.
5. Run a drill: simulate region loss, restore and switch over.
6. Measure RTO and RPO against the targets.
7. Write the runbook and business case.

**Deliverables.** Backup configuration, recovery code, drill report, runbook and business case.

**Stretch goals.** Add a pilot-light set-up that keeps a minimal stack running in the recovery region.

### T7-26 Hardened static website with CDN and web application firewall

*Media · digital publishing · Phase 2 · Managed app platform and serverless · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A media company's marketing site is served directly from a server, slows under traffic spikes from viral stories and is hit by bots. Move it to S3 behind CloudFront with HTTPS, caching rules, security headers and AWS WAF rules against common attacks and bots, deployed by CI.

**Business value.** A fast, cheap and resilient site that handles spikes. Measure: time to first byte from several regions, cache hit ratio, and bad requests blocked by WAF in a test.

**Implementation guidelines**

- Keep the bucket private; serve only through CloudFront.
- Cache static assets for a long time with versioned file names, and HTML briefly.
- Add security headers (HSTS, Content-Security-Policy, X-Content-Type-Options).
- Use AWS managed WAF rule groups plus a rate-based rule.

**Tech stack.** Amazon S3, Amazon CloudFront (origin access control), AWS Certificate Manager, AWS WAF, CloudFront response headers policies, GitHub Actions with OpenID Connect

**Step-by-step**

1. Build the site and set up the private bucket.
2. Create the distribution with origin access control and HTTPS.
3. Configure cache behaviours and invalidation in CI.
4. Add the response headers policy.
5. Add WAF with managed rules and rate limiting.
6. Test performance, caching and WAF blocking.
7. Write the business case with a cost estimate.

**Deliverables.** Configuration, CI workflow, test results and business case.

**Stretch goals.** Add a CloudFront Function for redirects and language routing.

### T7-27 Heavy hitters and percentiles for monitoring data

*Observability · applied algorithms · Phase 2 · Advanced DSA and mock coding rounds · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A monitoring system must report the top 10 slowest endpoints and the p99 latency over millions of requests a minute without storing every request. Implement streaming algorithms for heavy hitters (Count-Min Sketch with a heap, or Space-Saving) and approximate percentiles (a histogram-based or t-digest-style sketch), and measure accuracy against memory.

**Business value.** Monitoring that scales to high traffic at a small memory cost. Measure: error of top-K and p99 estimates against exact values, and memory used, at different sketch sizes.

**Implementation guidelines**

- Write the algorithms yourself, without AI code generation, and explain their error bounds.
- Compare with exact computation on the same data.
- Make the sketches mergeable so per-server results can be combined.
- Chart accuracy against memory.

**Tech stack.** Python or Java, a request-log generator with skewed traffic, pytest or JUnit, Matplotlib for charts

**Step-by-step**

1. Generate request logs with Zipf-distributed endpoints and realistic latencies.
2. Compute exact top-K and percentiles as ground truth.
3. Implement the Count-Min Sketch with a heap for top-K.
4. Implement a mergeable latency histogram or sketch for percentiles.
5. Merge sketches from several simulated servers.
6. Measure error and memory for different sizes.
7. Write the business case and explain the algorithms in a mock interview.

**Deliverables.** Repository, accuracy charts, mock-interview recording and business case.

**Stretch goals.** Add sliding-window versions for the last 5 minutes.

### T7-28 Kubernetes deployment with Helm and autoscaling

*SaaS · container platforms · Phase 2 · Container registry and hosting · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company is moving its services to Kubernetes, the platform most product companies now run on. Deploy a three-service application to a local kind or k3d cluster (and optionally Amazon EKS) with Helm charts, configuration and secrets, health probes, resource limits, horizontal autoscaling, rolling updates and ingress.

**Business value.** Reliable, self-healing deployments that scale with demand. Measure: recovery time when pods are killed, scaling behaviour under load, and downtime during a rolling update (target 0).

**Implementation guidelines**

- Set liveness and readiness probes and resource requests and limits for every container.
- Keep environment-specific values in Helm values files.
- Store secrets in Kubernetes Secrets locally (and an external secret store on EKS).
- If you use EKS, delete the cluster the same day.

**Tech stack.** Docker, kind or k3d, kubectl, Helm, an NGINX ingress controller, metrics-server, Horizontal Pod Autoscaler, k6, Amazon EKS (optional)

**Step-by-step**

1. Create the local cluster and install ingress and metrics-server.
2. Write Helm charts for the three services.
3. Deploy with configuration, secrets, probes and limits.
4. Configure the Horizontal Pod Autoscaler and load-test it.
5. Kill pods and nodes and measure recovery.
6. Run a rolling update under load and measure errors.
7. Write the business case.

**Deliverables.** Helm charts, test results and business case.

**Stretch goals.** Add a PodDisruptionBudget and test node drains.

### T7-29 GitOps delivery with Argo CD

*Platform engineering · continuous delivery · Phase 2 · CI/CD to the cloud · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's Kubernetes clusters drift from what is in Git because engineers run kubectl by hand. Adopt GitOps: Argo CD keeps each environment in sync with a Git repository, promotions between environments happen through pull requests, and manual changes are detected and reverted.

**Business value.** Every change is reviewed and auditable, and environments stay consistent. Measure: time to promote a release, drift detected and corrected in a test, and time to roll back.

**Implementation guidelines**

- Keep application code and environment configuration in separate repositories.
- Promote by pull request that changes the image tag in the target environment.
- Turn on self-heal and pruning, and show it working.
- Roll back by reverting a commit.

**Tech stack.** Argo CD, kind or k3d (two namespaces or clusters as environments), Helm or Kustomize, GitHub Actions (build and image tag update)

**Step-by-step**

1. Install Argo CD on the local cluster.
2. Create the configuration repository with environment overlays.
3. Build the CI workflow that builds images and opens a promotion pull request.
4. Promote a release from dev to staging to production.
5. Make a manual change and watch Argo CD revert it.
6. Roll back a bad release with a Git revert.
7. Write the business case.

**Deliverables.** Repositories, Argo CD screenshots, test results and business case.

**Stretch goals.** Add Argo Rollouts for canary releases.

### T7-30 Canary releases with automatic rollback on ECS

*E-commerce · release engineering · Phase 2 · CI/CD to the cloud · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce company's releases go to all customers at once, and a bad release once broke checkout for an hour. Implement canary releases on Amazon ECS: send a small share of traffic to the new version, watch error and latency alarms, and roll back automatically if they fire.

**Business value.** Bad releases affect a small share of customers for minutes, not everyone for an hour. Measure: customers exposed (share of requests) and time to rollback when a faulty release is deployed.

**Implementation guidelines**

- Define canary steps (for example 10% for 5 minutes, then 100%).
- Tie rollback to alarms on the new version's error rate and latency.
- Run synthetic traffic during the release so alarms have data.
- Test with a deliberately faulty release.

**Tech stack.** Amazon ECS with AWS CodeDeploy blue/green (canary traffic shifting), Application Load Balancer, CloudWatch alarms, GitHub Actions

**Step-by-step**

1. Set up the ECS service with CodeDeploy blue/green deployment.
2. Configure the canary deployment configuration.
3. Create CloudWatch alarms for the new target group.
4. Connect the release to the GitHub Actions pipeline.
5. Release a good version and watch it progress.
6. Release a faulty version and measure exposure and rollback time.
7. Write the business case.

**Deliverables.** Configuration, pipeline, release evidence and business case.

**Stretch goals.** Add a manual approval step between canary and full release for high-risk changes.

### T7-31 Cloud cost audit and optimisation

*Start-ups · FinOps · Phase 2 · Monitoring and release practices · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A start-up's AWS bill has tripled in a year and nobody knows why. Using a deliberately wasteful sandbox account set up by the trainer (oversized instances, idle resources, unattached volumes, old snapshots, logs kept forever, no lifecycle rules), find the waste, fix it and set up guardrails so it does not return.

**Business value.** A lower monthly bill with no loss of performance. Measure: estimated monthly saving per fix with the calculation shown, and guardrails that would have prevented each issue.

**Implementation guidelines**

- Tag resources and attribute costs before optimising.
- Rightsize from utilisation data, not guesses.
- Use lifecycle rules for storage and retention for logs.
- Prevent recurrence with budgets, alerts and policies.

**Tech stack.** AWS Cost Explorer, AWS Budgets, Trusted Advisor (free checks), Compute Optimizer, CloudWatch metrics, tagging policies, AWS CLI scripts

**Step-by-step**

1. Review the bill by service and tag.
2. List idle and oversized resources with evidence.
3. Rightsize compute, and consider Graviton and Fargate Spot where they fit.
4. Clean up unattached volumes, old snapshots and unused IPs.
5. Add S3 lifecycle rules and log retention.
6. Set budgets, anomaly detection and tagging rules.
7. Write the savings report and business case.

**Deliverables.** Findings with evidence, scripts, savings estimate and business case.

**Stretch goals.** Add a weekly cost report by team sent by email.

### T7-32 Policy as code and cloud security guardrails

*BFSI · cloud governance · Phase 2 · CI/CD to the cloud · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank's cloud team wants developers to move fast without creating public buckets, open security groups or unencrypted databases. Put guardrails in place at three points: scanning infrastructure code in CI, preventive policies in the account, and detective rules that flag and fix drift.

**Business value.** Developers move faster with fewer security findings in audits. Measure: planted misconfigurations caught at each layer, time to detect drift, and false positives.

**Implementation guidelines**

- Catch problems as early as possible: code first, then account, then runtime.
- Write custom policies for your organisation's rules.
- Remediate automatically only where it is safe; otherwise alert.
- Document exceptions with an owner and an expiry date.

**Tech stack.** Checkov or tfsec, Open Policy Agent with Conftest, AWS Config rules (managed and custom), AWS Organizations service control policies (if available), EventBridge with Lambda for remediation, GitHub Actions

**Step-by-step**

1. List 10 security rules from the bank's policy.
2. Scan infrastructure code in CI with Checkov and custom Conftest policies.
3. Add preventive policies where possible.
4. Enable AWS Config rules for the same controls.
5. Add an auto-remediation for public buckets.
6. Plant misconfigurations through code and the console and record detection.
7. Write the business case.

**Deliverables.** Policies, pipeline, Config rules, detection matrix and business case.

**Stretch goals.** Build a compliance dashboard across accounts.

### T7-33 Self-healing operations with EventBridge and Systems Manager

*IT operations · automation · Phase 2 · Monitoring and release practices · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An operations team is woken at night for problems with known fixes: a full disk, a hung service, an expired certificate. Automate these runbooks so the system fixes itself: alarms trigger EventBridge rules that run Systems Manager Automation documents or Lambda functions, with notifications and an audit trail.

**Business value.** Fewer night-time call-outs and faster recovery from known problems. Measure: mean time to recovery for each planted problem with manual versus automated handling, and remediations that needed human follow-up.

**Implementation guidelines**

- Automate only well-understood, safe fixes; escalate everything else.
- Limit how often a fix can run, to avoid loops.
- Record each automated action and its result.
- Test every runbook in a non-production environment.

**Tech stack.** Amazon CloudWatch alarms, Amazon EventBridge, AWS Systems Manager (Automation, Run Command), AWS Lambda, Amazon SNS, EC2

**Step-by-step**

1. List common incidents and their manual fixes.
2. Write automation documents for disk clean-up, service restart and certificate renewal check.
3. Connect alarms to EventBridge rules and the automations.
4. Add rate limits, notifications and escalation when a fix fails.
5. Plant each problem and measure recovery.
6. Compare with manual handling times.
7. Write the business case.

**Deliverables.** Automation documents, event rules, test results and business case.

**Stretch goals.** Add a weekly report of automated actions and recurring causes.

### T7-34 Multi-region failover for a booking service

*Travel · online booking · Phase 2 · Cloud deployment foundations · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An online travel company loses bookings whenever its single AWS region has problems. Design and build active-passive multi-region deployment: the application in two regions, database replication, health-checked DNS failover and a tested failback procedure.

**Business value.** Bookings keep flowing during a regional outage. Measure in a failover drill: time until traffic is served from the second region, data lost (replication lag at failover), and booking errors during the switch.

**Implementation guidelines**

- Keep both regions identical through infrastructure as code.
- Understand replication lag and its effect on data loss.
- Practise failback as well as failover.
- Keep the drill short and delete the second region afterwards to control cost.

**Tech stack.** Amazon Route 53 (health checks and failover routing), Amazon ECS or Elastic Beanstalk in two regions, Amazon Aurora Global Database or RDS cross-region read replica, S3 replication, infrastructure as code

**Step-by-step**

1. Deploy the application stack to two regions.
2. Set up database replication and S3 replication.
3. Configure Route 53 health checks and failover records.
4. Run synthetic booking traffic continuously.
5. Simulate a primary-region failure and measure the switch.
6. Promote the replica, then fail back.
7. Write the runbook and business case.

**Deliverables.** Infrastructure code, drill timeline and measurements, runbook and business case.

**Stretch goals.** Compare cost and complexity with an active-active design.

### T7-35 CI build-queue scheduler

*Developer platforms · applied algorithms · Phase 2 · Advanced DSA and mock coding rounds · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A company's CI system has a fixed pool of build runners, and urgent release builds wait behind long nightly jobs. Design and implement a scheduler that assigns jobs to runners using priority queues, fairness between teams, job-size estimates and preemption rules, and compare policies by simulation.

**Business value.** Faster feedback for urgent builds and better use of runners. Measure in simulation: waiting time by priority (p50, p95), runner utilisation and fairness between teams, for each policy.

**Implementation guidelines**

- Write the core scheduling logic yourself, without AI code generation, and state its complexity.
- Compare FIFO, strict priority, shortest-job-first and weighted fair queuing.
- Prevent starvation of low-priority jobs.
- Use the same job traces for every policy.

**Tech stack.** Python or Java, heaps and priority queues, a discrete-event simulation, historical-style job traces (synthetic), Matplotlib

**Step-by-step**

1. Generate job traces with teams, priorities, durations and arrival bursts.
2. Build the discrete-event simulator.
3. Implement the four policies.
4. Add anti-starvation (ageing) and per-team fairness.
5. Run the simulation and chart the measures.
6. Recommend a policy and explain the trade-offs.
7. Present it in a 15-minute design interview format and write the business case.

**Deliverables.** Repository, simulation results, charts, presentation and business case.

**Stretch goals.** Add runner autoscaling to the simulation and find the cost-optimal pool size.

### T7-36 Software supply-chain security for containers

*Fintech · DevSecOps · Phase 2 · CI/CD to the cloud · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** After well-known supply-chain attacks, a fintech's auditors ask how it knows what is inside its containers and that they were built by its own pipeline. Generate a software bill of materials (SBOM) for each image, scan it for vulnerabilities, sign images in CI and allow only signed, scanned images to be deployed.

**Business value.** Proof of what runs in production and protection against tampered images. Measure: images with an SBOM and signature, unsigned or vulnerable images blocked in tests, and pipeline time added.

**Implementation guidelines**

- Generate SBOMs in a standard format (SPDX or CycloneDX) and store them with the image.
- Sign images keylessly with the CI identity.
- Verify signatures and scan results at deploy time.
- Define a policy for allowed vulnerabilities with expiry dates for exceptions.

**Tech stack.** Syft (SBOM), Grype or Trivy (scanning), Sigstore cosign (keyless signing in GitHub Actions), Amazon ECR, Kyverno or a deploy-time check script, kind or ECS

**Step-by-step**

1. Add SBOM generation to the build.
2. Scan the SBOM and fail on serious vulnerabilities.
3. Sign images with cosign in GitHub Actions.
4. Push images, SBOMs and signatures to ECR.
5. Enforce verification at deploy time (Kyverno on kind, or a pipeline check for ECS).
6. Try to deploy an unsigned and a vulnerable image and show them blocked.
7. Write the business case.

**Deliverables.** Pipeline, policies, test evidence and business case.

**Stretch goals.** Add provenance attestations (SLSA level 2 style).

### T7-37 Internal developer platform with self-service environments

*Platform engineering · developer experience · Capstone · DevOps and cloud · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Developers in a growing company wait days for the operations team to create environments, pipelines and databases. Build an internal developer platform: a portal or CLI where a developer picks a template and gets a repository, CI/CD pipeline, preview environment, database and dashboards, all following company standards.

**Business value.** New services and environments in minutes, with standards built in. Measure: time from request to a running service, manual steps removed, and standards compliance of created services.

**Implementation guidelines**

- Interview "developers" to find their biggest waits.
- Offer golden paths, not every possible option.
- Build standards (logging, alarms, security) into the templates.
- Measure adoption and time saved.

**Tech stack.** Backstage (or a simple web portal), templates (cookiecutter or Backstage scaffolder), GitHub API, Terraform or CloudFormation modules, GitHub Actions, AWS (ECS, RDS) or kind

**Step-by-step**

1. Run discovery with developers and operations.
2. Design two golden-path templates (API service, scheduled job).
3. Build the portal or CLI with the scaffolder.
4. Automate repository, pipeline, infrastructure and dashboard creation.
5. Add preview environments for pull requests.
6. Onboard two demo services and measure.
7. Present the platform and business case.

**Deliverables.** Platform repository, templates, demo services, measurements and presentation.

**Stretch goals.** Add a scorecard that rates each service against the standards.

### T7-38 Zero-downtime migration of a monolith to containers

*Retail · modernisation · Capstone · DevOps and cloud · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A retailer's monolithic application runs on two ageing servers and every release needs a night of downtime. Migrate it to AWS containers without stopping the business: containerise it as is, move it behind a load balancer, migrate the database with minimal downtime, then split out one service using the strangler-fig pattern.

**Business value.** Releases without downtime and a path to modernisation without a risky rewrite. Measure: downtime during the migration, release frequency and duration before and after, and errors during cut-over.

**Implementation guidelines**

- Migrate in small, reversible steps, each with a rollback plan.
- Replicate the database continuously and cut over in a short window.
- Route traffic for the extracted service by path at the load balancer.
- Rehearse the cut-over before doing it.

**Tech stack.** Docker, Amazon ECS, Application Load Balancer, AWS Database Migration Service or native replication, Amazon RDS, infrastructure as code, GitHub Actions

**Step-by-step**

1. Assess the monolith and write the migration plan.
2. Containerise it and run it on ECS alongside the old servers.
3. Set up database replication with DMS.
4. Rehearse and execute the cut-over, measuring downtime.
5. Extract one service and route traffic to it.
6. Build CI/CD for zero-downtime releases.
7. Present results and the business case.

**Deliverables.** Migration plan, infrastructure code, cut-over report, measurements and presentation.

**Stretch goals.** Extract a second service using events instead of direct calls.

### T7-39 DevSecOps pipeline for a regulated fintech

*Fintech · regulated delivery · Capstone · DevOps and cloud · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A payments company must show regulators and auditors that every production change was reviewed, tested, scanned and approved, while still releasing several times a day. Build an end-to-end delivery pipeline with security checks at every stage, separation of duties, signed artefacts, audit evidence collected automatically, and runtime monitoring.

**Business value.** Frequent releases with audit evidence produced automatically. Measure: release lead time, evidence completeness for sampled releases, and planted issues blocked at each stage.

**Implementation guidelines**

- Enforce separation of duties: authors cannot approve or deploy their own changes.
- Collect evidence (reviews, test and scan results, approvals) for every release automatically.
- Fail fast on serious issues and track accepted risks with owners.
- Monitor production for security events.

**Tech stack.** GitHub (branch protection, environments, required reviews), GitHub Actions, SAST, dependency, secret, container and infrastructure scanners, cosign, AWS (ECS, CloudTrail, Config, Security Hub), infrastructure as code

**Step-by-step**

1. Map the regulatory controls to pipeline stages.
2. Build the pipeline with all checks and gates.
3. Add signing, provenance and deploy-time verification.
4. Build the evidence store and a release audit report.
5. Add runtime monitoring with Security Hub and alerts.
6. Run a sample audit on 10 releases.
7. Present the pipeline and business case.

**Deliverables.** Repository, pipeline, control mapping, audit report and presentation.

**Stretch goals.** Add automatic change tickets created from pipeline runs.

### T7-40 Observability platform on Kubernetes

*SaaS · site reliability engineering · Capstone · DevOps and cloud · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A SaaS company running dozens of services on Kubernetes has metrics in one tool, logs in another and no tracing, so outages take hours to diagnose. Build an open-source observability platform: metrics, logs and traces correlated in one place, SLO dashboards, alerting with routing, and a game day to prove it.

**Business value.** Faster diagnosis and fewer customer-visible incidents. Measure in the game day: time to detect and to find the root cause for each planted fault.

**Implementation guidelines**

- Instrument services with OpenTelemetry and correlate logs, metrics and traces by trace id.
- Define SLOs and alert on burn rate.
- Route alerts by service ownership.
- Keep data retention and resource use within budget.

**Tech stack.** kind or k3d (Amazon EKS optional), Prometheus and Alertmanager, Grafana, Loki, Tempo, OpenTelemetry Collector, a demo microservices application, Helm

**Step-by-step**

1. Deploy the demo application and the observability stack with Helm.
2. Instrument the services and the collector.
3. Build service dashboards and SLO dashboards.
4. Configure alerts and routing.
5. Plan a game day with 6 planted faults.
6. Run it, measure detection and diagnosis times, and run a post-incident review.
7. Present the platform and business case.

**Deliverables.** Helm values, dashboards, alert rules, game-day report and presentation.

**Stretch goals.** Add continuous profiling with Pyroscope.

## T8 Cybersecurity & Secure Cloud

Cloud: Azure or AWS · 25 h.

> As in set 1, all offensive work happens only in lab environments the student owns or is given, under signed rules of engagement. Malware and forensic work uses trainer-supplied training samples and images in isolated virtual machines with no network access to college or public systems.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T8-21 | Email authentication rollout: SPF, DKIM and DMARC | Enterprise · email security | Intermediate | 15–20 h |
| T8-22 | Risk-based vulnerability prioritisation with EPSS and KEV | IT operations · vulnerability management | Intermediate | 18–22 h |
| T8-23 | Web application firewall tuning with ModSecurity and the OWASP Core Rule Set | E-commerce · application protection | Intermediate | 18–22 h |
| T8-24 | Active Directory attack paths and hardening lab | Enterprise · identity security | Intermediate | 20–25 h |
| T8-25 | Detecting ransomware precursors on endpoints | Healthcare · endpoint security | Intermediate | 18–22 h |
| T8-26 | Threat modelling a fintech application | Fintech · secure design | Intermediate | 18–22 h |
| T8-27 | Personal data discovery for DPDP compliance | Compliance · data protection | Intermediate | 18–22 h |
| T8-28 | API security testing against the OWASP API Top 10 | Fintech · API security | Advanced | 25–35 h |
| T8-29 | Cloud threat detection and automated response on AWS | SaaS · cloud security operations | Advanced | 25–35 h |
| T8-30 | Kubernetes hardening and runtime detection | SaaS · container security | Advanced | 25–35 h |
| T8-31 | Malware triage in an isolated lab | SOC · threat analysis | Advanced | 25–35 h |
| T8-32 | Digital forensics investigation of a compromised host | Incident response · forensics | Advanced | 25–35 h |
| T8-33 | Zero-trust access to internal applications | Enterprise · access security | Advanced | 25–35 h |
| T8-34 | SOAR playbooks for phishing triage | SOC · automation | Advanced | 25–35 h |
| T8-35 | Adversary emulation with MITRE Caldera | Enterprise · purple teaming | Advanced | 25–35 h |
| T8-36 | Security controls for an LLM-powered support bot | AI security · customer service | Advanced | 25–35 h |
| T8-37 | ISO 27001 readiness programme for a SaaS start-up | SaaS · governance, risk and compliance | Capstone | 60–80 h |
| T8-38 | Ransomware resilience programme for a hospital | Healthcare · cyber resilience | Capstone | 60–80 h |
| T8-39 | Security assessment of a fintech platform | Fintech · security assurance | Capstone | 60–80 h |
| T8-40 | Detection engineering programme with detections as code | Enterprise SOC · detection engineering | Capstone | 60–80 h |

### T8-21 Email authentication rollout: SPF, DKIM and DMARC

*Enterprise · email security · Phase 2 · Securing cloud deployments · Intermediate · 15–20 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Criminals send invoices that appear to come from a manufacturer's own domain, and its customers have paid fake bank accounts. Roll out email authentication for a lab domain: SPF, DKIM signing and a DMARC policy moved step by step from monitoring to rejection, with aggregate reports analysed at each step.

**Business value.** Spoofed emails using the company's domain are rejected by receivers, cutting invoice fraud. Measure: spoofed test messages rejected at each policy stage, and legitimate mail sources that would have failed (found from reports before enforcement).

**Implementation guidelines**

- Inventory every legitimate sender (mail server, marketing tool, ticketing system) first.
- Start DMARC at p=none, read the reports, fix senders, then move to quarantine and reject.
- Rotate DKIM keys and document the process.
- Send spoofing tests only to mailboxes you control.

**Tech stack.** A lab domain (a cheap test domain or a lab DNS server such as BIND), Postfix with OpenDKIM (or a mail provider's test tenant), DMARC report parsers (parsedmarc), dig, mail-tester style checks

**Step-by-step**

1. Inventory sending sources for the lab organisation.
2. Publish SPF with all legitimate sources.
3. Set up DKIM signing and publish the key.
4. Publish DMARC at p=none with reporting.
5. Parse aggregate reports and fix failing legitimate sources.
6. Move to quarantine, then reject, testing spoofed messages at each stage.
7. Write the rollout runbook and business case.

**Deliverables.** DNS records, configuration, report analysis, test results, runbook and business case.

**Stretch goals.** Add BIMI and MTA-STS records and explain their value.

### T8-22 Risk-based vulnerability prioritisation with EPSS and KEV

*IT operations · vulnerability management · Phase 2 · Vulnerability assessment and penetration testing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An IT team faces 12,000 open vulnerabilities and patches by CVSS score alone, so it spends effort on issues nobody exploits. Build a prioritisation tool that enriches scanner findings with exploit likelihood (EPSS), known exploitation (CISA KEV), asset criticality and exposure, and produces a ranked, owner-assigned patch list with SLAs.

**Business value.** More real risk removed per hour of patching. Measure: share of known-exploited vulnerabilities in the top 100 under CVSS-only versus the new ranking, and SLA compliance tracking.

**Implementation guidelines**

- Use public data feeds and cache them; record the date of each feed.
- Combine factors in a simple, explainable score.
- Assign owners and SLAs by priority.
- Show the ranking's effect compared with CVSS alone.

**Tech stack.** Python (pandas), OpenVAS or Trivy scan exports, the FIRST EPSS data file, the CISA KEV catalogue (JSON), an asset inventory spreadsheet, a dashboard (Grafana or Power BI)

**Step-by-step**

1. Scan lab assets and export findings.
2. Build an asset inventory with criticality and internet exposure.
3. Download and join EPSS and KEV data.
4. Build the priority score and ranked list.
5. Compare with CVSS-only ranking.
6. Build the dashboard with owners, SLAs and trends.
7. Write the business case.

**Deliverables.** Repository, ranked list, comparison, dashboard and business case.

**Stretch goals.** Add automatic ticket creation for the top priorities.

### T8-23 Web application firewall tuning with ModSecurity and the OWASP Core Rule Set

*E-commerce · application protection · Phase 2 · Vulnerability assessment and penetration testing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An online store needs protection while its developers fix vulnerabilities, but its first web application firewall blocked real customers. Put ModSecurity with the OWASP Core Rule Set in front of a vulnerable lab shop, tune it with paranoia levels and exclusions so attacks are blocked and real traffic passes, and document the trade-offs.

**Business value.** Attacks blocked without losing real customers. Measure: attack payloads blocked from a test set, false positives on a replay of normal traffic, and latency added.

**Implementation guidelines**

- Start in detection-only mode and study the logs before blocking.
- Tune with targeted rule exclusions, not by turning rules off globally.
- Raise paranoia level only where needed.
- Remember a WAF is a stopgap; list the code fixes still needed.

**Tech stack.** Nginx or Apache with ModSecurity v3, OWASP Core Rule Set, OWASP Juice Shop or DVWA, a normal-traffic replay script, an attack payload set (for example from OWASP testing resources)

**Step-by-step**

1. Deploy the vulnerable app behind the WAF in detection-only mode.
2. Replay normal traffic and record false positives.
3. Run the attack set and record detections.
4. Write exclusions for false positives.
5. Switch to blocking mode and re-test both sets.
6. Measure latency added.
7. Write the tuning log and business case.

**Deliverables.** Configuration, tuning log, test results and business case.

**Stretch goals.** Add virtual patching for one specific vulnerability.

### T8-24 Active Directory attack paths and hardening lab

*Enterprise · identity security · Phase 2 · Security fundamentals, VAPT · Intermediate · 20–25 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Most ransomware attacks in companies spread through weaknesses in Microsoft Active Directory. Build a small AD lab, find attack paths to Domain Admin with BloodHound, demonstrate common attacks (Kerberoasting, password spraying, excessive privileges) inside the lab, then harden the domain and show the paths closed.

**Business value.** Ransomware cannot easily take over the whole domain. Measure: attack paths to Domain Admin before and after hardening, and attacks that still succeed after fixes.

**Implementation guidelines**

- Build the lab with deliberate but realistic misconfigurations.
- Work only inside the isolated lab.
- Map each attack to the fix and to a detection.
- Re-run BloodHound after hardening to prove the paths are closed.

**Tech stack.** Windows Server evaluation edition (domain controller), Windows client VMs, BloodHound Community Edition with SharpHound, Impacket, PingCastle (free audit), Microsoft LAPS

**Step-by-step**

1. Build a domain with users, groups, service accounts and misconfigurations.
2. Collect data with SharpHound and find paths in BloodHound.
3. Demonstrate Kerberoasting and password spraying in the lab.
4. Run a PingCastle audit.
5. Harden: tiered admin model, LAPS, strong service-account passwords, removing excessive rights.
6. Re-assess and compare.
7. Write the report and business case.

**Deliverables.** Lab build notes, before-and-after attack paths, audit reports and business case.

**Stretch goals.** Add detections for Kerberoasting in the SIEM.

### T8-25 Detecting ransomware precursors on endpoints

*Healthcare · endpoint security · Phase 2 · SOC operations and SIEM · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Ransomware rarely starts with encryption: attackers first disable backups, delete shadow copies, dump credentials and move laterally. For a hospital's Windows estate (in a lab), write and test detections for these precursor behaviours using Sysmon and Sigma rules, so attacks are stopped before files are encrypted.

**Business value.** Ransomware caught at the precursor stage, before patient systems are encrypted. Measure: precursor techniques detected in emulation, alert time after each technique, and false alerts during a day of normal activity.

**Implementation guidelines**

- Choose techniques from real ransomware reports mapped to ATT&CK.
- Write rules in Sigma so they work across SIEMs.
- Test each rule with an Atomic Red Team emulation.
- Measure false positives on normal activity before enabling alerts.

**Tech stack.** Sysmon, Windows lab VMs, Wazuh or Splunk Free, Sigma rules with sigma-cli conversion, Atomic Red Team tests, MITRE ATT&CK

**Step-by-step**

1. List 10 precursor techniques (for example shadow-copy deletion, disabling backup services, credential dumping).
2. Configure Sysmon for the needed events.
3. Write Sigma rules and convert them for the SIEM.
4. Emulate each technique with Atomic Red Team in the lab.
5. Record detection and alert time.
6. Measure false positives over a day of normal activity and tune.
7. Write the business case.

**Deliverables.** Sigma rules, test results, tuning log and business case.

**Stretch goals.** Add an automated response that isolates the host in the lab.

### T8-26 Threat modelling a fintech application

*Fintech · secure design · Phase 2 · GRC and incident response · Intermediate · 18–22 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A fintech is designing a buy-now-pay-later feature and wants security built in before code is written. Run a threat model with STRIDE on its design: data-flow diagrams, trust boundaries, threats, risk ratings and mitigations, turned into security requirements and test cases the development team can use.

**Business value.** Security issues fixed on paper, where they cost least. Measure: threats identified and rated, mitigations agreed, and security requirements turned into test cases.

**Implementation guidelines**

- Model data flows and trust boundaries accurately before listing threats.
- Rate risk consistently (for example likelihood × impact).
- Turn every mitigation into a testable requirement.
- Review the model with "developers" and "product owners".

**Tech stack.** OWASP Threat Dragon or Microsoft Threat Modeling Tool, draw.io, STRIDE, OWASP ASVS (for requirements), a spreadsheet risk register

**Step-by-step**

1. Gather the feature design with the trainer as product owner.
2. Draw data-flow diagrams with trust boundaries.
3. Identify threats per element with STRIDE.
4. Rate risks and choose mitigations.
5. Write security requirements mapped to ASVS.
6. Write test cases for each requirement.
7. Present the model and business case.

**Deliverables.** Threat model, risk register, requirements, test cases and business case.

**Stretch goals.** Add abuse cases (fraud scenarios) alongside the technical threats.

### T8-27 Personal data discovery for DPDP compliance

*Compliance · data protection · Phase 2 · Linux and scripting, GRC · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** To comply with India's DPDP Act 2023, a company must know where personal data lives, but it is spread across file shares, databases and exports nobody remembers. Build a discovery tool that scans files and databases for personal data (Aadhaar numbers, PAN, phone numbers, emails, bank details), reduces false positives with validation and produces a data inventory.

**Business value.** A reliable map of personal data, the starting point for compliance. Measure: precision and recall on a labelled test corpus, and scan speed.

**Implementation guidelines**

- Validate matches (for example the Verhoeff checksum for Aadhaar, the PAN pattern and fourth character) to cut false positives.
- Never print full matches in reports; mask them.
- Use synthetic data only.
- Report by location, data type and volume.

**Tech stack.** Python (re, pandas, file parsers for CSV, XLSX, DOCX and PDF), database connectors, the Verhoeff checksum for Aadhaar validation, a synthetic test corpus

**Step-by-step**

1. Build a synthetic corpus with planted personal data and look-alike decoys.
2. Implement detectors with validation.
3. Scan files of different formats.
4. Scan database tables by sampling columns.
5. Measure precision and recall on the labelled corpus.
6. Produce the inventory report with masking.
7. Write the business case.

**Deliverables.** Repository, test corpus, accuracy results, inventory report and business case.

**Stretch goals.** Add a scheduled scan that reports new personal-data locations.

### T8-28 API security testing against the OWASP API Top 10

*Fintech · API security · Phase 2 · Vulnerability assessment and penetration testing · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Most of a modern fintech's attack surface is its APIs, and the commonest flaws are broken authorisation, not injection. Test a deliberately vulnerable API application against the OWASP API Security Top 10 2023, confirm each finding with evidence, and write fixes developers can apply.

**Business value.** API flaws found before attackers find them. Measure: OWASP API Top 10 categories tested, vulnerabilities confirmed, and fixes verified by retest.

**Implementation guidelines**

- Map the API fully from its documentation and traffic before testing.
- Test object-level and function-level authorisation with two or more user accounts.
- Record request and response evidence for each finding.
- Give fixes in code terms.

**Tech stack.** OWASP crAPI or VAmPI (lab), Burp Suite Community, Postman, OWASP ZAP, the OWASP API Security Top 10 2023

**Step-by-step**

1. Run the lab application and map all endpoints.
2. Test broken object-level authorisation with two accounts.
3. Test authentication weaknesses and excessive data exposure.
4. Test mass assignment, rate limiting and function-level authorisation.
5. Test server-side request forgery and security misconfiguration.
6. Write findings with CVSS and fixes.
7. Retest after fixes (where the lab allows) and write the business case.

**Deliverables.** Test report, evidence and business case.

**Stretch goals.** Write automated regression tests for the authorisation flaws.

### T8-29 Cloud threat detection and automated response on AWS

*SaaS · cloud security operations · Phase 2 · Securing cloud deployments · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company would not notice if an attacker used a leaked access key to create users or mine cryptocurrency in its AWS account. Build detection and response: enable GuardDuty and CloudTrail, write custom detections for risky actions, and automate containment (disable the key, isolate the instance) with EventBridge and Lambda, with human approval for disruptive steps.

**Business value.** Attacks in the cloud account are contained in minutes. Measure: detection time and containment time for simulated attacks, and false alerts in normal use.

**Implementation guidelines**

- Simulate attacks only in your own sandbox account.
- Write detections for high-risk API calls (new access keys, disabling logging, public snapshots).
- Automate safe containment; require approval for steps that could cause outages.
- Keep evidence (snapshots, logs) before changing anything.

**Tech stack.** AWS CloudTrail, Amazon GuardDuty (trial), Amazon EventBridge, AWS Lambda, Amazon SNS, CloudWatch Logs Insights, Stratus Red Team (attack simulation in your own account)

**Step-by-step**

1. Enable CloudTrail, GuardDuty and log storage with protection.
2. Write EventBridge rules for risky actions.
3. Build Lambda responders for key disabling and instance isolation.
4. Add notifications and an approval step.
5. Simulate attacks with Stratus Red Team.
6. Measure detection and containment times.
7. Write the runbook and business case.

**Deliverables.** Rules, responders, simulation results, runbook and business case.

**Stretch goals.** Add a weekly report of risky actions by user.

### T8-30 Kubernetes hardening and runtime detection

*SaaS · container security · Phase 2 · Securing cloud deployments · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company runs its services on Kubernetes with default settings: containers run as root, any pod can talk to any other, and nobody would notice a shell opened inside a container. Harden a cluster against the CIS benchmark and pod security standards, add network policies, and detect suspicious runtime behaviour with Falco.

**Business value.** A smaller attack surface and early warning of container compromise. Measure: kube-bench findings before and after, blocked insecure deployments, and runtime attacks detected in simulation.

**Implementation guidelines**

- Apply the restricted pod security standard to application namespaces.
- Default-deny network traffic, then allow only what is needed.
- Run workloads as non-root with read-only file systems where possible.
- Tune Falco rules to cut noise.

**Tech stack.** kind or k3d, kube-bench, Pod Security Admission, Kubernetes NetworkPolicies (with Calico or Cilium), Falco, Trivy (cluster scan)

**Step-by-step**

1. Deploy a demo application on a default cluster.
2. Run kube-bench and Trivy and record findings.
3. Apply pod security standards and fix the workloads.
4. Add default-deny network policies and allow-lists.
5. Install Falco and simulate attacks (shell in container, reading secrets, unexpected outbound connection).
6. Re-run the scans and record the results.
7. Write the business case.

**Deliverables.** Manifests, policies, scan results before and after, detection evidence and business case.

**Stretch goals.** Add admission policies with Kyverno that block insecure manifests.

### T8-31 Malware triage in an isolated lab

*SOC · threat analysis · Phase 2 · SOC operations and SIEM · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** SOC analysts must decide quickly whether a suspicious file is malicious and what it does. Using trainer-supplied training samples in an isolated sandbox, perform static and dynamic triage, extract indicators of compromise and behaviour, map behaviour to MITRE ATT&CK and write detection rules.

**Business value.** Faster, more confident decisions on suspicious files, and detections for the whole estate. Measure: samples triaged, indicators extracted, and YARA and SIEM rules that detect the samples without false positives on clean files.

**Implementation guidelines**

- Handle samples only inside the isolated lab, as instructed by the trainer.
- Use static analysis first and dynamic analysis only in the sandbox.
- Record hashes, indicators and behaviour consistently.
- Test YARA rules against clean files to avoid false positives.

**Tech stack.** An isolated analysis VM with no network bridge (FLARE-VM or REMnux), PE-bear or pestudio, strings, Process Monitor, Wireshark, YARA, a local sandbox (for example CAPE) if available

**Step-by-step**

1. Set up the analysis lab and snapshot it.
2. Perform static analysis: hashes, strings, imports, packing.
3. Run samples in the sandbox and record process, file, registry and network behaviour.
4. Extract indicators and map behaviour to ATT&CK.
5. Write YARA rules and SIEM detections.
6. Test rules against samples and clean files.
7. Write the triage reports and business case.

**Deliverables.** Triage reports, YARA rules, detections, test results and business case.

**Stretch goals.** Write a short intelligence brief for non-technical managers.

### T8-32 Digital forensics investigation of a compromised host

*Incident response · forensics · Phase 2 · GRC and incident response · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** After a suspected breach, a company needs to know what the attacker did, what data was taken and whether the evidence would stand up. Investigate trainer-supplied disk and memory images of a compromised machine, build a timeline, identify the attack chain and write a report suitable for management and legal review.

**Business value.** Clear answers about the breach that support regulatory reporting and recovery decisions. Measure: attack-chain steps identified with evidence, timeline accuracy against the scenario answer key, and chain-of-custody completeness.

**Implementation guidelines**

- Verify image hashes before and after analysis and keep a chain-of-custody record.
- Work on copies only.
- Support every conclusion with artefacts.
- Separate facts from interpretation in the report.

**Tech stack.** Autopsy, Volatility 3, The Sleuth Kit, plaso (log2timeline), KAPE (optional), trainer-supplied images (for example from public forensics training challenges)

**Step-by-step**

1. Record hashes and chain of custody.
2. Analyse memory: processes, network connections, injected code.
3. Analyse the disk: file system timeline, registry, browser history, logs.
4. Build a super-timeline with plaso.
5. Reconstruct the attack chain and map it to ATT&CK.
6. Determine data accessed or exfiltrated.
7. Write the forensic report and business case.

**Deliverables.** Case notes, timeline, forensic report and business case.

**Stretch goals.** Prepare a one-page summary for CERT-In reporting.

### T8-33 Zero-trust access to internal applications

*Enterprise · access security · Phase 2 · Securing cloud deployments · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company gives remote staff a VPN that opens the whole internal network, so one stolen password exposes everything. Replace it, for a set of internal web apps, with zero-trust access: an identity-aware proxy that checks identity, MFA and group membership for each application, with per-app policies and full access logs.

**Business value.** A stolen password no longer exposes the whole network, and access is auditable. Measure: applications reachable without authentication (target 0), policy tests passed, and the time to revoke a user's access.

**Implementation guidelines**

- Remove direct network access to the apps; only the proxy can reach them.
- Define per-application policies by group and require MFA.
- Log every access decision.
- Test revocation and session expiry.

**Tech stack.** An identity provider (Keycloak or a free-tier IdP) with MFA, an identity-aware proxy (Pomerium or oauth2-proxy), Docker, internal demo apps, a SIEM for logs

**Step-by-step**

1. Deploy three internal demo apps with no public access.
2. Set up the identity provider with groups and MFA.
3. Deploy the proxy and write per-app policies.
4. Test allowed and denied access for several users.
5. Send access logs to the SIEM and build a report.
6. Test revocation and session expiry.
7. Write the business case.

**Deliverables.** Configuration, policy tests, logs, report and business case.

**Stretch goals.** Add device posture checks (a certificate on managed devices).

### T8-34 SOAR playbooks for phishing triage

*SOC · automation · Phase 2 · SOC operations and SIEM · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A SOC receives hundreds of reported phishing emails a week and each takes an analyst 20 minutes. Automate triage with a security orchestration (SOAR) playbook: parse the reported email, extract and enrich indicators, check reputation, search for other recipients, score it, and either close it or escalate it with all evidence attached.

**Business value.** Analysts spend time only on real threats, and response is faster. Measure on a test set of reported emails: triage time per email, correct classifications, and emails needing an analyst.

**Implementation guidelines**

- Keep a human decision for blocking and user-facing actions.
- Defang and safely handle URLs and attachments.
- Log every automated step for review.
- Measure against a labelled set.

**Tech stack.** Shuffle (open-source SOAR) or TheHive with Cortex, Python, a lab mailbox, offline or rate-limited reputation lookups, the lab SIEM

**Step-by-step**

1. Build a labelled set of 50 reported emails (phishing, spam, legitimate).
2. Build the playbook: parse, extract, enrich.
3. Add the scoring logic and thresholds.
4. Add the search for other recipients and the case creation.
5. Add analyst approval for blocking actions.
6. Run the test set and measure.
7. Write the business case.

**Deliverables.** Playbook export, scripts, test results and business case.

**Stretch goals.** Add automatic feedback to the user who reported the email.

### T8-35 Adversary emulation with MITRE Caldera

*Enterprise · purple teaming · Phase 2 · Vulnerability assessment and penetration testing · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company has bought security tools but does not know which attacker techniques it would actually detect. Run an adversary emulation exercise in a lab with MITRE Caldera: emulate a realistic threat group's techniques, record which were detected, blocked or missed, and close the gaps with the defence team.

**Business value.** Evidence of real detection coverage, and the gaps closed. Measure: ATT&CK techniques emulated, detected, blocked and missed, before and after the improvements.

**Implementation guidelines**

- Choose techniques from a threat group relevant to the industry, from public reports.
- Agree scope and timing with the "blue team".
- Record results per technique in a coverage matrix.
- Retest after each improvement.

**Tech stack.** MITRE Caldera, Windows and Linux lab VMs, the lab SIEM and endpoint tooling, ATT&CK Navigator

**Step-by-step**

1. Select the threat group and techniques.
2. Set up Caldera agents on lab machines.
3. Run the operation and record results.
4. Compare with SIEM and endpoint alerts.
5. Build the coverage matrix in ATT&CK Navigator.
6. Work with the blue team to add detections, then retest.
7. Write the report and business case.

**Deliverables.** Operation plan, coverage matrices before and after, report and business case.

**Stretch goals.** Automate the emulation to run monthly.

### T8-36 Security controls for an LLM-powered support bot

*AI security · customer service · Phase 2 · AI-Assisted Engineering: AI log triage and the security of AI agents · Advanced · 25–35 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A bank is about to launch an AI support assistant that reads customer account data and can raise service requests. Threat-model it against the OWASP Top 10 for LLM Applications, then build and test controls: input and output filtering, least-privilege tools, data access checks outside the model, human approval for actions and monitoring.

**Business value.** An AI assistant that can be launched without leaking data or being turned against the bank. Measure: attacks from a red-team set blocked before and after controls, legitimate requests wrongly blocked, and data-leak tests passed.

**Implementation guidelines**

- Enforce authorisation in code before data reaches the model; never rely on the prompt alone.
- Treat retrieved documents and tool outputs as untrusted input.
- Give the bot only the tools it needs, with narrow permissions.
- Log prompts and actions for monitoring, with personal data masked.

**Tech stack.** A trainer-provided LLM support bot (Python), an LLM API, the OWASP Top 10 for LLM Applications 2025, a guardrail library or custom filters, Microsoft Presidio, pytest

**Step-by-step**

1. Threat-model the bot with the OWASP LLM Top 10.
2. Build a red-team test set of 60 attacks and 60 legitimate requests.
3. Measure the baseline.
4. Implement controls: access checks, tool limits, input and output filters, approval for actions.
5. Re-run the tests and record the results.
6. Add monitoring and alerts for suspicious sessions.
7. Write the business case.

**Deliverables.** Threat model, controls, test results before and after, and business case.

**Stretch goals.** Add canary tokens in documents to detect data exfiltration attempts.

### T8-37 ISO 27001 readiness programme for a SaaS start-up

*SaaS · governance, risk and compliance · Capstone · Cybersecurity · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A Bengaluru SaaS start-up is losing enterprise deals because buyers ask for ISO/IEC 27001 certification. Act as its security consultants: define the scope, run a risk assessment, write the key policies, choose Annex A controls (Statement of Applicability), implement a set of technical controls in its cloud account, and run an internal audit ready for certification.

**Business value.** Faster enterprise sales with certification in reach. Measure: controls implemented with evidence, internal-audit findings and their closure, and the readiness gap remaining.

**Implementation guidelines**

- Keep scope tight and realistic.
- Base control choices on the risk assessment.
- Collect evidence for every control as you go.
- Write policies people will follow, not long copies of templates.

**Tech stack.** ISO/IEC 27001:2022 and 27002, a risk register and SoA spreadsheet, policy templates, AWS or Azure (CloudTrail or Activity Log, IAM, encryption, backups), a ticketing tool for findings

**Step-by-step**

1. Define the ISMS scope and context with the trainer as the CEO.
2. Build the asset inventory and risk assessment.
3. Write the Statement of Applicability.
4. Write the core policies (access control, incident response, supplier security, backup).
5. Implement technical controls in the cloud account and collect evidence.
6. Run an internal audit and track findings to closure.
7. Present the readiness report and business case.

**Deliverables.** Scope, risk register, SoA, policies, evidence pack, audit report and presentation.

**Stretch goals.** Map the controls to SOC 2 to show the overlap.

### T8-38 Ransomware resilience programme for a hospital

*Healthcare · cyber resilience · Capstone · Cybersecurity · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Hospitals are frequent ransomware targets, and downtime harms patients. For a lab model of a hospital network, build ransomware resilience: network segmentation for clinical systems, immutable backups with tested restores, detection of precursors, an incident response plan with clinical downtime procedures, and a full-scale exercise.

**Business value.** Faster recovery and less disruption to patient care if ransomware strikes. Measure in the exercise: time to detect, time to contain, systems restored within target times, and gaps found.

**Implementation guidelines**

- Prioritise systems by clinical impact.
- Make backups immutable and test restores regularly.
- Segment the network so one infected machine cannot reach everything.
- Include clinical staff procedures in the plan, not only IT steps.

**Tech stack.** Lab VMs (Windows and Linux), pfSense or OPNsense (segmentation), backup software with immutability (for example restic to object storage with object lock), the lab SIEM, Sysmon, Atomic Red Team

**Step-by-step**

1. Model the hospital's systems and rank them by clinical impact.
2. Design and build network segmentation.
3. Set up immutable backups and test restores.
4. Deploy precursor detections.
5. Write the incident response plan and downtime procedures.
6. Run a full exercise with emulated ransomware behaviour (no real malware) and restore.
7. Present results and the business case.

**Deliverables.** Architecture, configurations, plans, exercise report and presentation.

**Stretch goals.** Add a tabletop session for hospital leadership with decision points.

### T8-39 Security assessment of a fintech platform

*Fintech · security assurance · Capstone · Cybersecurity · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A fintech start-up must give a partner bank a security assessment report before integration. Assess its lab platform end to end: web application, APIs, cloud configuration and a simple Android app, with risk-rated findings, an executive summary for the bank and a remediation plan with retest.

**Business value.** The bank partnership goes ahead with known, managed risks. Measure: scope covered, findings by severity, findings fixed and verified at retest.

**Implementation guidelines**

- Agree scope, rules of engagement and contacts in writing.
- Rate findings with CVSS and business impact.
- Write for two audiences: executives and engineers.
- Retest fixes and issue a retest report.

**Tech stack.** Burp Suite Community, OWASP ZAP, Postman, MobSF (mobile static and dynamic analysis), Prowler or ScoutSuite, a trainer-built lab platform, a report template

**Step-by-step**

1. Write the scoping document and rules of engagement.
2. Assess the web application and APIs.
3. Assess the cloud configuration.
4. Assess the Android app with MobSF and manual checks.
5. Rate findings and write the report.
6. Debrief the client and agree the remediation plan.
7. Retest and present the final status and business case.

**Deliverables.** Scoping document, assessment report, retest report and presentation.

**Stretch goals.** Map findings to the bank's third-party security requirements.

### T8-40 Detection engineering programme with detections as code

*Enterprise SOC · detection engineering · Capstone · Cybersecurity · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A SOC's detection rules were written by different people over years, nobody knows which still work, and coverage of attacker techniques is unknown. Build a detection-engineering programme: rules as code in Git with review, automated testing against emulated attacks, ATT&CK coverage tracking, tuning metrics and a backlog driven by threat intelligence.

**Business value.** Detections that are known to work, with coverage that improves every month. Measure: rules with passing tests, ATT&CK coverage before and after, false-positive rate per rule, and time from new threat report to deployed detection.

**Implementation guidelines**

- Treat each detection like code: version control, review, tests and changelog.
- Test every rule automatically against an emulation and against normal activity.
- Track coverage and noise per rule.
- Prioritise the backlog with threat intelligence relevant to the industry.

**Tech stack.** Sigma rules in Git, sigma-cli, the lab SIEM (Wazuh, Splunk or Sentinel), Atomic Red Team, GitHub Actions, ATT&CK Navigator

**Step-by-step**

1. Audit existing rules and build the baseline coverage map.
2. Set up the repository, rule format and review process.
3. Build the CI pipeline: lint, convert, deploy to a test SIEM, run emulations, check alerts.
4. Write or fix 20 rules with tests.
5. Measure noise on normal activity and tune.
6. Turn two recent public threat reports into new detections and time it.
7. Present the programme and business case.

**Deliverables.** Rule repository, pipeline, coverage maps, metrics and presentation.

**Stretch goals.** Add a monthly detection-health report.

## T9 Python Backend & AI Applications

Cloud: AWS (default) · 30 h.

> Cloud deployment uses AWS by default. Projects that call an LLM need an API key with a spending limit set by the trainer. Use public or synthetic data only; never send real personal data to an external model.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T9-21 | Invoice OCR and validation pipeline | Finance operations · accounts payable | Intermediate | 18–22 h |
| T9-22 | Multi-tenant appointment booking API for clinics | Healthcare · SaaS | Intermediate | 18–22 h |
| T9-23 | Customer support ticket classifier and router | E-commerce · customer support | Intermediate | 18–22 h |
| T9-24 | Product data enrichment from supplier catalogues | Retail · catalogue operations | Intermediate | 18–22 h |
| T9-25 | Demand-driven staff rostering for a retail chain | Retail · workforce management | Intermediate | 18–22 h |
| T9-26 | Webhook and event integration service for payments | Fintech · payment integrations | Intermediate | 18–22 h |
| T9-27 | Real estate listing quality checker | Real estate · marketplaces | Intermediate | 18–22 h |
| T9-28 | Contract review assistant with clause extraction | Legal · contract management | Advanced | 30–40 h |
| T9-29 | Recommendation engine for a food delivery app | Food delivery · personalisation | Advanced | 30–40 h |
| T9-30 | Fraud scoring service for UPI transactions | Fintech · fraud prevention | Advanced | 30–40 h |
| T9-31 | Document workflow automation for insurance claims | Insurance · claims processing | Advanced | 30–40 h |
| T9-32 | Event-driven order pipeline on AWS with SQS and Lambda | D2C retail · order processing | Advanced | 30–40 h |
| T9-33 | Semantic search for an e-commerce catalogue | E-commerce · product discovery | Advanced | 30–40 h |
| T9-34 | Data platform API with caching, rate limits and usage billing | Data products · API business | Advanced | 30–40 h |
| T9-35 | Observability and reliability for a Python service | SaaS · site reliability | Advanced | 30–40 h |
| T9-36 | Agentic back-office assistant for an MSME | MSME · business operations | Advanced | 30–40 h |
| T9-37 | Supply chain control tower for a manufacturer | Manufacturing · supply chain | Capstone | 60–80 h |
| T9-38 | Lending platform with automated underwriting | NBFC · digital lending | Capstone | 60–80 h |
| T9-39 | Hospital revenue cycle assistant | Healthcare · revenue cycle management | Capstone | 60–80 h |
| T9-40 | Field sales intelligence app for an FMCG company | FMCG · sales | Capstone | 60–80 h |

### T9-21 Invoice OCR and validation pipeline

*Finance operations · accounts payable · Phase 2 · LLM API integration and RAG basics · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An accounts-payable team types data from 3,000 supplier invoices a month into its ERP, with frequent errors in GSTIN, amounts and tax. Build a service that extracts fields from scanned and digital invoices, validates them (GSTIN format and checksum, totals equal line sums plus tax, duplicate invoice numbers) and sends only doubtful invoices to a person.

**Business value.** Less manual data entry and fewer payment errors. Measure on a labelled set of 100 synthetic invoices: field accuracy, share processed with no human touch, and errors caught by validation.

**Implementation guidelines**

- Use rule-based checks after extraction; never trust extracted numbers without validation.
- Store a confidence score per field and route low-confidence invoices to review.
- Keep the original file and an audit trail of corrections.
- Generate synthetic invoices; no real supplier data.

**Tech stack.** Python, FastAPI, pdfplumber, Tesseract OCR (or an LLM vision API), Pydantic, PostgreSQL, a small review UI (Streamlit)

**Step-by-step**

1. Generate 100 synthetic invoices in several layouts, with a labelled answer key.
2. Build extraction for digital PDFs, then OCR for scans.
3. Map fields into a Pydantic model.
4. Add validation rules and duplicate checks.
5. Build the review UI for low-confidence invoices.
6. Measure accuracy and straight-through processing rate.
7. Write the business case.

**Deliverables.** Repository, labelled test set, accuracy report, review UI and business case.

**Stretch goals.** Learn from corrections by storing supplier-specific layout hints.

### T9-22 Multi-tenant appointment booking API for clinics

*Healthcare · SaaS · Phase 2 · REST, authentication and ORM in depth · Intermediate · 18–22 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A small SaaS start-up wants to sell online booking to 200 clinics from one system, with each clinic's data kept strictly apart. Build a multi-tenant Django REST API with doctor schedules, slot generation, booking without double-booking, cancellations, and tenant-scoped roles for admins, doctors and receptionists.

**Business value.** One product serving many clinics with no data leaks between them. Measure: tenant-isolation tests passed, double bookings under concurrent load (target 0), and time to onboard a new clinic.

**Implementation guidelines**

- Choose an isolation model (schema per tenant or shared schema) and justify it.
- Enforce tenant scoping in one place, not in every view.
- Prevent double booking with a database constraint, not only application checks.
- Write isolation tests that try to read other tenants' data.

**Tech stack.** Django, Django REST Framework, PostgreSQL, django-tenants or a tenant column with row-level security, pytest, Locust

**Step-by-step**

1. Design the tenancy model and the data model.
2. Build tenant onboarding and roles.
3. Build schedules and slot generation.
4. Build booking and cancellation with constraints.
5. Write isolation and concurrency tests.
6. Load-test booking.
7. Write the business case.

**Deliverables.** Repository, API documentation, test results and business case.

**Stretch goals.** Add WhatsApp-style reminders through a provider sandbox.

### T9-23 Customer support ticket classifier and router

*E-commerce · customer support · Phase 2 · LLM API integration and RAG basics · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An e-commerce support desk gets 5,000 tickets a day, and agents spend time reading and reassigning tickets sent to the wrong team. Build a service that classifies tickets by category, urgency and sentiment, routes them, and compares a classic ML model with an LLM on accuracy, speed and cost.

**Business value.** Tickets reach the right team first time, and urgent cases are seen sooner. Measure on a labelled set: routing accuracy, urgent-ticket recall, and cost per 1,000 tickets for each approach.

**Implementation guidelines**

- Build a strong cheap baseline before trying an LLM.
- Compare approaches on the same held-out set.
- Report cost and latency, not only accuracy.
- Send low-confidence tickets to a general queue.

**Tech stack.** Python, scikit-learn (TF-IDF with logistic regression), an LLM API, FastAPI, a public support-ticket dataset or a synthetic one, pandas

**Step-by-step**

1. Prepare and label the dataset; split it.
2. Train the classic baseline.
3. Build the LLM classifier with a structured output schema.
4. Evaluate both on accuracy, recall for urgent tickets, cost and latency.
5. Choose the approach (or a combination) and explain why.
6. Wrap it in an API with confidence-based routing.
7. Write the business case.

**Deliverables.** Repository, evaluation report, API and business case.

**Stretch goals.** Add drafting of a suggested first reply for agents.

### T9-24 Product data enrichment from supplier catalogues

*Retail · catalogue operations · Phase 2 · Async tasks and testing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An online retailer receives supplier catalogues as messy spreadsheets: inconsistent sizes, units, colours and categories, and duplicate products. Build a pipeline that cleans, normalises and deduplicates products, maps them to the retailer's category tree, and publishes clean records with a quality report per supplier.

**Business value.** Products go live faster and customers find them in search. Measure: products normalised automatically, duplicates found, and time from catalogue receipt to listing.

**Implementation guidelines**

- Write normalisation rules (units, sizes, colours) as tested functions.
- Use fuzzy matching with thresholds and send borderline matches for review.
- Produce a per-supplier quality report to send back to suppliers.
- Process large files in background jobs.

**Tech stack.** Python, pandas, rapidfuzz (fuzzy matching), Celery with Redis, PostgreSQL, Pydantic, pytest

**Step-by-step**

1. Create messy sample catalogues from three "suppliers".
2. Write normalisation functions with tests.
3. Build deduplication with fuzzy matching.
4. Map products to categories (rules first, then an optional LLM fallback).
5. Run the pipeline as background jobs.
6. Generate quality reports.
7. Write the business case.

**Deliverables.** Repository, sample data, quality reports and business case.

**Stretch goals.** Add image deduplication with perceptual hashing.

### T9-25 Demand-driven staff rostering for a retail chain

*Retail · workforce management · Phase 2 · Async tasks and testing · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A retail chain rosters staff by habit, so stores are crowded with staff in quiet hours and short in peak hours. Build a rostering service that forecasts hourly footfall from history and builds weekly rosters meeting demand while respecting labour rules (maximum hours, rest periods, availability), using an optimisation solver.

**Business value.** Better service in peak hours without higher wage cost. Measure on simulated data: understaffed hours, overstaffed hours and total hours compared with a fixed roster.

**Implementation guidelines**

- Keep forecasting and rostering as separate steps.
- Model labour rules as hard constraints and preferences as soft ones.
- Compare with a simple fixed roster as the baseline.
- Explain why a roster looks the way it does.

**Tech stack.** Python, pandas, statsmodels or Prophet (forecasting), Google OR-Tools (CP-SAT), FastAPI, PostgreSQL

**Step-by-step**

1. Simulate a year of hourly footfall with seasonality and festivals.
2. Build and validate the forecast.
3. Convert forecast footfall into staff needed per hour.
4. Model rostering in OR-Tools with constraints.
5. Compare with the fixed roster.
6. Expose rosters through an API.
7. Write the business case.

**Deliverables.** Repository, forecast evaluation, roster comparison and business case.

**Stretch goals.** Add shift-swap requests with automatic re-optimisation.

### T9-26 Webhook and event integration service for payments

*Fintech · payment integrations · Phase 2 · REST, authentication and ORM in depth · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A subscription business loses revenue when payment gateway webhooks are missed or processed twice, leaving subscriptions active without payment or customers charged without access. Build a service that receives gateway webhooks securely (signature check), processes them idempotently, reconciles daily with the gateway's API and alerts on mismatches.

**Business value.** No lost or double-processed payments. Measure in tests: duplicate and out-of-order webhooks handled correctly, and mismatches found by reconciliation.

**Implementation guidelines**

- Verify every webhook signature and reject the rest.
- Store events first, then process them, so nothing is lost.
- Make processing idempotent by event ID.
- Reconcile against the gateway daily and alert on differences.

**Tech stack.** Python, FastAPI, PostgreSQL, Celery or RQ, a payment gateway test mode (Razorpay or Stripe), pytest, ngrok-style tunnelling for local testing

**Step-by-step**

1. Set up a gateway test account and subscription plans.
2. Build the webhook endpoint with signature checks.
3. Store and process events idempotently.
4. Handle out-of-order events with a state machine.
5. Build daily reconciliation and alerts.
6. Test with replayed, duplicated and out-of-order events.
7. Write the business case.

**Deliverables.** Repository, test results, reconciliation report and business case.

**Stretch goals.** Add dunning: retry failed payments and notify customers.

### T9-27 Real estate listing quality checker

*Real estate · marketplaces · Phase 2 · LLM API integration and RAG basics · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A property portal loses buyer trust because of bad listings: wrong prices, missing details, duplicate posts and photos that do not match. Build a checker that scores listings for completeness, flags suspicious prices against locality medians, finds duplicates, and uses an LLM to check that the description matches the structured fields.

**Business value.** Better listings and more buyer enquiries. Measure on a synthetic listing set: bad listings caught, false flags, and checking time per listing.

**Implementation guidelines**

- Use statistics for price checks (for example distance from the locality median per square foot).
- Use the LLM only for checks rules cannot do, and log its reasons.
- Give sellers specific, fixable feedback.
- Measure precision so honest sellers are not annoyed.

**Tech stack.** Python, pandas, FastAPI, PostgreSQL, rapidfuzz, an LLM API with structured output, a synthetic listings dataset

**Step-by-step**

1. Generate listings with planted problems.
2. Build completeness scoring.
3. Build price anomaly detection by locality.
4. Build duplicate detection.
5. Add the LLM description-versus-fields check.
6. Evaluate on the labelled set and tune.
7. Write the business case.

**Deliverables.** Repository, evaluation, sample seller feedback and business case.

**Stretch goals.** Add photo duplicate detection with perceptual hashing.

### T9-28 Contract review assistant with clause extraction

*Legal · contract management · Phase 2 · LLM API integration and RAG basics · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company's legal team reviews hundreds of vendor contracts a year, checking the same clauses each time: liability caps, termination, payment terms, data protection. Build an assistant that extracts key clauses from contracts, compares them with the company's playbook, flags deviations with the exact text and suggests fallback wording, with a lawyer making every decision.

**Business value.** Faster contract review with consistent risk checks. Measure on a set of public or synthetic contracts: clause extraction accuracy, deviations correctly flagged, and review time saved in a timed trial.

**Implementation guidelines**

- Always quote the exact clause text and its location.
- Compare with a written playbook, not the model's opinion.
- Make it clear the output is a draft for a lawyer.
- Evaluate against a labelled set, not a few good examples.

**Tech stack.** Python, FastAPI, an LLM API, pgvector or Chroma, PyMuPDF, a public contract dataset (for example CUAD) or synthetic contracts, a review UI

**Step-by-step**

1. Write the playbook with standard positions and fallbacks.
2. Build document parsing with section structure.
3. Extract clauses with structured outputs and citations.
4. Compare each clause with the playbook and flag deviations.
5. Build the review UI with accept and reject actions.
6. Evaluate on the labelled set.
7. Write the business case.

**Deliverables.** Repository, playbook, evaluation and business case.

**Stretch goals.** Add a redline export to Word with suggested changes.

### T9-29 Recommendation engine for a food delivery app

*Food delivery · personalisation · Phase 2 · Async tasks and testing · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A food delivery app shows the same restaurants to everyone, so users scroll and leave. Build a recommendation service: candidate generation (collaborative filtering and popular-nearby), ranking with features such as time of day and past cuisine, a cold-start strategy, and an offline evaluation plus a simulated A/B test.

**Business value.** More orders from the home screen. Measure offline: recall and NDCG against popularity baseline; in the simulated A/B test: click-through and order conversion.

**Implementation guidelines**

- Split data by time to avoid leaking the future.
- Always compare with a popularity baseline.
- Serve recommendations within a latency budget (for example 100 ms).
- Handle new users and new restaurants explicitly.

**Tech stack.** Python, pandas, implicit or LightFM (collaborative filtering), LightGBM (ranking), FastAPI, Redis (feature and result cache), a public or synthetic order dataset

**Step-by-step**

1. Prepare order data with a time-based split.
2. Build the popularity baseline.
3. Build collaborative filtering candidates.
4. Build the ranking model with contextual features.
5. Evaluate offline and compare.
6. Serve through an API with caching and measure latency.
7. Simulate an A/B test and write the business case.

**Deliverables.** Repository, offline evaluation, API, simulated test results and business case.

**Stretch goals.** Add diversity so the list is not all one cuisine.

### T9-30 Fraud scoring service for UPI transactions

*Fintech · fraud prevention · Phase 2 · Async tasks and testing · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A payments app must score each UPI transaction for fraud in under 100 milliseconds, using behaviour such as new payee, unusual amount, new device and rapid repeat transfers. Build a scoring service with real-time features from Redis, a gradient-boosted model trained on synthetic data, rule overrides, explanations and a feedback loop from investigated cases.

**Business value.** Fraud stopped without blocking genuine payments. Measure: fraud caught at a fixed false-positive rate, latency at the 99th percentile, and the effect of rule overrides.

**Implementation guidelines**

- Build velocity features (counts and sums over windows) in Redis.
- Evaluate with precision-recall, not accuracy, because fraud is rare.
- Return top reasons with each score for investigators.
- Keep rules for known patterns alongside the model.

**Tech stack.** Python, FastAPI, Redis, LightGBM, SHAP, a synthetic transaction generator (for example based on PaySim), Locust

**Step-by-step**

1. Generate synthetic transactions with planted fraud patterns.
2. Engineer features and train the model with a time-based split.
3. Build real-time features in Redis.
4. Build the scoring API with rules and explanations.
5. Load-test and measure latency.
6. Build the feedback loop for investigated cases.
7. Write the business case.

**Deliverables.** Repository, model report, latency results and business case.

**Stretch goals.** Add drift monitoring on feature distributions.

### T9-31 Document workflow automation for insurance claims

*Insurance · claims processing · Phase 2 · Async tasks and testing · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A health insurer's claims team handles hospital bills, discharge summaries and prescriptions by hand. Build a workflow service that classifies uploaded documents, extracts key fields, checks them against the policy (sum insured, waiting periods, room-rent limits), calculates the payable amount with reasons, and queues exceptions for an assessor.

**Business value.** Faster claim settlement and consistent decisions. Measure on synthetic claims: documents correctly classified, fields correctly extracted, payable-amount accuracy, and share settled without exceptions.

**Implementation guidelines**

- Keep policy rules in code with tests, separate from extraction.
- Show the assessor every deduction and its reason.
- Use synthetic claims and policies only.
- Make every step auditable.

**Tech stack.** Python, FastAPI, Celery, PostgreSQL, an LLM API or OCR for extraction, a rules engine (plain Python or durable-rules), AWS S3 for documents

**Step-by-step**

1. Write synthetic policies and claims with document sets.
2. Build document classification.
3. Build field extraction with confidence scores.
4. Implement policy rules and the payable calculation.
5. Build the exception queue and assessor view.
6. Evaluate end to end on the claim set.
7. Write the business case.

**Deliverables.** Repository, rules with tests, evaluation and business case.

**Stretch goals.** Add fraud signals such as duplicate bills across claims.

### T9-32 Event-driven order pipeline on AWS with SQS and Lambda

*D2C retail · order processing · Phase 2 · Cloud Deployment Essentials (AWS default) · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A direct-to-consumer brand's orders slow down and fail during sales because one service does everything in sequence. Rebuild order processing as event-driven steps on AWS (validate, reserve stock, charge payment, notify, hand to courier) with queues, retries, dead-letter queues and a step workflow, and show that it handles a sale spike.

**Business value.** No lost orders during sales, and each step scales on its own. Measure: orders processed per minute in a load test, failures retried successfully, and messages in dead-letter queues (with a replay process).

**Implementation guidelines**

- Make every handler idempotent.
- Use dead-letter queues and a documented replay process.
- Use a Step Functions workflow for steps that need compensation (release stock if payment fails).
- Set budget alerts and tear down after testing.

**Tech stack.** Python, AWS Lambda, Amazon SQS, Amazon SNS or EventBridge, AWS Step Functions, DynamoDB, AWS SAM or CDK, Locust

**Step-by-step**

1. Design the event flow and the compensation steps.
2. Build handlers as Lambda functions.
3. Connect them with SQS, SNS or EventBridge.
4. Build the Step Functions workflow for the order saga.
5. Deploy with SAM or CDK.
6. Load-test with a simulated sale and inject failures.
7. Write the business case.

**Deliverables.** Repository, infrastructure code, load-test results and business case.

**Stretch goals.** Add tracing with AWS X-Ray across the whole flow.

### T9-33 Semantic search for an e-commerce catalogue

*E-commerce · product discovery · Phase 2 · LLM API integration and RAG basics · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Shoppers search with words like "office shoes that don't hurt" and get no results because keyword search needs exact terms. Build hybrid search combining keyword (BM25) and vector search, with re-ranking, filters (price, size, brand) and query understanding, evaluated against keyword search alone.

**Business value.** More searches end in a product view and fewer return nothing. Measure on a labelled query set: zero-result rate, NDCG at 10, and latency.

**Implementation guidelines**

- Build a labelled query set (queries with relevant products) before tuning.
- Combine keyword and vector results (for example reciprocal rank fusion).
- Keep filters exact while ranking is semantic.
- Measure latency and set a budget.

**Tech stack.** Python, OpenSearch or PostgreSQL with pgvector and full-text search, an open embedding model (sentence-transformers), a cross-encoder re-ranker, FastAPI, a public product dataset

**Step-by-step**

1. Load and clean the product dataset.
2. Build keyword search and measure the baseline.
3. Add embeddings and vector search.
4. Combine with rank fusion and add re-ranking.
5. Add query understanding for filters (for example "under 2000").
6. Evaluate and tune on the labelled set.
7. Write the business case.

**Deliverables.** Repository, labelled queries, evaluation and business case.

**Stretch goals.** Add spelling correction and Hindi-English mixed queries.

### T9-34 Data platform API with caching, rate limits and usage billing

*Data products · API business · Phase 2 · REST, authentication and ORM in depth · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company sells commodity price data to traders and wants to turn it into a paid API. Build the API product: API keys and plans, per-plan rate limits, caching for heavy queries, usage metering, monthly invoices, and a developer portal with documentation and examples.

**Business value.** A new revenue line from existing data. Measure: requests served from cache, latency at the 95th percentile, and correct usage counts and invoices in tests.

**Implementation guidelines**

- Implement rate limiting with a token bucket in Redis.
- Meter usage reliably and reconcile counts.
- Version the API from day one.
- Document with runnable examples.

**Tech stack.** Python, FastAPI, PostgreSQL (TimescaleDB optional), Redis (cache and rate limits), Celery (invoices), MkDocs or the OpenAPI UI for the portal, Locust

**Step-by-step**

1. Load or simulate price data.
2. Build the API endpoints with versioning.
3. Add API keys, plans and rate limits.
4. Add caching and measure the effect.
5. Build usage metering and monthly invoices.
6. Build the developer portal.
7. Load-test and write the business case.

**Deliverables.** Repository, portal, load-test results and business case.

**Stretch goals.** Add a Python client library published to TestPyPI.

### T9-35 Observability and reliability for a Python service

*SaaS · site reliability · Phase 2 · Async tasks and testing · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company's Python API has occasional slowdowns and errors that customers notice before engineers do. Add full observability (structured logs, metrics, traces) with OpenTelemetry, define SLOs with error budgets, set alerts that matter, and use the data to find and fix two real performance problems.

**Business value.** Problems are found before customers complain and fixed faster. Measure: time to detect injected faults, time to find the cause, and latency before and after the fixes.

**Implementation guidelines**

- Use structured logs with request IDs that link to traces.
- Define SLOs from the user's view (latency and success rate).
- Alert on symptoms (SLO burn), not on every metric.
- Prove fixes with before-and-after measurements.

**Tech stack.** Python, FastAPI, OpenTelemetry, Prometheus, Grafana, Loki or CloudWatch Logs, Jaeger or AWS X-Ray, Locust, py-spy

**Step-by-step**

1. Instrument the service with OpenTelemetry.
2. Build dashboards for the four golden signals.
3. Define SLOs and burn-rate alerts.
4. Inject faults (slow queries, errors, memory leaks) and test detection.
5. Profile and fix two performance problems (for example N+1 queries, blocking calls).
6. Measure before and after.
7. Write the runbook and business case.

**Deliverables.** Repository, dashboards, alert rules, fault-test results, runbook and business case.

**Stretch goals.** Add continuous profiling.

### T9-36 Agentic back-office assistant for an MSME

*MSME · business operations · Phase 2 · AI-Assisted Engineering (AI module, part 2) · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A small distributor's owner spends hours each day checking overdue payments, low stock and pending orders across spreadsheets. Build an assistant with tools on top of the business's API (look up orders, stock and dues, draft reminders, create purchase orders) using an agent framework, with approval for every action and a full audit log.

**Business value.** Hours saved each week and fewer missed collections. Measure on scripted tasks: tasks completed correctly, wrong actions prevented by approval, and cost per task.

**Implementation guidelines**

- Give the agent narrow, typed tools; no raw SQL.
- Require human approval for anything that sends messages or changes data.
- Log every tool call with inputs and results.
- Test with scripted tasks, including tricky and impossible ones.

**Tech stack.** Python, FastAPI (the business API), an LLM API with tool use or the Model Context Protocol, LangGraph or a simple custom loop, PostgreSQL, pytest

**Step-by-step**

1. Build the business API and sample data.
2. Define tools with typed inputs.
3. Build the agent loop with approval steps.
4. Write 30 scripted tasks with expected outcomes.
5. Run the tasks and measure success, cost and errors.
6. Improve tools and prompts from failures.
7. Write the business case.

**Deliverables.** Repository, task set, evaluation results and business case.

**Stretch goals.** Add a daily summary sent to the owner.

### T9-37 Supply chain control tower for a manufacturer

*Manufacturing · supply chain · Capstone · Python Backend & AI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A mid-size auto-parts manufacturer finds out about late supplier shipments and stock-outs only when production stops. Build a control tower: supplier, purchase-order and shipment data in one place, delay predictions, stock-out risk per part, alerts with recommended actions, and a dashboard for planners.

**Business value.** Fewer production stoppages from missing parts. Measure on simulated data: stock-outs predicted in advance, alert precision, and planner time saved.

**Implementation guidelines**

- Simulate realistic data: lead times, supplier reliability, demand.
- Combine predictions with simple rules planners trust.
- Recommend actions (expedite, switch supplier, reschedule) with reasons.
- Deploy with monitoring and cost controls.

**Tech stack.** Python, FastAPI, PostgreSQL, Celery, scikit-learn or LightGBM, Streamlit or React for the dashboard, AWS (ECS or Elastic Beanstalk, RDS)

**Step-by-step**

1. Simulate a year of suppliers, purchase orders, shipments and consumption.
2. Build the data model and ingestion.
3. Build delay prediction and stock-out risk.
4. Build alerts with recommended actions.
5. Build the planner dashboard.
6. Deploy on AWS with CI/CD.
7. Run a simulated month and present the business case.

**Deliverables.** Repository, deployed application, evaluation and presentation.

**Stretch goals.** Add what-if scenarios (a supplier fails for two weeks).

### T9-38 Lending platform with automated underwriting

*NBFC · digital lending · Capstone · Python Backend & AI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An NBFC wants to approve small business loans in a day instead of two weeks. Build the platform: application and document upload, bank statement analysis, a credit scorecard with explanations, policy rules, an underwriter workbench for exceptions, sanction letters and an audit trail suitable for regulators.

**Business value.** Faster decisions with consistent, explainable credit policy. Measure on synthetic applications: decision time, share auto-decided, and agreement with underwriter decisions on a review sample.

**Implementation guidelines**

- Keep the policy rules separate and versioned.
- Explain every decision with reason codes.
- Use synthetic applicants and statements only.
- Make every decision step auditable.

**Tech stack.** Python, Django or FastAPI, PostgreSQL, Celery, scikit-learn and SHAP, pdfplumber, a React or Django template UI, AWS deployment

**Step-by-step**

1. Write the credit policy and generate synthetic applications.
2. Build the application flow and document upload.
3. Build bank statement analysis.
4. Build the scorecard model and policy rules.
5. Build the underwriter workbench.
6. Generate sanction letters and the audit trail.
7. Deploy and present the business case.

**Deliverables.** Repository, deployed application, model documentation and presentation.

**Stretch goals.** Add fair-lending checks across applicant groups.

### T9-39 Hospital revenue cycle assistant

*Healthcare · revenue cycle management · Capstone · Python Backend & AI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Private hospitals lose revenue through insurance claims rejected for missing documents, wrong codes or late submission. Build a revenue cycle assistant: pre-submission claim checks, document completeness, rejection-reason analysis, a work queue for resubmissions, and dashboards showing money stuck at each stage.

**Business value.** More claims paid first time and cash received sooner. Measure on synthetic claims: rejections predicted before submission, average days to payment, and value recovered from resubmissions.

**Implementation guidelines**

- Model the claim lifecycle as states with timestamps.
- Combine rules (required documents) with a model for rejection risk.
- Prioritise the work queue by value and deadline.
- Synthetic data only; no patient information.

**Tech stack.** Python, FastAPI, PostgreSQL, Celery, scikit-learn, an LLM API for document checks (synthetic documents only), a dashboard (Metabase or Streamlit), AWS

**Step-by-step**

1. Map the claim lifecycle and rejection reasons.
2. Generate synthetic claims and outcomes.
3. Build pre-submission checks.
4. Build the rejection-risk model.
5. Build the work queue and dashboards.
6. Deploy and run a simulated month.
7. Present the business case.

**Deliverables.** Repository, deployed application, evaluation and presentation.

**Stretch goals.** Add a payer-wise performance report for negotiations.

### T9-40 Field sales intelligence app for an FMCG company

*FMCG · sales · Capstone · Python Backend & AI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An FMCG company's 500 field sales reps visit shops without knowing what each shop is likely to order. Build a platform that recommends orders per shop from purchase history and seasonality, plans daily beat routes, captures orders offline, and gives area managers live performance dashboards.

**Business value.** Higher order value per visit and better coverage. Measure in simulation: order value with recommendations against history, shops visited per day, and forecast accuracy.

**Implementation guidelines**

- Recommend orders a rep can explain to a shopkeeper.
- Plan routes with real constraints (shop hours, visit frequency).
- Make order capture work offline.
- Measure against what reps did without the app.

**Tech stack.** Python, FastAPI, PostgreSQL with PostGIS, LightGBM or statsmodels, OR-Tools (routes), a mobile-friendly web app (PWA), Metabase, AWS

**Step-by-step**

1. Simulate shops, products, purchase history and locations.
2. Build the order recommendation model.
3. Build beat route planning.
4. Build the offline order capture app.
5. Build manager dashboards.
6. Deploy and simulate a month of use.
7. Present the business case.

**Deliverables.** Repository, deployed application, simulation results and presentation.

**Stretch goals.** Add scheme and discount suggestions that improve margin.

## T10 Product Engineering (Advanced DSA + System Design)

Cloud: None (optional self-paced deployment).

> This track has no cloud module; projects run locally or in Docker. Core engines are written in C++ (STL) or Java. As in set 1, the algorithmic core of each project stays AI-off; AI is used for review, tests and design critique once the student's own solution works.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T10-21 | Order book matching engine for a stock exchange | Capital markets · trading systems | Intermediate | 20–25 h |
| T10-22 | Rate limiter library for API gateways | SaaS · API platforms | Intermediate | 18–22 h |
| T10-23 | Delivery partner assignment engine | Quick commerce · logistics | Intermediate | 20–25 h |
| T10-24 | Bloom-filter-backed duplicate and fraud check | Ad tech · fraud prevention | Intermediate | 18–22 h |
| T10-25 | Inventory reservation system for flash sales | E-commerce · inventory | Intermediate | 20–25 h |
| T10-26 | Feature flag and experimentation SDK | Consumer apps · product experimentation | Intermediate | 18–22 h |
| T10-27 | Log search engine with an inverted index | Observability · developer tools | Intermediate | 20–25 h |
| T10-28 | Write-ahead-logged key-value store with crash recovery | Infrastructure · databases | Advanced | 30–40 h |
| T10-29 | Distributed cache with consistent hashing and replication | Consumer internet · infrastructure | Advanced | 30–40 h |
| T10-30 | Ride-hailing dispatch and surge pricing system | Mobility · marketplaces | Advanced | 30–40 h |
| T10-31 | Payment ledger with double-entry and idempotent APIs | Fintech · payments | Advanced | 30–40 h |
| T10-32 | Search autocomplete service at scale | E-commerce · search | Advanced | 30–40 h |
| T10-33 | Notification platform with priorities and quiet hours | Consumer apps · engagement | Advanced | 30–40 h |
| T10-34 | Bug-hunting and performance audit of an open-source project | Open source · software quality | Advanced | 30–40 h |
| T10-35 | Design review board: three systems at interview depth | Product companies · system design | Advanced | 25–35 h |
| T10-36 | High-throughput event ingestion service | Analytics · data infrastructure | Advanced | 30–40 h |
| T10-37 | Collaborative spreadsheet engine | SaaS · productivity software | Capstone | 60–80 h |
| T10-38 | Stock exchange simulation platform | Capital markets · trading infrastructure | Capstone | 60–80 h |
| T10-39 | Multi-tenant job queue and workflow engine | SaaS · developer infrastructure | Capstone | 60–80 h |
| T10-40 | Video streaming backend with adaptive playback | Media · OTT streaming | Capstone | 60–80 h |

### T10-21 Order book matching engine for a stock exchange

*Capital markets · trading systems · Phase 2 · Advanced DSA and competitive programming · Intermediate · 20–25 h · Solo · AI: off for the engine; review only after solving*

**Problem statement.** An exchange's matching engine must match buy and sell orders by price and then time, for thousands of orders a second, with no mistakes. Build a limit order book supporting limit, market and cancel orders, with price-time priority, partial fills and a trade log, and measure throughput and latency.

**Business value.** The core of a trading venue, where correctness and speed are the product. Measure: correctness against a reference set of order sequences, orders per second, and latency percentiles.

**Implementation guidelines**

- Use a sorted structure per side with a FIFO queue at each price level.
- Make cancel O(1) with an index from order ID to its position.
- Test with hand-written sequences and a random differential test against a simple slow version.
- Report latency percentiles, not only averages.

**Tech stack.** C++17 (std::map, intrusive lists, unordered_map) or Java (TreeMap, ArrayDeque), Google Test or JUnit, Google Benchmark or JMH

**Step-by-step**

1. Write the order book specification and examples.
2. Build the slow reference implementation.
3. Build the fast order book.
4. Write the differential tests against the reference.
5. Benchmark throughput and latency.
6. Profile and optimise the hottest path.
7. Write the design note and business case.

**Deliverables.** Repository, tests, benchmark report and business case.

**Stretch goals.** Add stop orders and an auction at market open.

### T10-22 Rate limiter library for API gateways

*SaaS · API platforms · Phase 2 · Low-level design (LLD / OOD) · Intermediate · 18–22 h · Solo · AI: off for the algorithms; review only after solving*

**Problem statement.** An API company must protect its services from clients that send too many requests, with different limits per plan. Build a rate-limiting library with four algorithms (fixed window, sliding log, sliding window counter, token bucket), a clean interface, thread safety, and a comparison of their accuracy, memory and speed.

**Business value.** Fair usage across customers and protection from overload. Measure: accuracy against the configured limit in bursty traffic, memory per client, and decisions per second.

**Implementation guidelines**

- Define one interface with several implementations (strategy pattern).
- Make it thread-safe and test with concurrent clients.
- Compare algorithms with the same traffic patterns.
- Inject a clock so tests are deterministic.

**Tech stack.** Java (with java.util.concurrent) or C++ (std::mutex, std::atomic), JUnit or Google Test, JMH or Google Benchmark

**Step-by-step**

1. Define the interface and configuration.
2. Implement the four algorithms.
3. Write deterministic tests with an injected clock.
4. Write concurrency tests.
5. Benchmark accuracy, memory and speed with bursty traffic.
6. Write the comparison and recommendation.
7. Write the business case.

**Deliverables.** Repository, tests, comparison report and business case.

**Stretch goals.** Add a distributed version backed by Redis.

### T10-23 Delivery partner assignment engine

*Quick commerce · logistics · Phase 2 · Advanced DSA and competitive programming · Intermediate · 20–25 h · Solo · AI: off for the algorithms; review only after solving*

**Problem statement.** A quick-commerce company must assign each new order to a delivery partner within seconds, balancing distance, partner load and delivery promises. Build an assignment engine using a spatial index for nearby partners, a cost function, and batch assignment with the Hungarian algorithm, and compare greedy and batch strategies in simulation.

**Business value.** Faster deliveries with fewer partners idle. Measure in simulation: average delivery time, orders late against the promise, and partner idle time for each strategy.

**Implementation guidelines**

- Index partners spatially so nearby searches are fast.
- Implement the Hungarian algorithm yourself and test it on small cases.
- Compare greedy and batch strategies on the same simulated day.
- Keep the cost function configurable.

**Tech stack.** C++ or Java, a grid or k-d tree spatial index, the Hungarian algorithm (implemented by the student), a discrete-event simulation, a plotting tool for results

**Step-by-step**

1. Build the city grid and simulated orders and partners.
2. Build the spatial index and nearest-partner search.
3. Build greedy assignment.
4. Implement the Hungarian algorithm and batch assignment.
5. Run the simulation for both strategies.
6. Analyse and plot the results.
7. Write the business case.

**Deliverables.** Repository, simulation results and business case.

**Stretch goals.** Add order batching (two orders on one trip).

### T10-24 Bloom-filter-backed duplicate and fraud check

*Ad tech · fraud prevention · Phase 2 · Advanced DSA and competitive programming · Intermediate · 18–22 h · Solo · AI: off for the data structures; review only after solving*

**Problem statement.** An ad network must reject duplicate clicks and known-bad device IDs among billions of events a day, without storing them all in memory. Build probabilistic structures (Bloom filter, counting Bloom filter, Count-Min Sketch, HyperLogLog), use them to detect duplicate clicks and estimate unique users, and measure memory against accuracy.

**Business value.** Fraudulent clicks filtered cheaply, so advertisers pay only for real ones. Measure: false-positive rate against theory, memory used compared with an exact set, and events processed per second.

**Implementation guidelines**

- Derive filter size and hash count from the target error rate.
- Compare measured error with the theoretical value.
- Compare memory with an exact hash set.
- Explain where each structure fits and its limits.

**Tech stack.** C++ or Java, MurmurHash or xxHash, unit tests, a synthetic click stream generator, plotting for results

**Step-by-step**

1. Implement the Bloom filter and test its error rate.
2. Implement the counting Bloom filter and deletion.
3. Implement Count-Min Sketch for frequent devices.
4. Implement HyperLogLog for unique counts.
5. Build the click-stream pipeline using them.
6. Measure memory, speed and accuracy.
7. Write the business case.

**Deliverables.** Repository, measurements and business case.

**Stretch goals.** Add a sliding-window version that forgets old clicks.

### T10-25 Inventory reservation system for flash sales

*E-commerce · inventory · Phase 2 · Low-level design (LLD / OOD) · Intermediate · 20–25 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** During a flash sale, 50,000 shoppers try to buy 1,000 units, and the system must never sell more than it has or hold stock for carts that are abandoned. Design and build an inventory reservation service with reservations that expire, confirmation, release, and correct behaviour under heavy concurrency.

**Business value.** No overselling and no stock stuck in abandoned carts. Measure in a load test: oversold units (target 0), reservations expired correctly, and throughput.

**Implementation guidelines**

- Write the class design and state diagram before coding.
- Compare approaches: database row locks, optimistic versioning, Redis atomic counters.
- Expire reservations reliably with a scheduled sweep or a delay queue.
- Test with heavy concurrent load.

**Tech stack.** Java with Spring Boot or C++ with a small HTTP library, PostgreSQL, Redis, a load tool (k6 or Gatling)

**Step-by-step**

1. Write the design: classes, states and sequence diagrams.
2. Build the reservation model and API.
3. Implement two concurrency approaches.
4. Build expiry and release.
5. Load-test both approaches.
6. Choose one and document the trade-offs.
7. Write the business case.

**Deliverables.** Repository, design document, load-test results and business case.

**Stretch goals.** Add per-customer purchase limits.

### T10-26 Feature flag and experimentation SDK

*Consumer apps · product experimentation · Phase 2 · Low-level design (LLD / OOD) · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A consumer app team wants to release features gradually and run A/B tests without app releases. Build a feature-flag SDK: rules for targeting (country, app version, user segment), percentage rollouts with consistent hashing so users keep the same variant, local caching with background refresh, and exposure logging for experiments.

**Business value.** Safer releases and faster product learning. Measure: evaluation time per flag, consistency of assignment across restarts, and correct split percentages in simulation.

**Implementation guidelines**

- Evaluate flags locally with no network call per check.
- Use deterministic hashing of user ID and flag key for buckets.
- Fall back to safe defaults if configuration cannot load.
- Design a clean, small public interface.

**Tech stack.** Java or C++, a JSON configuration served by a small server, MurmurHash, JUnit or Google Test, a simulation script

**Step-by-step**

1. Design the rule language and SDK interface.
2. Build rule parsing and evaluation.
3. Build percentage rollout with hashing.
4. Build caching with background refresh and safe defaults.
5. Build exposure logging.
6. Simulate a million users to check splits and measure speed.
7. Write the business case.

**Deliverables.** Repository, interface documentation, simulation results and business case.

**Stretch goals.** Add a statistical significance calculator for experiment results.

### T10-27 Log search engine with an inverted index

*Observability · developer tools · Phase 2 · Advanced DSA and competitive programming · Intermediate · 20–25 h · Solo · AI: off for the index and query engine; review only after solving*

**Problem statement.** Engineers search gigabytes of logs during incidents, and grep is too slow. Build a log search engine: an inverted index over tokens with compressed posting lists, time-range filtering, boolean and phrase queries, and incremental indexing as new logs arrive, compared with grep on speed.

**Business value.** Faster incident investigation. Measure: query latency compared with grep on the same data, index size compared with raw logs, and indexing throughput.

**Implementation guidelines**

- Use delta encoding with variable-byte compression for posting lists.
- Partition the index by time so time filters skip whole segments.
- Support AND, OR, NOT and phrase queries.
- Measure against grep fairly (warm and cold cache).

**Tech stack.** C++ or Java, variable-byte or delta encoding for postings, memory-mapped files, a synthetic log generator, benchmarks

**Step-by-step**

1. Generate a large synthetic log set.
2. Build tokenisation and the inverted index.
3. Add compression and measure index size.
4. Build the query parser and execution.
5. Add time partitioning and incremental indexing.
6. Benchmark against grep.
7. Write the business case.

**Deliverables.** Repository, benchmarks and business case.

**Stretch goals.** Add segment merging in the background.

### T10-28 Write-ahead-logged key-value store with crash recovery

*Infrastructure · databases · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Solo · AI: off for the storage engine; review only after solving*

**Problem statement.** Every payment or order system depends on storage that never loses acknowledged data, even if the machine crashes. Build a key-value store on a log-structured merge tree: write-ahead log, memtable, sorted string tables, compaction and crash recovery, and prove durability with crash tests.

**Business value.** Understanding of how real databases keep data safe and fast. Measure: acknowledged writes lost in crash tests (target 0), write and read throughput, and read amplification before and after compaction.

**Implementation guidelines**

- Write to the log and sync before acknowledging.
- Build the memtable as a skip list.
- Use Bloom filters to skip tables on reads.
- Test recovery by killing the process at random points.

**Tech stack.** C++ or Java, file I/O with fsync, a skip list (built by the student), Bloom filters for each table, a crash-test harness (kill -9 during writes)

**Step-by-step**

1. Design the file formats and the write path.
2. Build the write-ahead log and recovery.
3. Build the skip-list memtable and flushing to tables.
4. Build reads across memtable and tables with Bloom filters.
5. Build compaction.
6. Run crash tests and benchmarks.
7. Write the design document and business case.

**Deliverables.** Repository, design document, crash-test results, benchmarks and business case.

**Stretch goals.** Add snapshots and range scans.

### T10-29 Distributed cache with consistent hashing and replication

*Consumer internet · infrastructure · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Pair · AI: off for the core structures; review only after solving*

**Problem statement.** A consumer app's database cannot handle its read traffic, and a single cache server is a single point of failure. Build a distributed cache cluster: consistent hashing with virtual nodes, replication to a second node, LRU eviction, failure detection by heartbeats and rebalancing when nodes join or leave.

**Business value.** Fast reads that survive the loss of a cache node. Measure: cache hit rate, latency percentiles, keys moved when a node joins, and availability when a node is killed.

**Implementation guidelines**

- Use virtual nodes to spread keys evenly.
- Implement LRU with a hash map and a doubly linked list.
- Detect failures with heartbeats and timeouts.
- Measure key movement on membership changes.

**Tech stack.** Java (Netty or plain sockets) or C++ (Boost.Asio), Docker Compose for the cluster, a simple text protocol, a load generator

**Step-by-step**

1. Design the protocol, hashing and replication.
2. Build a single cache node with LRU.
3. Build the client with consistent hashing.
4. Add replication and failure detection.
5. Add rebalancing on join and leave.
6. Run load tests and kill nodes during them.
7. Write the design document and business case.

**Deliverables.** Repository, design document, test results and business case.

**Stretch goals.** Add a read-repair mechanism for stale replicas.

### T10-30 Ride-hailing dispatch and surge pricing system

*Mobility · marketplaces · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Pair · AI: off for the core algorithms; review only after solving*

**Problem statement.** A ride-hailing company must match riders and drivers in seconds and set surge prices that bring drivers to busy areas without driving riders away. Design the system end to end (HLD), then build its core: geospatial driver index with geohashes, matching, a surge calculation per area, and a simulator that tests behaviour on a busy evening.

**Business value.** More rides completed and shorter waits at peak times. Measure in simulation: average pickup time, unfulfilled requests, and driver utilisation with and without surge.

**Implementation guidelines**

- Write the HLD first: requirements, capacity estimates, components, data flows.
- Implement geohash and neighbour search yourself.
- Keep the surge formula simple and capped.
- Make the simulator configurable for demand patterns.

**Tech stack.** Java or C++, geohash (implemented by the student), a discrete-event simulator, Redis (optional), draw.io for the design

**Step-by-step**

1. Write requirements, estimates and the HLD.
2. Build the geohash index and nearby-driver search.
3. Build matching.
4. Build surge calculation by area.
5. Build the simulator with demand spikes.
6. Compare outcomes with and without surge.
7. Write the business case.

**Deliverables.** Design document, repository, simulation results and business case.

**Stretch goals.** Add ride pooling for riders going the same way.

### T10-31 Payment ledger with double-entry and idempotent APIs

*Fintech · payments · Phase 2 · Low-level design (LLD / OOD) · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A wallet company's balances sometimes go wrong when requests are retried or two transfers hit the same account at once. Design and build a ledger service with double-entry bookkeeping, idempotency keys, safe concurrent transfers, balance snapshots and a reconciliation report, and prove correctness with property-based tests.

**Business value.** Money is never created or lost by the system. Measure: invariant violations under concurrent load (target 0), duplicate transfers on retry (target 0), and transfers per second.

**Implementation guidelines**

- Model every transfer as balanced debit and credit entries.
- Use idempotency keys stored with the result.
- Lock accounts in a fixed order to prevent deadlocks.
- Check the invariant (total balance unchanged) in tests.

**Tech stack.** Java with Spring Boot or C++ with a small HTTP library, PostgreSQL, jqwik or RapidCheck (property-based testing), a load tool

**Step-by-step**

1. Write the design: classes, tables and states.
2. Build accounts, entries and transfers.
3. Add idempotency keys.
4. Add safe concurrency with ordered locking.
5. Write property-based tests for the invariants.
6. Load-test with concurrent transfers and retries.
7. Write the business case.

**Deliverables.** Repository, design document, test results and business case.

**Stretch goals.** Add multi-currency with exchange-rate entries.

### T10-32 Search autocomplete service at scale

*E-commerce · search · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Solo · AI: off for the trie and ranking; review only after solving*

**Problem statement.** Shoppers expect search suggestions after the first two letters, within 50 milliseconds, ranked by popularity and personalised slightly. Design and build an autocomplete service: a compressed trie with top-k suggestions cached at each node, popularity updates from search logs, typo tolerance and sharding by prefix.

**Business value.** Faster product discovery and more searches turning into sales. Measure: latency percentiles, memory per million terms, and suggestion quality on a set of real-style queries.

**Implementation guidelines**

- Store top-k suggestions at each node to answer in constant time per prefix.
- Rebuild or update popularity from logs in batches.
- Add edit-distance-1 typo tolerance within limits.
- Estimate memory and plan sharding in the design.

**Tech stack.** C++ or Java, a radix trie (built by the student), a search-log generator, benchmarks, a small HTTP server

**Step-by-step**

1. Write the HLD with capacity estimates.
2. Build the radix trie with top-k at nodes.
3. Build popularity updates from logs.
4. Add typo tolerance.
5. Wrap it in an HTTP service.
6. Benchmark latency and memory.
7. Write the business case.

**Deliverables.** Design document, repository, benchmarks and business case.

**Stretch goals.** Add Hindi transliteration suggestions.

### T10-33 Notification platform with priorities and quiet hours

*Consumer apps · engagement · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A consumer app sends too many notifications, users switch them off, and important alerts such as OTPs sometimes arrive late behind marketing messages. Design and build a notification platform: priority queues, per-user rate limits and quiet hours, templates, channel fallback (push, SMS, email), retries and delivery tracking.

**Business value.** Critical messages arrive fast and fewer users switch notifications off. Measure in simulation: OTP delivery latency under marketing load, messages suppressed by limits, and delivery success after retries.

**Implementation guidelines**

- Separate priority classes so transactional messages never wait behind marketing.
- Enforce per-user limits and quiet hours (except critical messages).
- Retry with backoff and fall back to another channel.
- Track delivery status end to end.

**Tech stack.** Java with Spring Boot, Kafka or RabbitMQ, Redis, PostgreSQL, provider simulators, a load tool

**Step-by-step**

1. Write the HLD and capacity estimates.
2. Build intake, templates and priority queues.
3. Build rate limits and quiet hours.
4. Build channel workers with retries and fallback.
5. Build delivery tracking.
6. Load-test with mixed traffic.
7. Write the business case.

**Deliverables.** Design document, repository, load-test results and business case.

**Stretch goals.** Add send-time optimisation based on when each user opens messages.

### T10-34 Bug-hunting and performance audit of an open-source project

*Open source · software quality · Phase 2 · AI-Assisted Engineering (AI module, part 2) · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Product companies value engineers who can work in a large codebase they did not write. Choose an active open-source Java or C++ project, find and fix a real bug or performance problem, write tests and benchmarks, and get the change reviewed and (ideally) merged, using AI tools to navigate the code and review the change.

**Business value.** Proof of the most valued skill in product companies: improving code you did not write. Measure: issue resolved, benchmark improvement (for performance work), and review outcome.

**Implementation guidelines**

- Pick an issue labelled for newcomers or a measured performance problem.
- Follow the project's contributing rules exactly.
- Write a test that fails before your fix.
- Disclose AI assistance if the project asks.

**Tech stack.** An active open-source project (with a contributing guide), Git, the project's build and test tools, a profiler (perf, async-profiler or VisualVM), an AI coding assistant

**Step-by-step**

1. Choose the project and issue, with trainer approval.
2. Build the project and run its tests.
3. Reproduce the bug or measure the performance problem.
4. Find the cause and write a failing test.
5. Fix it and run the full test suite.
6. Submit the pull request and respond to review.
7. Write up what you learned and the business case.

**Deliverables.** Pull request link, write-up, tests and benchmark results.

**Stretch goals.** Take on a second, larger issue in the same project.

### T10-35 Design review board: three systems at interview depth

*Product companies · system design · Phase 2 · High-level design (HLD) basics · Advanced · 25–35 h · Team of 3 · AI: assisted, keep an AI log*

**Problem statement.** Senior engineers at product companies are judged on design reviews: clear requirements, estimates, trade-offs and failure handling. Produce full design documents for three systems (a payments gateway, a video streaming service and a food delivery platform), present each to a review board of peers and trainers, and revise from feedback.

**Business value.** Interview-ready system design depth for product-company roles. Measure: rubric scores from the review board before and after revision, and design questions answered.

**Implementation guidelines**

- Start from functional and non-functional requirements with numbers.
- Show capacity estimates and how they drive the design.
- Discuss at least two alternatives for each major choice.
- Cover failure modes, data consistency and monitoring.

**Tech stack.** draw.io or Excalidraw, a design document template, capacity estimation sheets, a review rubric

**Step-by-step**

1. Agree the template and rubric.
2. Write requirements and estimates for each system.
3. Design the architecture and data model.
4. Write trade-offs and failure handling.
5. Present to the review board.
6. Revise the designs from feedback.
7. Write the reflection and business case.

**Deliverables.** Three design documents (before and after review), review scores and reflection.

**Stretch goals.** Build a working prototype of one critical component.

### T10-36 High-throughput event ingestion service

*Analytics · data infrastructure · Phase 2 · High-level design (HLD) basics · Advanced · 30–40 h · Pair · AI: off for the log and protocol code; review only after solving*

**Problem statement.** A mobile analytics company receives millions of app events a minute and must store them without losing any, even during spikes. Build an ingestion service: batching, back-pressure, a durable append-only log with partitions, at-least-once delivery to consumers with offsets, and deduplication downstream.

**Business value.** No lost analytics data and stable costs at peak. Measure: events per second sustained, end-to-end latency, data lost in crash tests (target 0), and duplicates after deduplication.

**Implementation guidelines**

- Batch writes and use sequential disk I/O.
- Apply back-pressure instead of dropping events.
- Track consumer offsets so consumers can restart safely.
- Deduplicate with event IDs and a time-bounded set.

**Tech stack.** Java (Netty) or C++ (Boost.Asio), memory-mapped files, a load generator, Docker Compose, benchmarks

**Step-by-step**

1. Write the HLD with throughput estimates.
2. Build the receiver with batching and back-pressure.
3. Build the partitioned append-only log.
4. Build consumers with offsets.
5. Add deduplication.
6. Benchmark and run crash tests.
7. Write the business case.

**Deliverables.** Design document, repository, benchmarks and business case.

**Stretch goals.** Add retention and compaction of old segments.

### T10-37 Collaborative spreadsheet engine

*SaaS · productivity software · Capstone · Product engineering · Capstone · 60–80 h · Team of 3–4 · AI: off for the parser and recalculation engine; assisted for the front end, with an AI log*

**Problem statement.** Build the core of a collaborative spreadsheet like those used by millions of businesses: a formula parser and evaluator, a dependency graph with incremental recalculation and cycle detection, multi-user editing with conflict handling, undo and redo, and a simple web front end.

**Business value.** A product with direct commercial parallels, showing deep engineering. Measure: recalculation time for 100,000 cells after a change, correctness on a formula test suite, and convergence under concurrent edits.

**Implementation guidelines**

- Parse formulas into an expression tree with a hand-written parser.
- Recalculate only affected cells in topological order.
- Detect and report circular references.
- Handle concurrent edits with a server-ordered operation log.

**Tech stack.** Java or C++ for the engine, WebSockets, a simple JavaScript front end, JUnit or Google Test

**Step-by-step**

1. Write the design document.
2. Build the formula parser and evaluator.
3. Build the dependency graph and incremental recalculation.
4. Build undo and redo.
5. Build multi-user editing over WebSockets.
6. Build the front end and run performance tests.
7. Present the product and business case.

**Deliverables.** Repository, design document, performance results and presentation.

**Stretch goals.** Add charts and conditional formatting.

### T10-38 Stock exchange simulation platform

*Capital markets · trading infrastructure · Capstone · Product engineering · Capstone · 60–80 h · Team of 3–4 · AI: off for the matching engine and risk checks; assisted for the front end and bots, with an AI log*

**Problem statement.** Build a complete exchange simulation: order entry gateway with risk checks, matching engine for many instruments, market data feed (order book snapshots and trades), clearing of positions at day end, and a trader front end, tested with simulated traders at high load.

**Business value.** A demanding, realistic system that mirrors fintech and trading roles. Measure: orders per second end to end, latency percentiles, correctness of positions after clearing, and fairness (time priority respected).

**Implementation guidelines**

- Keep each component single-responsibility with clear interfaces.
- Apply pre-trade risk checks (order size, credit limits).
- Make clearing reconcile exactly with the trade log.
- Test with many simulated traders and random orders.

**Tech stack.** C++ or Java, a binary or text protocol over TCP, a market data feed over UDP multicast or WebSockets, PostgreSQL for clearing, simulated trader bots

**Step-by-step**

1. Write the HLD and protocols.
2. Build the gateway with risk checks.
3. Build multi-instrument matching.
4. Build the market data feed.
5. Build end-of-day clearing.
6. Build trader bots and the front end; run load tests.
7. Present the system and business case.

**Deliverables.** Repository, design document, load-test results and presentation.

**Stretch goals.** Add circuit breakers that halt trading on large price moves.

### T10-39 Multi-tenant job queue and workflow engine

*SaaS · developer infrastructure · Capstone · Product engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Many SaaS companies need a reliable way to run background workflows (send invoices, generate reports, retry failed steps) for thousands of customers without one customer slowing down the rest. Build a workflow engine: workflows as step graphs, durable state, retries with backoff, timeouts, fair scheduling across tenants and a dashboard.

**Business value.** Reliable background processing with fairness between customers. Measure: workflows completed under injected failures, fairness (one heavy tenant's effect on others), and throughput.

**Implementation guidelines**

- Persist workflow state after each step so crashes do not lose progress.
- Make steps idempotent and retries safe.
- Use weighted fair scheduling across tenants.
- Inject failures (worker crashes, timeouts) in tests.

**Tech stack.** Java with Spring Boot, PostgreSQL (with SKIP LOCKED queues), a React or plain dashboard, Docker Compose, a load generator

**Step-by-step**

1. Write the design document.
2. Build workflow definitions and state storage.
3. Build workers with retries and timeouts.
4. Build fair scheduling across tenants.
5. Build the dashboard.
6. Test with failures and a heavy tenant.
7. Present the product and business case.

**Deliverables.** Repository, design document, test results and presentation.

**Stretch goals.** Add scheduled (cron) workflows and human approval steps.

### T10-40 Video streaming backend with adaptive playback

*Media · OTT streaming · Capstone · Product engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** An OTT platform must start videos fast and avoid buffering on India's varied mobile networks. Build a streaming backend: upload and transcoding to several bitrates, HLS packaging, a caching edge server, a player with an adaptive bitrate algorithm, and a network simulator to compare algorithms on startup time and buffering.

**Business value.** Fewer viewers leaving because of buffering. Measure in simulation: startup time, rebuffering ratio and average bitrate for two adaptive algorithms under different networks.

**Implementation guidelines**

- Transcode into a bitrate ladder suited to mobile networks.
- Implement two adaptive algorithms (throughput-based and buffer-based).
- Cache segments at the edge with LRU and measure hit rate.
- Test on simulated slow and unstable networks.

**Tech stack.** FFmpeg, Java or C++ (edge cache and services), hls.js or a custom player, tc/netem or a network simulator, Docker Compose

**Step-by-step**

1. Write the design document.
2. Build upload and transcoding jobs.
3. Build HLS packaging and the origin server.
4. Build the edge cache.
5. Build the player with two adaptive algorithms.
6. Simulate networks and compare.
7. Present the results and business case.

**Deliverables.** Repository, design document, simulation results and presentation.

**Stretch goals.** Add download-for-offline with expiry.

## T11 Applied GenAI & Agentic AI Engineering

Cloud: AWS (default) · 10 h.

> Every project needs an LLM API key with a spending limit set by the trainer (Claude, OpenAI or Gemini), and cloud deployment uses AWS by default. Use public or synthetic data only; never send real personal or customer data to an external model. Each project reports cost per task alongside quality.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T11-21 | Customer call summarisation and QA scoring | BPO · contact centre quality | Intermediate | 18–22 h |
| T11-22 | Product description generator with brand guardrails | E-commerce · content operations | Intermediate | 18–22 h |
| T11-23 | HR policy assistant with access-aware retrieval | Enterprise · HR operations | Intermediate | 18–22 h |
| T11-24 | Text-to-SQL analytics assistant for business users | Retail · business intelligence | Intermediate | 20–25 h |
| T11-25 | Resume screening with bias checks | HR technology · recruitment | Intermediate | 18–22 h |
| T11-26 | Meeting-to-action agent for project teams | IT services · project delivery | Intermediate | 18–22 h |
| T11-27 | Prompt and model cost optimisation study | SaaS · AI operations | Intermediate | 18–22 h |
| T11-28 | Agentic customer onboarding for a bank account | Banking · customer onboarding | Advanced | 30–40 h |
| T11-29 | Clinical guideline assistant with grounded answers | Healthcare · clinical decision support | Advanced | 30–40 h |
| T11-30 | Code migration agent: legacy Java to modern Java | IT services · application modernisation | Advanced | 30–40 h |
| T11-31 | Fine-tuning a small model for ticket triage | IT services · service desk | Advanced | 30–40 h |
| T11-32 | Red-teaming and safety evaluation of a chatbot | Consumer apps · AI safety | Advanced | 25–35 h |
| T11-33 | Multi-agent research and report writer for consultants | Consulting · market research | Advanced | 30–40 h |
| T11-34 | Production RAG on AWS with monitoring and feedback | SaaS · AI platform operations | Advanced | 30–40 h |
| T11-35 | MCP integration layer for an enterprise's internal systems | Enterprise IT · AI integration | Advanced | 30–40 h |
| T11-36 | Voice agent for appointment booking | Healthcare · patient access | Advanced | 30–40 h |
| T11-37 | AI-powered claims intake for a general insurer | Insurance · claims | Capstone | 60–80 h |
| T11-38 | Sales copilot for a B2B SaaS company | B2B SaaS · sales | Capstone | 60–80 h |
| T11-39 | Regulatory compliance monitoring assistant for a bank | Banking · regulatory compliance | Capstone | 60–80 h |
| T11-40 | Self-hosted LLM platform for a data-sensitive bank | Banking · AI platform and LLMOps | Capstone | 60–80 h |

### T11-21 Customer call summarisation and QA scoring

*BPO · contact centre quality · Phase 2 · LLM APIs and prompting · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A contact centre's quality team listens to only 2% of calls, so most problems go unnoticed. Build a pipeline that transcribes call recordings, summarises each call, scores it against the quality checklist (greeting, verification, resolution, compliance phrases) with evidence quotes, and flags calls for human review.

**Business value.** Quality checks on every call instead of a small sample. Measure on a labelled set of synthetic calls: agreement with human QA scores, compliance misses caught, and cost per call.

**Implementation guidelines**

- Score each checklist item separately with a quote as evidence.
- Calibrate against human scores before trusting the output.
- Record cost and latency per call.
- Synthetic calls only; no real customer recordings.

**Tech stack.** Python, Whisper (open model) or a speech-to-text API, an LLM API with structured output, FastAPI, PostgreSQL, synthetic call recordings (scripted and recorded by students)

**Step-by-step**

1. Write the QA checklist and record 40 synthetic calls with human scores.
2. Build transcription.
3. Build summarisation and checklist scoring with evidence.
4. Compare with human scores and refine prompts.
5. Build flagging rules for review.
6. Measure agreement, cost and latency.
7. Write the business case.

**Deliverables.** Repository, labelled set, evaluation and business case.

**Stretch goals.** Add agent coaching notes generated from repeated misses.

### T11-22 Product description generator with brand guardrails

*E-commerce · content operations · Phase 2 · LLM APIs and prompting · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A fashion marketplace needs descriptions for 10,000 new products a month in a consistent brand voice, with no false claims (such as "100% cotton" when it is not). Build a generator that writes descriptions from product attributes and images, checks them against the attributes and brand rules, and sends failures for editing.

**Business value.** Products listed faster with consistent, accurate copy. Measure on a test batch: descriptions passing checks first time, factual errors caught, editor time per product, and cost per description.

**Implementation guidelines**

- Write the brand rules down and test against them automatically.
- Check every factual claim against the product attributes.
- Use few-shot examples of approved copy.
- Batch requests and track cost.

**Tech stack.** Python, an LLM API (with vision for images), Pydantic, a brand style guide, FastAPI, a public product dataset

**Step-by-step**

1. Write the style guide and approved examples.
2. Build generation from attributes and images.
3. Build the automatic checks (facts, banned words, length, tone).
4. Run a batch of 200 products and measure.
5. Improve prompts and checks from failures.
6. Build the editor review screen.
7. Write the business case.

**Deliverables.** Repository, style guide, evaluation and business case.

**Stretch goals.** Generate descriptions in Hindi and evaluate quality with native speakers.

### T11-23 HR policy assistant with access-aware retrieval

*Enterprise · HR operations · Phase 2 · RAG and vector databases · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An HR team answers the same policy questions every day (leave, travel, reimbursements), and different employee grades and locations have different rules. Build a RAG assistant that answers from the policy documents with citations, applies the employee's grade and location when retrieving, and hands over to HR when unsure.

**Business value.** Fewer repetitive HR tickets and consistent answers. Measure on a test question set: correct answers with correct citations, wrong-grade answers (target 0), and handover rate.

**Implementation guidelines**

- Store grade and location as metadata and filter before retrieval.
- Always cite the policy section.
- Say "I don't know" and hand over when evidence is weak.
- Build the evaluation set before tuning.

**Tech stack.** Python, an LLM API, an open embedding model, pgvector or Chroma with metadata filters, FastAPI, synthetic HR policies

**Step-by-step**

1. Write synthetic policies with grade- and location-specific rules.
2. Chunk and index with metadata.
3. Build retrieval with filters and answer generation with citations.
4. Write 80 test questions with expected answers.
5. Evaluate and tune chunking and prompts.
6. Add the handover path.
7. Write the business case.

**Deliverables.** Repository, test set, evaluation and business case.

**Stretch goals.** Add an analytics view of the questions asked most often.

### T11-24 Text-to-SQL analytics assistant for business users

*Retail · business intelligence · Phase 2 · Agents and tool use · Intermediate · 20–25 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Store managers wait days for the analytics team to answer simple questions such as "which category grew most in my region last month?". Build an assistant that turns questions into SQL over a sales database, runs them safely (read-only, limits), explains the answer and shows the query, and asks for clarification when the question is ambiguous.

**Business value.** Faster answers for managers and less load on analysts. Measure on a test set: correct answers, unsafe queries blocked, and clarification requests on ambiguous questions.

**Implementation guidelines**

- Give the model the schema with descriptions and sample values.
- Run queries under a read-only role with row and time limits.
- Validate SQL before running it.
- Show the query and assumptions with every answer.

**Tech stack.** Python, an LLM API, PostgreSQL (read-only role), SQLGlot (query parsing and checks), Streamlit, a synthetic sales schema

**Step-by-step**

1. Build the sales database and data dictionary.
2. Write 60 test questions with correct SQL and answers.
3. Build question-to-SQL with schema context.
4. Add validation, read-only execution and limits.
5. Add clarification for ambiguous questions.
6. Evaluate and improve from failures.
7. Write the business case.

**Deliverables.** Repository, test set, evaluation and business case.

**Stretch goals.** Add automatic chart selection for answers.

### T11-25 Resume screening with bias checks

*HR technology · recruitment · Phase 2 · Evaluation and guardrails · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A recruitment firm wants AI to shortlist resumes for high-volume roles but is worried about unfair outcomes. Build a screening tool that scores resumes against a job's must-have and nice-to-have criteria with evidence, then test it for bias by swapping names, gender markers and college names in otherwise identical resumes.

**Business value.** Faster shortlisting that can be defended as fair. Measure: agreement with recruiter shortlists, score changes caused by swapped attributes (target near 0), and time per resume.

**Implementation guidelines**

- Score against explicit criteria, with a quote for each.
- Remove or mask attributes that should not matter before scoring.
- Run counterfactual tests and report results honestly.
- Keep a human decision for every rejection.

**Tech stack.** Python, an LLM API with structured output, pandas, synthetic resumes, a statistics library for comparisons

**Step-by-step**

1. Write job criteria for three roles.
2. Generate synthetic resumes with recruiter shortlists.
3. Build criteria-based scoring with evidence.
4. Build counterfactual pairs (swapped names, gender, college).
5. Measure agreement and bias.
6. Add masking and re-test.
7. Write the business case and fairness report.

**Deliverables.** Repository, evaluation, fairness report and business case.

**Stretch goals.** Add explanations a candidate could receive.

### T11-26 Meeting-to-action agent for project teams

*IT services · project delivery · Phase 2 · Agents and tool use · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** After client meetings, project teams lose action items or forget to update the tracker. Build an agent that reads a meeting transcript, extracts decisions, action items with owners and due dates, and risks, then proposes tracker updates and a follow-up email that a person approves before anything is sent or changed.

**Business value.** Fewer dropped actions and faster follow-ups to clients. Measure on synthetic meetings: action items found, correct owners and dates, and edits needed before approval.

**Implementation guidelines**

- Extract to a strict schema and show evidence lines.
- Propose changes as a diff the user approves.
- Never send or change anything without approval.
- Test with messy transcripts (interruptions, vague owners).

**Tech stack.** Python, an LLM API with tool use, a task tracker with an API (Jira free tier, GitHub Issues or a mock), an email sandbox (MailHog), FastAPI

**Step-by-step**

1. Write 20 synthetic meeting transcripts with expected actions.
2. Build extraction with evidence.
3. Build tools for the tracker and email.
4. Build the approval screen.
5. Evaluate against expected actions.
6. Improve on messy cases.
7. Write the business case.

**Deliverables.** Repository, test set, evaluation and business case.

**Stretch goals.** Add reminders before due dates.

### T11-27 Prompt and model cost optimisation study

*SaaS · AI operations · Phase 2 · Deploying AI applications · Intermediate · 18–22 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company's LLM bill has grown fast and the CFO wants it cut without hurting quality. Take an existing LLM feature (provided by the trainer), build an evaluation set, then cut cost with prompt shortening, caching, smaller models for easy requests (routing) and batching, measuring quality and cost after each change.

**Business value.** A lower AI bill with the same quality. Measure: cost per 1,000 requests, quality score on the evaluation set, and latency, before and after each change.

**Implementation guidelines**

- Build the evaluation set first and keep it fixed.
- Change one thing at a time and measure.
- Route requests by difficulty with a simple classifier.
- Report quality and cost together in one table.

**Tech stack.** Python, two or more LLM API models (a large and a small one), prompt caching where supported, Redis (response cache), pandas, a trainer-provided feature with logs

**Step-by-step**

1. Build the evaluation set and baseline measurements.
2. Shorten and restructure prompts.
3. Add prompt caching and response caching.
4. Add routing to a smaller model for easy requests.
5. Add batching where latency allows.
6. Measure after each step and build the results table.
7. Write the business case.

**Deliverables.** Repository, evaluation set, results table and business case.

**Stretch goals.** Try a fine-tuned small model for the most common request type.

### T11-28 Agentic customer onboarding for a bank account

*Banking · customer onboarding · Phase 2 · Agents and tool use · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A bank loses many applicants who start opening an account online but give up when documents fail checks. Build an agent that guides applicants, checks synthetic KYC documents (format, readability, name match), explains problems in plain language, calls verification tools, and hands complex cases to a staff member with a summary.

**Business value.** More completed applications and less staff time per account. Measure in scripted sessions: applications completed, wrong approvals (target 0), handovers, and cost per application.

**Implementation guidelines**

- Do verification in tools with fixed rules, not in the model's judgement.
- Model the onboarding as a state machine the agent moves through.
- Never approve; only prepare cases for approval.
- Test with adversarial and confused users.

**Tech stack.** Python, an LLM API with tool use and vision, LangGraph, FastAPI, mock verification APIs, synthetic documents, a chat front end

**Step-by-step**

1. Design the onboarding states and tools.
2. Build mock verification APIs and synthetic documents.
3. Build the agent with LangGraph.
4. Build the handover summary for staff.
5. Write 40 scripted user sessions including difficult ones.
6. Evaluate and improve.
7. Write the business case.

**Deliverables.** Repository, session set, evaluation and business case.

**Stretch goals.** Add Hindi language support.

### T11-29 Clinical guideline assistant with grounded answers

*Healthcare · clinical decision support · Phase 2 · RAG and vector databases · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Doctors in district hospitals need quick answers from long national treatment guidelines. Build a RAG assistant over public treatment guidelines that answers with exact citations, handles tables (such as dosage tables) correctly, refuses questions outside the guidelines, and is evaluated by clinicians or trainers playing that role.

**Business value.** Faster access to approved guidance, with every answer traceable. Measure on a test set: correct answers, correct citations, unsupported claims (target 0) and correct refusals.

**Implementation guidelines**

- Parse tables as tables, not flattened text.
- Check every claim in the answer against the retrieved text.
- Refuse outside the documents and say so clearly.
- Make clear it is reference support, not a diagnosis.

**Tech stack.** Python, an LLM API, pgvector or Qdrant, a PDF parser that keeps tables (for example Docling or Unstructured), public treatment guideline PDFs, Ragas or a custom evaluation

**Step-by-step**

1. Collect public guidelines and parse them, including tables.
2. Build chunking that respects sections and tables.
3. Build hybrid retrieval and re-ranking.
4. Build grounded answer generation with citations.
5. Add a claim-checking step.
6. Evaluate with a 100-question test set and refine.
7. Write the business case.

**Deliverables.** Repository, test set, evaluation and business case.

**Stretch goals.** Add answers in a regional language with the citation in English.

### T11-30 Code migration agent: legacy Java to modern Java

*IT services · application modernisation · Phase 2 · Agents and tool use · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** IT services companies earn large contracts migrating old code, and much of the work is repetitive. Build an agent that upgrades a legacy Java 8 project (a public sample) towards modern Java: plans changes, edits files, compiles, runs tests and fixes failures in a loop, with a human reviewing each pull request.

**Business value.** Faster modernisation projects with controlled quality. Measure: modules migrated with tests passing, human edits needed per change, time and cost compared with manual migration of one module.

**Implementation guidelines**

- Use rule-based tools (OpenRewrite) first, and the LLM for what rules cannot do.
- Run compile and tests after every change; never skip failing tests.
- Keep changes small, one pull request per module.
- Log every agent action for review.

**Tech stack.** Python, an LLM API with tool use (or Claude Code / Codex in automation mode), OpenRewrite (rule-based refactoring), Maven or Gradle, Git, a public legacy Java project

**Step-by-step**

1. Choose the legacy project and measure its tests.
2. Run OpenRewrite recipes and record what they fix.
3. Build the agent loop: plan, edit, build, test, fix.
4. Migrate modules one by one with pull requests.
5. Review each change and record human edits.
6. Compare time and cost with a manual migration of one module.
7. Write the business case.

**Deliverables.** Repository, pull requests, agent logs, comparison and business case.

**Stretch goals.** Add migration from javax to jakarta packages.

### T11-31 Fine-tuning a small model for ticket triage

*IT services · service desk · Phase 2 · Evaluation and guardrails · Advanced · 30–40 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** An IT service desk runs a large LLM on every ticket, which is costly and sends data to an outside provider. Fine-tune a small open model (with LoRA) on labelled tickets to classify category and priority, compare it with the large model and a classic baseline on quality, cost and speed, and serve it locally.

**Business value.** Lower cost and data kept in-house with similar quality. Measure: accuracy and macro-F1 for each approach, cost per 1,000 tickets and latency.

**Implementation guidelines**

- Split data carefully and keep a test set untouched.
- Compare three approaches on the same test set.
- Track training settings and results for every run.
- Measure real serving cost and latency.

**Tech stack.** Python, Hugging Face Transformers and PEFT (LoRA), a small open model (1–3B parameters), a free GPU notebook (Colab or Kaggle), scikit-learn baseline, vLLM or llama.cpp for serving

**Step-by-step**

1. Prepare and label a ticket dataset (public or synthetic).
2. Build the classic baseline.
3. Build the large-model approach with prompting.
4. Fine-tune the small model with LoRA.
5. Evaluate all three.
6. Serve the small model locally and measure.
7. Write the business case.

**Deliverables.** Repository, training logs, comparison and business case.

**Stretch goals.** Add active learning to choose which new tickets to label.

### T11-32 Red-teaming and safety evaluation of a chatbot

*Consumer apps · AI safety · Phase 2 · Evaluation and guardrails · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Before launching a public chatbot, a consumer brand must know how it behaves when users try to make it say harmful, off-brand or confidential things. Build a red-teaming programme: a threat list, automated attack generation, scoring with rules and an LLM judge validated against human labels, fixes, and a launch-readiness report.

**Business value.** A launch decision based on evidence, protecting the brand. Measure: attack success rate before and after fixes, judge agreement with human labels, and legitimate questions wrongly refused.

**Implementation guidelines**

- List risks specific to the brand and the bot's tools.
- Validate the LLM judge against human labels before relying on it.
- Measure over-refusal as well as harmful outputs.
- Re-run the full suite after every fix.

**Tech stack.** Python, an LLM API, promptfoo or garak, a trainer-provided chatbot, pandas, a labelled sample for judge validation

**Step-by-step**

1. Write the risk list and test categories.
2. Build attack sets (hand-written and generated).
3. Build scoring and validate the judge.
4. Run the baseline and analyse failures.
5. Apply fixes (prompts, filters, tool limits) and re-run.
6. Write the launch-readiness report.
7. Write the business case.

**Deliverables.** Attack suite, results before and after, readiness report and business case.

**Stretch goals.** Add the suite to CI so every prompt change is tested.

### T11-33 Multi-agent research and report writer for consultants

*Consulting · market research · Phase 2 · Agents and tool use · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Consultants spend days gathering public information for market-entry reports. Build a multi-agent system (planner, researchers, analyst, writer, fact-checker) that produces a sourced market brief on a given industry from public sources, with every claim linked to a source and a fact-check report.

**Business value.** Research time cut from days to hours with traceable claims. Measure: claims with valid sources, claims failing fact-check, consultant edits needed, and cost per report.

**Implementation guidelines**

- Give each agent a clear role and output format.
- Record the source URL and quoted text for every claim.
- Make the fact-checker independent of the writer.
- Limit steps and spending per report.

**Tech stack.** Python, an LLM API with tool use, LangGraph or a similar framework, a web search API with a free tier, a document store, Markdown or Word export

**Step-by-step**

1. Design the agents and the workflow.
2. Build search and reading tools.
3. Build each agent with its output schema.
4. Build the fact-checker.
5. Generate three reports and review them with trainers.
6. Measure source coverage, fact-check failures and cost.
7. Write the business case.

**Deliverables.** Repository, three sample reports, evaluation and business case.

**Stretch goals.** Add charts generated from sourced numbers.

### T11-34 Production RAG on AWS with monitoring and feedback

*SaaS · AI platform operations · Phase 2 · Deploying AI applications · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A SaaS company's AI help assistant works in demos but nobody knows how it performs for real users, what it costs or when it gets worse. Deploy a RAG assistant on AWS with authentication, streaming answers, tracing of every request, user feedback, cost dashboards, automatic evaluation of sampled traffic and alerts on quality drops.

**Business value.** An AI feature that can be run as a business, with known quality and cost. Measure: latency percentiles, cost per conversation, sampled answer quality over time, and time to detect an injected quality drop.

**Implementation guidelines**

- Trace every request with retrieved chunks, prompts, outputs and cost.
- Evaluate a sample of real traffic automatically every day.
- Store secrets in Secrets Manager; set budget alerts.
- Tear down resources after the demonstration.

**Tech stack.** Python, FastAPI, AWS (ECS Fargate or App Runner, RDS with pgvector, Secrets Manager, CloudWatch), Langfuse or OpenTelemetry tracing, an LLM API

**Step-by-step**

1. Build or reuse a RAG assistant with an evaluation set.
2. Containerise and deploy on AWS with authentication.
3. Add tracing, feedback and cost tracking.
4. Build dashboards for latency, cost and quality.
5. Add daily automatic evaluation and alerts.
6. Inject a quality drop (bad index update) and detect it.
7. Write the runbook and business case.

**Deliverables.** Repository, infrastructure configuration, dashboards, runbook and business case.

**Stretch goals.** Add A/B testing of two prompt versions.

### T11-35 MCP integration layer for an enterprise's internal systems

*Enterprise IT · AI integration · Phase 2 · Agents and tool use · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An enterprise wants staff to use AI assistants with its internal systems (HR, ticketing, inventory) without giving the AI broad access. Build MCP servers for three mock internal systems with per-user authorisation, narrow tools, input validation, audit logging and rate limits, and test them with an assistant client.

**Business value.** Safe, reusable AI access to internal systems. Measure: tasks completed through the tools, unauthorised actions blocked in tests, and tools reused across assistants.

**Implementation guidelines**

- Design narrow tools around tasks, not raw database access.
- Check the user's permissions inside every tool.
- Validate inputs and log every call.
- Test with prompt-injection attempts in data returned by tools.

**Tech stack.** Python or TypeScript MCP SDK, FastAPI mock systems, OAuth-style tokens, an MCP-capable client (Claude Desktop or a custom client), pytest

**Step-by-step**

1. Build three mock internal systems with APIs.
2. Design tools for each system.
3. Build the MCP servers with authorisation and logging.
4. Connect an assistant client and run tasks.
5. Write security tests (wrong user, injected instructions, excessive calls).
6. Document the tools for other teams.
7. Write the business case.

**Deliverables.** Repository, tool documentation, test results and business case.

**Stretch goals.** Add an approval step for tools that change data.

### T11-36 Voice agent for appointment booking

*Healthcare · patient access · Phase 2 · Agents and tool use · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A chain of diagnostic labs misses calls at busy times, and patients book elsewhere. Build a voice agent that answers calls, understands Hindi-English speech, books, reschedules and cancels test appointments through the booking API, confirms details back to the caller, and transfers to staff when needed.

**Business value.** Fewer missed calls and more bookings. Measure in scripted calls: tasks completed, booking errors (target 0), transfers, average call length and cost per call.

**Implementation guidelines**

- Confirm every booking detail back before saving it.
- Keep responses short and allow interruptions.
- Transfer to a person when unsure or when asked.
- Test with different accents, noise and code-mixed speech.

**Tech stack.** Python, speech-to-text and text-to-speech APIs (or open models such as Whisper), an LLM API with tool use, a telephony or WebRTC sandbox, a mock booking API

**Step-by-step**

1. Design the call flows and tools.
2. Build speech input and output.
3. Build the agent with booking tools.
4. Add confirmations and transfer.
5. Script and record 40 test calls with variety.
6. Evaluate and improve.
7. Write the business case.

**Deliverables.** Repository, test calls, evaluation and business case.

**Stretch goals.** Add outbound reminder calls.

### T11-37 AI-powered claims intake for a general insurer

*Insurance · claims · Capstone · Applied GenAI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A motor insurer's claim intake takes days of calls and emails. Build an AI claims intake product: a conversational first notice of loss, photo damage assessment with a vision model (as a suggestion), document extraction, policy checks, fraud signals, and a surveyor workbench, deployed on AWS with evaluation and cost tracking.

**Business value.** Faster claim registration and better surveyor productivity. Measure on synthetic claims: intake completion, extraction accuracy, damage assessment agreement with labels, cost per claim and surveyor time saved.

**Implementation guidelines**

- Keep decisions with surveyors; the AI suggests and explains.
- Build an evaluation set for each AI step.
- Track cost per claim from the start.
- Use synthetic policies, claims and public damage images only.

**Tech stack.** Python, FastAPI, an LLM API with vision and tool use, PostgreSQL with pgvector, a React or Streamlit front end, AWS (ECS, RDS, S3), an evaluation harness

**Step-by-step**

1. Write the requirements with the trainer as the insurer.
2. Build the conversational intake.
3. Build document extraction and policy checks.
4. Build damage assessment suggestions and fraud signals.
5. Build the surveyor workbench.
6. Deploy on AWS with monitoring and evaluation.
7. Present the product and business case.

**Deliverables.** Repository, deployed product, evaluation results and presentation.

**Stretch goals.** Add repair estimate suggestions from a parts price list.

### T11-38 Sales copilot for a B2B SaaS company

*B2B SaaS · sales · Capstone · Applied GenAI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Sales reps at a B2B software company spend more time on preparation and admin than with customers. Build a sales copilot: account research briefs from public information, call summaries with next steps pushed to the CRM after approval, proposal drafts from approved templates and case studies, and pipeline risk alerts.

**Business value.** More selling time per rep and better pipeline hygiene. Measure: preparation time saved in timed trials, CRM fields correctly updated, proposal edits needed, and cost per rep per month.

**Implementation guidelines**

- Ground proposals in approved content only.
- Require approval for every CRM update and email.
- Cite sources in research briefs.
- Evaluate each feature with real-style tasks.

**Tech stack.** Python, an LLM API with tool use, a CRM sandbox (Salesforce Developer Edition or HubSpot free), a vector store, a web search API, a front end, AWS deployment

**Step-by-step**

1. Gather requirements with trainers playing sales reps.
2. Build account research briefs.
3. Build call summaries and CRM updates with approval.
4. Build proposal drafting from templates.
5. Build pipeline risk alerts.
6. Deploy and run timed trials.
7. Present the product and business case.

**Deliverables.** Repository, deployed product, evaluation and presentation.

**Stretch goals.** Add a coaching view comparing calls with top performers.

### T11-39 Regulatory compliance monitoring assistant for a bank

*Banking · regulatory compliance · Capstone · Applied GenAI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A bank's compliance team must track new RBI circulars, find which internal policies they affect and make sure changes are made on time. Build an assistant that ingests public circulars, summarises obligations, maps them to the bank's (synthetic) policies, drafts gap analyses with citations, and tracks actions to closure.

**Business value.** No missed regulatory changes and faster compliance updates. Measure on a set of past circulars: obligations correctly extracted, policies correctly mapped, citations valid and analyst time saved.

**Implementation guidelines**

- Cite the exact paragraph of the circular and of the policy.
- Keep a human compliance officer as the decision maker.
- Evaluate on circulars where the answer is known.
- Version every analysis and decision.

**Tech stack.** Python, an LLM API, a vector store, public RBI circulars, synthetic internal policies, FastAPI, a tracker UI, AWS deployment

**Step-by-step**

1. Collect circulars and write synthetic policies.
2. Build ingestion and obligation extraction.
3. Build policy mapping with retrieval.
4. Build gap analysis drafts with citations.
5. Build the action tracker.
6. Evaluate on past circulars and deploy.
7. Present the product and business case.

**Deliverables.** Repository, deployed product, evaluation and presentation.

**Stretch goals.** Add an alert digest for leadership.

### T11-40 Self-hosted LLM platform for a data-sensitive bank

*Banking · AI platform and LLMOps · Capstone · Applied GenAI · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A bank's risk policy does not allow customer documents to leave its network, so teams cannot use public AI APIs and each builds its own workaround. Build an internal LLM platform: open-weight models served behind one gateway, a shared RAG service, prompt and model versioning, evaluation before every release, usage tracking per team and guardrails for sensitive data.

**Business value.** One governed way for teams to use AI, instead of many unsafe ones. Measure on a simulated set of three internal teams: time for a new team to ship a use case, evaluation pass rate before release, cost per 1,000 requests against a public API, and sensitive-data leaks blocked in a red-team test.

**Implementation guidelines**

- Treat prompts, models and evaluation sets as versioned releases.
- Block releases that fail evaluation, automatically.
- Mask account numbers and personal data before anything is logged.
- Report usage and cost per team.

**Tech stack.** Python, vLLM or Ollama, open-weight models, FastAPI gateway, PostgreSQL with pgvector, an evaluation harness, OpenTelemetry tracing, Docker, AWS (inside a private network), synthetic bank documents

**Step-by-step**

1. Design the platform and agree the gateway API with the trainer.
2. Serve two open-weight models behind the gateway with quotas.
3. Build the shared RAG service over synthetic bank policies.
4. Add prompt and model versioning with an evaluation gate in CI.
5. Add guardrails for sensitive data and run a red-team test.
6. Onboard three simulated team use cases and measure.
7. Present the platform, the results and the business case.

**Deliverables.** Repository, architecture document, evaluation reports, red-team report, usage dashboard and business case.

**Stretch goals.** Add automatic routing that sends simple requests to a smaller model and measure the saving.

## T12 Forward Deployed Engineering (FDE)

Cloud: AWS (default) · 10 h.

> Each project is framed as a customer engagement: discovery, a build inside the customer's systems, deployment, measurement and handover. Every project needs an LLM API key with a spending limit set by the trainer (Claude, OpenAI or Gemini), and cloud deployment uses AWS by default. Use public or synthetic data only; never send real personal or customer data to an external model. Each project reports cost per task alongside quality.

| # | Project | Industry | Level | Effort |
|---|---|---|---|---|
| T12-21 | Lead qualification assistant for a real-estate agency | Real estate · sales operations | Intermediate | 18–22 h |
| T12-22 | Purchase-order matching for a manufacturer's accounts team | Manufacturing · accounts payable | Intermediate | 20–25 h |
| T12-23 | Front-desk policy assistant for a hospital | Healthcare · hospital administration | Intermediate | 18–22 h |
| T12-24 | Order assistant for a restaurant chain on a chat channel | Food service · online ordering | Intermediate | 20–25 h |
| T12-25 | Spreadsheet automation for an MSME owner | MSME · finance and operations | Intermediate | 18–22 h |
| T12-26 | Pilot measurement plan and ROI model for an AI assistant | Professional services · AI adoption | Intermediate | 15–20 h |
| T12-27 | Review tagging and weekly insight report for a D2C brand | Retail · direct-to-consumer brand | Intermediate | 18–22 h |
| T12-28 | ERP purchase-request agent with an approval workflow | Enterprise · procurement | Advanced | 30–40 h |
| T12-29 | Contract intake and clause extraction for a legal team | Legal · contract management | Advanced | 30–40 h |
| T12-30 | Trade-finance document checking for a bank's operations team | Banking · trade finance operations | Advanced | 30–40 h |
| T12-31 | Multi-tenant deployment for three client organisations | SaaS · AI solutions delivery | Advanced | 30–40 h |
| T12-32 | Private-network deployment for a regulated customer | Insurance · IT and security | Advanced | 30–40 h |
| T12-33 | Security review pack for an enterprise AI rollout | Enterprise · information security and compliance | Advanced | 25–35 h |
| T12-34 | Integration layer over legacy systems for a logistics firm | Logistics · IT integration | Advanced | 30–40 h |
| T12-35 | Production evaluation and drift monitoring for a deployed assistant | Enterprise · AI operations | Advanced | 25–35 h |
| T12-36 | Adoption and usage analytics for an AI rollout | Enterprise · change management | Advanced | 25–35 h |
| T12-37 | Forward-deployed engagement: AI for a partner MSME | MSME · operations (partner organisation) | Capstone | 60–80 h |
| T12-38 | Collections assistant for an NBFC with compliance checks | Financial services · NBFC collections | Capstone | 60–80 h |
| T12-39 | Supplier onboarding automation for a manufacturer | Manufacturing · procurement and vendor management | Capstone | 60–80 h |
| T12-40 | Citizen service assistant for a municipal office | Public sector · municipal services | Capstone | 60–80 h |

### T12-21 Lead qualification assistant for a real-estate agency

*Real estate · sales operations · Phase 2 · LLM APIs and prompting · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A real-estate agency gets 600 web enquiries a month and agents call them in arrival order, so serious buyers wait behind casual ones. Build an assistant that reads each enquiry and the follow-up chat, extracts budget, location, timeline and financing status, scores the lead, and writes it into the agency's lead sheet with a suggested next step.

**Business value.** Agents call the best leads first. Measure on 150 synthetic enquiries labelled by an "agent": agreement on hot, warm and cold, time to first call for hot leads in a simulated day, and cost per lead.

**Implementation guidelines**

- Agree the scoring rules with the "agency" in writing before prompting.
- Extract facts first, then score with rules the agency can read.
- Flag missing information instead of guessing it.
- Track cost per lead.

**Tech stack.** Python, an LLM API with structured output, Pydantic, FastAPI, Google Sheets API or a mock CRM, synthetic enquiries

**Step-by-step**

1. Interview the "agency" (trainer) and write the scoring rules.
2. Create and label 150 synthetic enquiries.
3. Build extraction with structured output.
4. Build rule-based scoring on the extracted facts.
5. Write results to the lead sheet through its API.
6. Measure agreement, missing-information flags and cost.
7. Write the business case.

**Deliverables.** Repository, labelled set, evaluation and business case.

**Stretch goals.** Draft a personalised first reply for each hot lead.

### T12-22 Purchase-order matching for a manufacturer's accounts team

*Manufacturing · accounts payable · Phase 2 · LLM APIs and prompting · Intermediate · 20–25 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Before paying a supplier, the accounts team matches the invoice against the purchase order and the goods receipt, line by line. Units, part names and quantities never quite match, so each three-way match takes ten minutes. Build a matching service that reads all three documents, matches lines, explains every difference and routes only real mismatches to a person.

**Business value.** Faster supplier payments with fewer errors. Measure on 200 synthetic document sets with known mismatches: correct matches, mismatches caught, false alarms and minutes saved per set against the timed manual process.

**Implementation guidelines**

- Use the LLM to read and normalise documents; use code to compare numbers.
- Allow tolerances the finance team sets (for example ±2% on price).
- Show the reason for every mismatch next to the source lines.

**Tech stack.** Python, an LLM API with vision and structured output, pandas, PostgreSQL, FastAPI, React, synthetic POs, receipts and invoices

**Step-by-step**

1. Time the manual match on 10 sets.
2. Create 200 synthetic sets with planted mismatches.
3. Build document reading and line normalisation.
4. Build the matching logic with configurable tolerances.
5. Build the review screen for mismatches.
6. Measure accuracy, false alarms and time saved.
7. Write the business case.

**Deliverables.** Repository, test sets, evaluation and business case.

**Stretch goals.** Learn supplier-specific part-name mappings from the team's corrections.

### T12-23 Front-desk policy assistant for a hospital

*Healthcare · hospital administration · Phase 2 · RAG and vector databases · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** Front-desk staff at a hospital answer patients' questions on visiting hours, admission documents, insurance desks and billing rules from a binder of circulars that changes every month. Build an assistant for staff (not patients) that answers from the current circulars with citations, shows the effective date, and never answers medical questions.

**Business value.** Faster, consistent answers at the desk. Measure on 80 staff questions: correct answers with the right circular, refusals of medical questions, and answer time against looking it up in the binder.

**Implementation guidelines**

- Retrieve only the latest version of each circular; keep older ones out of answers.
- Refuse medical advice and route it to clinical staff.
- Show the circular, section and effective date with every answer.

**Tech stack.** Python, an LLM API, pgvector or Chroma, document parsing, FastAPI, React, synthetic hospital circulars

**Step-by-step**

1. Write 30 synthetic circulars with versions and effective dates.
2. Write 80 test questions, including medical ones that must be refused.
3. Build ingestion with version tracking.
4. Build retrieval and grounded answers with citations.
5. Add the refusal rules and test them.
6. Measure correctness, refusals and answer time.
7. Write the business case and a staff guide.

**Deliverables.** Repository, evaluation set and results, staff guide and business case.

**Stretch goals.** Add an "what changed this month" summary for staff.

### T12-24 Order assistant for a restaurant chain on a chat channel

*Food service · online ordering · Phase 2 · Agents, tool use and integrations · Intermediate · 20–25 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A restaurant chain takes phone and chat orders by hand, with mistakes on items, addresses and payments. Build a chat ordering assistant (on a simulated messaging channel) that checks the live menu and stock, builds the order, confirms the total and address, and places it in the chain's order system through its API.

**Business value.** More orders handled at peak hours with fewer mistakes. Measure in 100 scripted conversations: orders placed correctly, items or addresses wrong, hand-offs to staff and average time per order.

**Implementation guidelines**

- Read prices and stock from the system, never from the model.
- Read the full order back and get a clear yes before placing it.
- Hand over to a person on complaints or anything unclear.

**Tech stack.** Python, an LLM API with tool calling, FastAPI, a mock order and menu API, a web chat widget standing in for the messaging channel, PostgreSQL

**Step-by-step**

1. Build the mock menu, stock and order APIs.
2. Define the tools and the conversation flow.
3. Build the assistant with confirmation before ordering.
4. Add hand-off to staff.
5. Write 100 test conversations, including changes of mind and out-of-stock items.
6. Measure order accuracy, hand-offs and time per order.
7. Write the business case.

**Deliverables.** Repository, test conversations, evaluation and business case.

**Stretch goals.** Add Hindi and one regional language, tested by native speakers.

### T12-25 Spreadsheet automation for an MSME owner

*MSME · finance and operations · Phase 2 · Forward-deployed engineering practice · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** The owner of a small trading business spends Sunday evenings copying sales, stock and payment data from three spreadsheets into a summary for the week. Sit with the "owner", automate the weekly summary, add a plain-language commentary written by an LLM from the numbers, and send it to the owner's inbox every Monday.

**Business value.** Hours back every week for the owner, and fewer copy errors. Measure: time spent before and after, errors found when the automated summary was compared with the manual one for four weeks of data, and running cost per month.

**Implementation guidelines**

- Watch the owner do it once and write down every step.
- Compute every number in code; the LLM only writes the commentary.
- Keep it simple enough for the owner to run without the team.

**Tech stack.** Python, pandas, openpyxl, an LLM API, a scheduler (GitHub Actions or cron), email sending, synthetic spreadsheets

**Step-by-step**

1. Shadow the "owner" and document the manual process and its time.
2. Build reading and validation of the three spreadsheets.
3. Build the summary tables and charts.
4. Add the LLM commentary grounded in the numbers.
5. Schedule the weekly email.
6. Compare four weeks of automated and manual summaries.
7. Write the business case and a one-page guide for the owner.

**Deliverables.** Repository, comparison results, owner's guide and business case.

**Stretch goals.** Add an alert when stock of a fast-moving item falls below two weeks of sales.

### T12-26 Pilot measurement plan and ROI model for an AI assistant

*Professional services · AI adoption · Phase 2 · Forward-deployed engineering practice · Intermediate · 15–20 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Many AI pilots end with "people liked it" and no decision. For an assistant built in an earlier project, design the pilot the way a customer's leadership would want it: baseline measurements, success criteria agreed in advance, a usage and quality log, a cost model, and a decision memo at the end of a simulated four-week pilot.

**Business value.** A clear go or no-go decision based on evidence. Measure: whether the memo's numbers can be traced to logged data, the cost per task against the cost of the manual process, and the break-even volume.

**Implementation guidelines**

- Agree success criteria and the baseline before the pilot starts.
- Log every use with outcome, time and cost.
- Show the assumptions in the cost model so leadership can change them.

**Tech stack.** Python, pandas, a usage-logging table in PostgreSQL, a simple dashboard (Streamlit or React), a spreadsheet cost model

**Step-by-step**

1. Interview the "sponsor" and write the success criteria.
2. Measure the baseline for the manual process.
3. Add usage, outcome and cost logging to the assistant.
4. Simulate four weeks of use with realistic volumes.
5. Build the dashboard and the cost model.
6. Calculate the break-even point and sensitivity.
7. Write the one-page decision memo.

**Deliverables.** Measurement plan, dashboard, cost model and decision memo.

**Stretch goals.** Add a model of what changes if the AI API price falls by half.

### T12-27 Review tagging and weekly insight report for a D2C brand

*Retail · direct-to-consumer brand · Phase 2 · LLM APIs and prompting · Intermediate · 18–22 h · Solo · AI: assisted, keep an AI log*

**Problem statement.** A direct-to-consumer brand gets 5,000 reviews and support messages a month across its website and marketplaces, and nobody reads most of them. Build a pipeline that tags each review by product, issue and sentiment, groups recurring issues, and sends the product team a weekly report with quotes and counts.

**Business value.** Product problems found in weeks instead of quarters. Measure on 500 labelled synthetic reviews: tagging accuracy, issues correctly grouped, and the cost of tagging a month of reviews.

**Implementation guidelines**

- Fix the list of issue tags with the product team, and allow "other".
- Quote real reviews as evidence in the report.
- Batch requests to keep the monthly cost low.

**Tech stack.** Python, an LLM API with structured output, embeddings for grouping, pandas, PostgreSQL, an HTML or email report, public or synthetic reviews

**Step-by-step**

1. Agree the tag list with the "product team".
2. Label 500 reviews and keep 200 for testing.
3. Build tagging with structured output and measure it.
4. Group recurring issues with embeddings.
5. Build the weekly report with counts, trends and quotes.
6. Measure accuracy and monthly cost.
7. Write the business case.

**Deliverables.** Repository, labelled set, sample report and business case.

**Stretch goals.** Alert the product team the same day when complaints about one product spike.

### T12-28 ERP purchase-request agent with an approval workflow

*Enterprise · procurement · Phase 2 · Agents, tool use and integrations · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Employees raise purchase requests by email and the procurement team re-types them into the ERP, checks the budget, finds an approved supplier and chases approvals. Build an agent that turns a request email into a complete ERP purchase request, checks budget and supplier rules through MCP tools, and routes it for approval with a clear summary.

**Business value.** Faster purchase cycles and fewer policy breaches. Measure on 120 synthetic requests: complete and correct requests, policy breaches caught, approvals routed to the right person and cycle time against the manual process.

**Implementation guidelines**

- Put budget and supplier rules in code, not in the prompt.
- Give the agent read tools for checks and one write tool for drafts.
- Show approvers a one-screen summary with the rule checks.
- Log every step for audit.

**Tech stack.** Python, an LLM API with tool calling, MCP servers, LangGraph, a mock ERP API (or an open-source ERP sandbox), PostgreSQL, FastAPI

**Step-by-step**

1. Model the procurement rules and the approval matrix.
2. Build MCP tools for budget, supplier and catalogue lookups and draft creation.
3. Build the agent flow from email to draft request.
4. Add the approval routing and summary.
5. Test on 120 requests, including policy breaches and missing details.
6. Measure correctness, breaches caught and cycle time.
7. Write the business case and the audit notes.

**Deliverables.** Repository, MCP servers, test results, audit notes and business case.

**Stretch goals.** Add three-quote comparison for purchases above a set value.

### T12-29 Contract intake and clause extraction for a legal team

*Legal · contract management · Phase 2 · RAG and vector databases · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An in-house legal team receives 80 supplier contracts a month and checks each one against its playbook (liability caps, payment terms, termination, data protection). Build an intake tool that extracts key clauses, compares each with the playbook position, highlights deviations with the clause text, and prepares a review summary for the lawyer.

**Business value.** Lawyers spend their time on deviations, not on reading. Measure on 40 synthetic contracts with planted deviations: clauses found, deviations caught, false flags and review time against reading the whole contract.

**Implementation guidelines**

- Cite the clause text and page for every finding.
- Mark findings as suggestions for the lawyer, never as legal advice.
- Measure misses as carefully as false flags.

**Tech stack.** Python, an LLM API, a vector store, document parsing (PDF and Word), FastAPI, React, synthetic contracts and a playbook

**Step-by-step**

1. Write the playbook and 40 synthetic contracts with known deviations.
2. Build parsing and clause segmentation.
3. Build clause classification and playbook comparison.
4. Build the review screen with clause text side by side.
5. Measure clauses found, deviations caught and false flags.
6. Time reviews with and without the tool.
7. Write the business case.

**Deliverables.** Repository, test contracts, evaluation and business case.

**Stretch goals.** Suggest fallback wording from the playbook for each deviation.

### T12-30 Trade-finance document checking for a bank's operations team

*Banking · trade finance operations · Phase 2 · LLM APIs and prompting · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** When an exporter presents documents under a letter of credit, bank staff check the invoice, bill of lading, packing list and certificate of origin against the credit's terms and against each other. Discrepancies cause delays and fees. Build a checker that extracts the key fields from every document, compares them with the credit and each other, and lists discrepancies with evidence for the checker to confirm.

**Business value.** Faster, more consistent document checks. Measure on 50 synthetic document sets with planted discrepancies: discrepancies found, false flags and checking time against the manual process.

**Implementation guidelines**

- Encode the comparison rules (names, amounts, dates, ports, quantities) in code.
- Show each discrepancy with the two conflicting values and their sources.
- Leave the final decision to the bank's checker.

**Tech stack.** Python, an LLM API with vision and structured output, Pydantic, PostgreSQL, FastAPI, React, synthetic trade documents

**Step-by-step**

1. Create 50 synthetic document sets with known discrepancies.
2. Define the fields and rules for each document type.
3. Build extraction for each document type and measure it.
4. Build the cross-document and credit-terms checks.
5. Build the checker's review screen.
6. Measure discrepancies found, false flags and time saved.
7. Write the business case.

**Deliverables.** Repository, test sets, evaluation and business case.

**Stretch goals.** Add a sanctions-list screening step for parties and ports.

### T12-31 Multi-tenant deployment for three client organisations

*SaaS · AI solutions delivery · Phase 2 · Deploying into the customer's environment · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A small AI solutions company has sold the same document assistant to three clients. Each client's data must stay separate, each wants its own branding and settings, and each needs its own usage report and bill. Turn a single-customer assistant into a multi-tenant deployment with isolated data, per-tenant configuration, usage metering and one-command onboarding of a new client.

**Business value.** New clients onboarded in hours, not weeks, with no data leaking between them. Measure: time to onboard a fourth client, isolation test results, and the accuracy of per-tenant usage and cost reports.

**Implementation guidelines**

- Decide the isolation model and write down why.
- Test isolation by trying to read another tenant's data on purpose.
- Meter usage per tenant at the gateway.

**Tech stack.** Python, FastAPI, PostgreSQL with row-level security or a schema per tenant, a vector store with per-tenant collections, Terraform, Docker, AWS, an LLM API

**Step-by-step**

1. Choose and document the isolation model.
2. Add tenant identity to every request, query and index.
3. Add per-tenant configuration and branding.
4. Build usage metering and a monthly report per tenant.
5. Script onboarding of a new tenant.
6. Run isolation tests and onboard a fourth tenant.
7. Write the business case and the operations guide.

**Deliverables.** Repository, isolation test report, usage reports, onboarding script and business case.

**Stretch goals.** Let a tenant bring its own LLM API key and region.

### T12-32 Private-network deployment for a regulated customer

*Insurance · IT and security · Phase 2 · Deploying into the customer's environment · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** An insurer will allow an AI assistant only if nothing is reachable from the internet, data stays in its account and region, and its security team can review everything. Deploy an assistant into a simulated customer account with private subnets, private endpoints for storage and the model service, no public IPs, encrypted storage, audit logging and access through the company's single sign-on.

**Business value.** An AI solution that passes the customer's security review instead of stalling in it. Measure: the security checklist items passed, the time to answer the security team's questionnaire, and the monthly running cost.

**Implementation guidelines**

- Start from the customer's security checklist and design to it.
- Prove "no public access" with a scan, not a statement.
- Keep costs within the training budget; destroy the environment after the review.

**Tech stack.** Terraform, AWS (VPC, private subnets, VPC endpoints, ECS Fargate, S3 with encryption, CloudTrail, IAM Identity Center) or the Azure equivalents, Docker, an LLM service reachable privately (Amazon Bedrock or Azure OpenAI) or a self-hosted open-weight model

**Step-by-step**

1. Write the customer's security checklist and the architecture to meet it.
2. Build the network and private endpoints with Terraform.
3. Deploy the assistant with encryption and audit logging.
4. Set up single sign-on for users.
5. Scan for public exposure and fix findings.
6. Answer a standard vendor security questionnaire with evidence.
7. Write the business case and the handover pack.

**Deliverables.** Terraform code, architecture diagram, scan results, completed questionnaire and handover pack.

**Stretch goals.** Add a break-glass access procedure and test it.

### T12-33 Security review pack for an enterprise AI rollout

*Enterprise · information security and compliance · Phase 2 · Forward-deployed engineering practice · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** Enterprise AI projects often wait months for security and privacy approval. For an assistant built in an earlier project, prepare the pack a customer's security, privacy and risk teams expect: architecture and data-flow diagrams, a threat model including prompt injection, a data-protection impact assessment under India's DPDP Act, access controls, logging, an incident plan, and evidence from tests.

**Business value.** Shorter approval time for AI projects. Measure: the questions in a sample enterprise security review that the pack answers with evidence, the findings from a red-team test that were fixed, and reviewer feedback from a faculty or industry panel.

**Implementation guidelines**

- Trace every claim in the pack to a test, a config file or a log.
- Include AI-specific threats: prompt injection, data leakage, tool misuse.
- Be plain about what is not yet controlled.

**Tech stack.** Threat-modelling templates (STRIDE), draw.io, an LLM red-teaming tool (for example promptfoo or garak), the assistant's repository, a DPIA template

**Step-by-step**

1. Draw the architecture and data flows, marking personal data.
2. Run a threat model and list controls.
3. Red-team the assistant and fix the top findings.
4. Write the DPIA and the data-retention rules.
5. Document access control, logging and the incident plan.
6. Answer a sample security questionnaire from the pack.
7. Present the pack to a review panel.

**Deliverables.** The security review pack, red-team results, fixes and panel feedback.

**Stretch goals.** Map the controls to ISO 27001 Annex A or SOC 2 criteria.

### T12-34 Integration layer over legacy systems for a logistics firm

*Logistics · IT integration · Phase 2 · Agents, tool use and integrations · Advanced · 30–40 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A logistics firm wants an assistant that answers "where is my shipment and when will it arrive?", but the answers live in a 15-year-old SOAP service, a SQL Server database and a carrier's REST API. Build an integration layer that exposes these systems as clean, permissioned MCP tools, with caching and error handling, and an agent that uses them to answer staff and customer questions.

**Business value.** One assistant over many systems, without rewriting them. Measure on 100 test questions: correct answers, answer time against a staff member checking three screens, and behaviour when one system is down.

**Implementation guidelines**

- Do not change the legacy systems; wrap them.
- Give each tool a clear contract and permissions; read-only first.
- Handle a slow or failed system without a wrong answer.

**Tech stack.** Python, zeep (SOAP), SQLAlchemy, httpx, the MCP Python SDK, an LLM API, Redis, Docker, mock legacy services (provided or built by the team)

**Step-by-step**

1. Build or set up the mock SOAP service, database and carrier API.
2. Write a typed client for each system.
3. Expose them as MCP tools with permissions.
4. Add caching and timeouts with clear "not available" results.
5. Build the agent and test it on 100 questions.
6. Test with each system switched off in turn.
7. Write the business case and the integration guide.

**Deliverables.** Repository, MCP servers, test results, failure tests and business case.

**Stretch goals.** Add proactive delay alerts when the carrier's ETA changes.

### T12-35 Production evaluation and drift monitoring for a deployed assistant

*Enterprise · AI operations · Phase 2 · Evaluation and guardrails · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** After go-live, a customer's assistant slowly gets worse: documents change, users ask new kinds of questions and the model provider updates its model. Build the monitoring a forward-deployed team leaves behind: sampled online evaluation, user feedback, topic drift detection, cost and latency tracking, and a weekly health report with alerts.

**Business value.** Problems found by the team before the customer finds them. Measure in a simulated month with planted changes (stale documents, a new question type, a model change): problems detected, days to detection and false alarms.

**Implementation guidelines**

- Sample production traffic; do not judge every request.
- Calibrate the judge against human labels before using it.
- Alert on trends, not single bad answers.

**Tech stack.** Python, an LLM-as-judge rubric, embeddings for drift detection, PostgreSQL, OpenTelemetry, Grafana or a simple dashboard, scheduled jobs

**Step-by-step**

1. Define health measures and thresholds with the "customer".
2. Log requests, answers, feedback, cost and latency.
3. Build sampled online evaluation with a calibrated judge.
4. Build topic drift detection on question embeddings.
5. Build the weekly report and alerts.
6. Simulate a month with planted changes and measure detection.
7. Write the business case and the runbook.

**Deliverables.** Repository, dashboard, simulation results, runbook and business case.

**Stretch goals.** Add automatic regression tests from every confirmed bad answer.

### T12-36 Adoption and usage analytics for an AI rollout

*Enterprise · change management · Phase 2 · Forward-deployed engineering practice · Advanced · 25–35 h · Pair · AI: assisted, keep an AI log*

**Problem statement.** A company has rolled out an AI assistant to 2,000 employees and leadership asks whether anyone uses it and whether it helps. Build the analytics: adoption by team and role, repeat use, tasks completed, time saved from in-app feedback, and the reasons people stop using it, with a plan to raise adoption in the teams that lag.

**Business value.** Decisions on where to expand, fix or stop. Measure on simulated usage data for 2,000 users over 8 weeks: the questions leadership asked that the dashboard answers, segments correctly identified as lagging, and the cost per active user.

**Implementation guidelines**

- Define "active user" and "task completed" with the sponsor before building.
- Protect privacy: report by team, never by named employee.
- Pair numbers with the reasons from feedback.

**Tech stack.** Python, pandas, PostgreSQL, a dashboard tool (Metabase, Superset or Streamlit), an LLM API to group free-text feedback, synthetic usage logs

**Step-by-step**

1. Agree the definitions and leadership's questions.
2. Generate realistic synthetic usage and feedback data.
3. Build the data model and the adoption measures.
4. Group feedback themes with an LLM and check them.
5. Build the dashboard.
6. Find the lagging teams and write an adoption plan.
7. Present to "leadership" with the business case.

**Deliverables.** Repository, dashboard, adoption plan and business case.

**Stretch goals.** Design an A/B test of in-app tips to raise repeat use.

### T12-37 Forward-deployed engagement: AI for a partner MSME

*MSME · operations (partner organisation) · Capstone · Forward Deployed Engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Work as a forward-deployed team with a real small business or college department arranged by LPU. Discover where AI can save time or money, agree success measures, build and deploy a solution on the partner's own (non-personal or consented) data, train their staff, and measure results after two weeks of use.

**Business value.** A measured improvement for a real organisation, the strongest proof of forward-deployed skill. Measure: the success measures agreed with the partner, compared before and after two weeks of use.

**Implementation guidelines**

- Agree scope, data handling and success measures in writing with the partner.
- Use only data the partner is allowed to share; remove personal data.
- Build the smallest solution that moves the agreed measure.
- Train users and collect feedback during use.

**Tech stack.** Chosen to fit the partner: an LLM API, a vector store or tools, a simple front end, deployment on AWS or the partner's systems

**Step-by-step**

1. Run discovery interviews and map the process.
2. Choose the use case and agree success measures.
3. Build a prototype and test it with users.
4. Deploy and train staff.
5. Run two weeks of real use and collect measurements.
6. Improve from feedback.
7. Present results to the partner and LPU.

**Deliverables.** Discovery notes, agreement, deployed solution, results report and presentation.

**Stretch goals.** Write a handover guide so the partner can run it without the team.

### T12-38 Collections assistant for an NBFC with compliance checks

*Financial services · NBFC collections · Capstone · Forward Deployed Engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A non-banking finance company's collections team contacts thousands of borrowers a month. Messages must follow the RBI's fair-practices rules (timing, tone, no threats, correct amounts), and agents lose time writing them and looking up account details. Build an assistant inside the team's workflow that prioritises accounts, drafts compliant messages and call notes from account data, checks every draft against the rules, and logs approved actions to the loan system.

**Business value.** More borrowers contacted on time with fewer compliance breaches. Measure on a synthetic portfolio of 2,000 accounts: drafts passing compliance checks, breaches caught, agent time per account and the share of accounts contacted in the right window.

**Implementation guidelines**

- Encode timing, amount and wording rules in code and test them.
- Every message is approved by an agent before it is sent.
- Keep an audit trail that a compliance officer can review.
- Use synthetic data only; no real borrower details.

**Tech stack.** Python, an LLM API, a rules engine for compliance checks, FastAPI, PostgreSQL, React, a mock loan-management API, Docker, AWS, synthetic borrower data

**Step-by-step**

1. Map the collections process and the compliance rules with the "client".
2. Build the synthetic portfolio and the mock loan API.
3. Build prioritisation from due dates, amounts and history.
4. Build drafting with compliance checks and the approval screen.
5. Log approved actions back to the loan system.
6. Simulate a month and measure against the manual process.
7. Present to the "client" with the audit trail and business case.

**Deliverables.** Repository, compliance test suite, simulation results, audit report and presentation.

**Stretch goals.** Add a dashboard for the compliance officer with sampled conversations.

### T12-39 Supplier onboarding automation for a manufacturer

*Manufacturing · procurement and vendor management · Capstone · Forward Deployed Engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** A manufacturer takes three weeks to onboard a new supplier: forms by email, GST and PAN checks, bank details, quality certificates and approvals across four teams. Build an onboarding portal with an AI assistant that guides the supplier, reads uploaded documents, checks them against the form and the rules, tracks approvals and creates the supplier in the ERP once everyone has signed off.

**Business value.** Suppliers onboarded in days, with fewer errors in master data. Measure on 60 simulated suppliers: onboarding time, documents rejected for the right reasons, data errors reaching the ERP and approvals completed on time.

**Implementation guidelines**

- Validate identifiers with checksums and mock verification APIs, not with the LLM.
- Show each approver only what they need to approve.
- Keep supplier documents encrypted and access-logged.
- Measure end to end, from invitation to ERP record.

**Tech stack.** Python, an LLM API with vision, FastAPI, PostgreSQL, React, a workflow engine or state machine, a mock ERP and mock verification APIs, S3, Docker, AWS

**Step-by-step**

1. Map the current process and time each step with the "procurement team".
2. Build the supplier portal and document upload.
3. Build document reading and cross-checks.
4. Build the approval workflow and notifications.
5. Create the supplier in the mock ERP after approval.
6. Simulate 60 suppliers and measure.
7. Hand over with a runbook and present the results.

**Deliverables.** Repository, simulation results, runbook and presentation.

**Stretch goals.** Add periodic re-verification when certificates expire.

### T12-40 Citizen service assistant for a municipal office

*Public sector · municipal services · Capstone · Forward Deployed Engineering · Capstone · 60–80 h · Team of 3–4 · AI: assisted, AI log and review*

**Problem statement.** Citizens visit a municipal office several times for one certificate or permit because they bring the wrong documents. Build an assistant in English, Hindi and one regional language that explains each service's documents, fees and steps from the office's official circulars, checks a citizen's uploaded documents for completeness, books a counter slot and gives staff a summary when the citizen arrives.

**Business value.** Fewer repeat visits and shorter queues. Measure on 150 scripted citizen cases: correct document lists, incomplete applications caught before the visit, language quality rated by native speakers, and estimated repeat visits avoided.

**Implementation guidelines**

- Answer only from official circulars, with the circular named.
- Design for low-bandwidth phones and first-time users.
- Test every language with native speakers, not only with metrics.
- Do not store citizens' documents after the check.

**Tech stack.** Python, an LLM API, RAG over synthetic municipal circulars, speech-to-text for voice questions, FastAPI, React (mobile-first), PostgreSQL, a mock booking API, AWS

**Step-by-step**

1. Write synthetic circulars for 10 common services.
2. Build retrieval and grounded answers in three languages.
3. Build the document completeness check.
4. Build slot booking and the staff summary.
5. Test 150 scripted cases with native speakers.
6. Measure accuracy, completeness checks and language quality.
7. Present to a panel acting as the municipal office.

**Deliverables.** Repository, evaluation results, language review notes and presentation.

**Stretch goals.** Add status updates by SMS when an application moves to the next stage.
