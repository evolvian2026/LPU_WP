# Addendum: Cloud Scope (Deployment-Focused): Azure or AWS

**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)
**Date:** December 2026
**Amends:** *LPU Training Delivery Scope & Track Feasibility Review (290 Hours)* and *LPU Technical Training Mandate: Track Review*  
**Revision (December 2026):** updated to LPU's revised hours, 290 per track (Phase 1 170 h + Phase 2 120 h, at 5 hours a day). Cloud blocks are about a sixth shorter; the scope and the deployment standard are unchanged.

---

## 1. What this addendum sets

**Decision:** cloud content in every track covers **application deployment and hosting only**. Deep cloud architecture and infrastructure administration are out of scope.

**Cloud choice:** LPU can deliver the cloud content on **either Microsoft Azure or AWS**. The hours, learning outcomes, labs and capstone standard are the same on both. Only the service names change (§2).

In practice:

1. **A 25 h "Cloud Deployment Essentials" module** runs in the four development tracks (T1 Java, T2 .NET, T3 JavaScript, T9 Python), on the chosen cloud. **T2 .NET Full Stack uses AWS**, as specified for that track. It replaces the earlier 20 h "Cloud-Native Delivery" module, and every track totals **290 h**.
2. **Five other tracks get a shorter, role-specific cloud block inside their existing hours:** T4 SDET, T5 Data (engineer lane only), T8 Cybersecurity, T11 GenAI and T12 Forward Deployed Engineering.
3. **T7 is "DSA, DevOps & Cloud", the original #3 rescoped to fit 290 h.** Alongside 84 h of DSA and the 30 h AI module it teaches deployment pipelines on the chosen cloud (~53 h). API Lifecycle, infrastructure administration, Kubernetes, Terraform and SRE operations are out.
4. **T6, T10 and the T5 analyst lane have no cloud module.** Their job lanes don't need one.
5. **Every development capstone must be live on the chosen cloud** and meet one deployment standard (§7).

### How to choose the cloud

| Rule | Detail |
|---|---|
| **One cloud per batch** | Each batch learns one cloud in depth. The 290 h has no room to teach both properly. Different batches, and different tracks, may use different clouds. |
| **Choose by the batch's target recruiters** | **Azure** suits batches aimed at services and consulting firms with large Microsoft practices. **AWS** suits batches aimed at product companies, startups and GCCs that run on AWS. |
| **T2 .NET Full Stack runs on AWS** | Specified for that track. AWS hosts .NET well: Elastic Beanstalk has a .NET platform, ECS runs .NET containers, Lambda has a managed .NET runtime, and RDS offers SQL Server Express or PostgreSQL. |
| **Demand is comparable** | 2026 job postings show Azure at 19.2% and AWS at 17.1% (PrepNPlaced). Neither choice disadvantages students. |
| **Check lab access and trainers** | Confirm student lab accounts (§8) and certified trainers for the chosen cloud before the batch starts. |
| **Hand out the equivalence table** | Every student gets the §2 table, so they can name the matching service on the other cloud in interviews. Deployment skills transfer well. |

### Default cloud by track

A starting point, not a rule: switch a batch to the other cloud when its target recruiters point that way, and confirm with DCS data on where each track's offers come from. In short, the Tier 1 volume tracks default to Azure and the specialist and premium tracks to AWS. The T5 analyst lane, T6 and T10 have no cloud module, so they need no choice.

| Track | Default cloud | Why |
|---|---|---|
| T1 Java Full Stack | **Azure** | Most batches aim at the mass recruiters, whose Microsoft practices are large. Use AWS for a batch aimed at product companies or GCCs. |
| T2 .NET Full Stack | **AWS (fixed)** | Specified for the track. |
| T3 JavaScript Full Stack | **Azure** | Same reasoning as T1: mostly mass-recruiter batches. |
| T4 Software Testing & SDET | **Azure** | Aimed at the mass recruiters' testing practices. |
| T5 Data, engineer lane | **Azure** | Pairs with Power BI and Azure Databricks, the stack used by the services firms' data practices and the Big 4. |
| T7 DSA, DevOps & Cloud | **AWS** | Aimed at product companies, startups and GCCs, many of which run on AWS. |
| T8 Cybersecurity | **Either** | Match the batch's target employers: Big 4 and Microsoft-heavy clients point to Azure; product firms and GCCs point to AWS. |
| T9 Python Backend & AI | **AWS** | Aimed at product companies, startups and GCCs. |
| T11 Applied GenAI & Agentic AI Engineering | **AWS** | Same target employers as T9. |
| T12 Forward Deployed Engineering | **AWS** | Same as T11, which it shares most labs with. Switch to Azure when the partner organisation for the capstone runs on Microsoft. |

---

## 2. Service equivalence: the same eight capabilities on either cloud

| Capability | AWS | Microsoft Azure | What students can do by the end |
|---|---|---|---|
| **Identity & access** | IAM (users, roles, policies) | Microsoft Entra ID + Azure RBAC + managed identities | Grant least-privilege access to people and apps; give apps an identity instead of keys; enforce MFA; keep secrets out of code |
| **Virtual machines** | EC2 (+ Elastic IP, security groups) | Azure Virtual Machines (+ static public IP, network security groups) | Launch a VM, open only the needed ports, deploy an app behind Nginx on a fixed address |
| **Object storage & static hosting** | S3 (pre-signed URLs, bucket policies) | Azure Blob Storage (static website, SAS tokens) | Host a React build; handle file uploads with time-limited links; block public access |
| **Managed relational database** | RDS (MySQL / PostgreSQL) | Azure Database for PostgreSQL / MySQL (flexible server) | Provision a database, connect an app securely, back up and restore |
| **Container registry & hosting** | ECR + ECS on Fargate | Azure Container Registry + Azure Container Apps | Containerise with Docker, push an image, run it as a scalable service, roll out a new version |
| **Managed app platform** | Elastic Beanstalk | Azure App Service (with deployment slots) | Deploy Spring Boot, Node or Python apps without managing servers; manage settings; roll back |
| **Serverless functions** | Lambda (+ API Gateway as HTTP trigger) | Azure Functions (HTTP and Blob triggers) | Deploy event- and HTTP-triggered functions with scoped permissions |
| **Monitoring & logs** | CloudWatch (logs, dashboards, alarms) | Azure Monitor (Log Analytics, Application Insights, alerts) | Read logs, build a dashboard, alert on errors or latency, debug a failed deployment |

**Supporting topics, taught only as far as deployment needs them:**

| Topic | AWS | Azure |
|---|---|---|
| Networking basics | Default VPC, security groups | Default virtual network, network security groups |
| Load balancing | Application Load Balancer basics | Container Apps / App Service built-in ingress |
| Cost guardrails | AWS Budgets, billing alarms | Azure Cost Management budgets and alerts |
| CI/CD sign-in | GitHub Actions with OIDC to an IAM role | GitHub Actions with workload identity federation to Entra ID |

---

## 3. Out of scope (both clouds)

| Excluded area | AWS examples | Azure examples |
|---|---|---|
| Cloud architecture design | Multi-region HA/DR, Well-Architected reviews | Multi-region HA/DR, Well-Architected reviews |
| Network engineering | Custom VPC design, Transit Gateway, VPN, Direct Connect | Custom VNet design, Virtual WAN, VPN Gateway, ExpressRoute |
| Infrastructure administration | Organizations, multi-account set-up, Systems Manager at scale | Management groups, landing zones, Azure Arc / Update Manager at scale |
| Container orchestration beyond the managed service | EKS / Kubernetes | AKS / Kubernetes |
| Infrastructure as Code in depth | Terraform, advanced CloudFormation / CDK | Terraform, advanced Bicep / ARM |
| Data and analytics platforms | Redshift, EMR, Glue, Kinesis in depth | Synapse, Data Factory, HDInsight, Event Hubs in depth |
| Cost and governance programmes | FinOps, Control Tower | FinOps, Azure Policy at scale |

---

## 4. The core module: Cloud Deployment Essentials (25 h)

Used in **T1 Java Full Stack, T2 .NET Full Stack (on AWS), T3 JavaScript Full Stack and T9 Python Backend & AI Apps**, in Phase 2 after the backend framework is taught. The labs deploy the student's own track application.

| Block | Hours | AWS batch | Azure batch | Lab outcome |
|---|---|---|---|---|
| Account, cost guardrails & identity | 2 | IAM, Budgets | Entra ID, RBAC, Cost Management | Sandbox with MFA, a least-privilege deploy identity and a budget alert |
| Hosting on a virtual machine | 4 | EC2 | Virtual Machines | Backend running behind Nginx on a fixed public address |
| Static front end & file storage | 3 | S3 | Blob Storage | React build hosted; uploads with time-limited links |
| Managed database | 2 | RDS | Azure Database for PostgreSQL/MySQL | App connected; backup taken and restored |
| Managed app platform | 3 | Elastic Beanstalk | App Service | Same app deployed without servers; rolling update and rollback (slot swap on Azure) |
| Containers | 5 | Docker, ECR, ECS (Fargate) | Docker, ACR, Container Apps | Image pushed to the registry; service running behind ingress; new version rolled out |
| Serverless | 2 | Lambda (+ API Gateway trigger) | Azure Functions | HTTP- and storage-triggered functions with scoped permissions |
| Monitoring & troubleshooting | 2 | CloudWatch | Azure Monitor, Application Insights | Dashboard, error alert, a broken deployment debugged from the logs |
| Continuous deployment | 2 | GitHub Actions → Beanstalk / ECS | GitHub Actions → App Service / Container Apps | Push-to-deploy pipeline with short-lived credentials (no stored keys) |
| **Total** | **25** | | | |

**Optional certification:** AWS Certified Cloud Practitioner (AWS batches) or Microsoft **AZ-900** Azure Fundamentals (Azure batches). The deployment practical in §7 is the real assessment.

---

## 5. Track-by-track cloud coverage

**Key:** ● in depth · ◐ applied, for this role only · blank = not covered. Columns are the capabilities in §2, and coverage is the same on either cloud.

| Track | Cloud hours | Identity | VMs | Storage | Database | Containers | App platform | Serverless | Monitoring |
|---|---|---|---|---|---|---|---|---|---|
| T1 Java Full Stack | **25** | ● | ● | ● | ● | ● | ● | ● | ● |
| T2 .NET Full Stack (AWS) | **25** | ● | ● | ● | ● | ● | ● | ● | ● |
| T3 JavaScript Full Stack | **25** | ● | ● | ● | ● | ● | ● | ● | ● |
| T9 Python Backend & AI Apps | **25** | ● | ● | ● | ● | ● | ● | ● | ● |
| T7 DSA, DevOps & Cloud | **~53** | ● | ● | ● | ● | ● | ● | ● | ● |
| T8 Cybersecurity & Secure Cloud | **21** | ● | ◐ | ● | ◐ | ◐ | | ◐ | ● |
| T4 Software Testing & SDET | **12** | ◐ | ◐ | ◐ | | | ◐ | | ◐ |
| T5 Data, engineer lane | **8** + storage inside Databricks block | ◐ | | ● | ◐ | | | ◐ | ◐ |
| T11 Applied GenAI & Agentic AI Engineering | **8** | ◐ | | ◐ | | ◐ | | ● | ◐ |
| T12 Forward Deployed Engineering | **8** | ● | | ◐ | | ◐ | | ◐ | ◐ |
| T6 Enterprise Platforms | 0 | | | | | | | | |
| T5 Data, analyst lane | 0 | | | | | | | | |
| T10 Product Engineering | 0 | | | | | | | | |

### What the shorter blocks cover

- **T4 SDET: "CI/CD & cloud test environments" (12 h).** Docker basics 2 · GitHub Actions test pipelines 3 · deploying the app under test to a VM or the app platform 2 · test reports to object storage 1 · reading logs to triage failures 2 · identity for CI 2.
- **T5 engineer lane (8 h + storage within the Databricks block).** Object storage as the data lake and the managed database as a source system, serverless functions for event-triggered ingestion, identities for pipelines, alerts for pipeline failures. Databricks runs on both clouds (Databricks on AWS / Azure Databricks). Each cloud's data warehouse and ETL services stay out of scope.
- **T8 Cybersecurity: "Securing cloud deployments" (21 h).** Identity & least privilege 5 · network security groups and exposure 4 · storage security & encryption 3 · database access & encryption 3 · securing container and serverless deployments (secrets, registry image scanning) 3 · logging and alerts for detection 3. *Audit logging uses CloudTrail on AWS or the Activity Log on Azure, the one addition to the eight capabilities. Security work needs it.*
- **T11 GenAI: "Deploying AI applications" (8 h).** A RAG or agent app packaged as a container or serverless function, documents in object storage, scoped identity, and monitoring for latency, errors and usage.
- **T12 FDE: "Deploying into the customer's environment" (8 h).** Containers and serverless 2 · private networking, secrets and scoped identity, including cross-account access to a separate "customer" account 2 · infrastructure as code basics (Terraform) 2 · monitoring, alerts and usage reporting 2. *Terraform appears only here, because forward-deployed engineers hand over environments the customer can rebuild.*
- **T5 analyst lane, T6, T10.** No module. Analyst recruiters screen on SQL, Excel and Power BI, so the analyst lane spends those hours on Power BI/DAX instead. Enterprise platforms are hosted SaaS. T10's focus is interviews and system design; its students may deploy their capstone on the managed app platform using the T1 lab guides, self-paced.

---

## 6. Phase 2 with the cloud blocks

Every track stays at **170 h (Phase 1) + 120 h (Phase 2) = 290 h**, the same for Azure and AWS batches. Phase 2 also carries 15 h of the AI Literacy & AI-Assisted Engineering module. The 290-hour review (§4.4) lists every change from the 340 h plan.

| Track | Phase 2 now | Cloud hours: 340 h plan → 290 h plan |
|---|---|---|
| **T1 Java FS** | Spring Boot, JPA, REST, Security & microservices intro 40 · **Cloud Deployment Essentials 25** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 30 → **25** |
| **T2 .NET Full Stack *(new)*** | ASP.NET Core, EF Core, Identity/JWT & xUnit 40 · **Cloud Deployment Essentials on AWS 25** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 30 → **25** |
| **T3 JavaScript FS** | Node/Express 24 · databases 12 · testing 4 · **Cloud Deployment Essentials 25** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 30 → **25**; Next.js stays an elective |
| **T9 Python Backend & AI** | REST/auth/ORM 16 · LLM & RAG 20 · async & testing 4 · **Cloud Deployment Essentials 25** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 30 → **25** |
| **T4 SDET** | frameworks 25 · API testing 25 · **CI/CD & cloud test environments 12** · performance & mobile 3 · AI-Assisted Engineering 15 · capstone 25 · ISTQB/interview 15 | 15 → **12**, on the chosen cloud |
| **T5 Data, engineer** | modelling 12 · Spark 25 · **Databricks with cloud data lake 16** · **cloud for data pipelines 8** · Airflow/dbt 4 · AI-Assisted Engineering 15 · capstone 25 · cert 15 | 10 → **8** + storage inside Databricks |
| **T5 Data, analyst** | Power BI/DAX 25 · cases 12 · Python analytics 16 · ML 12 · AI-Assisted Engineering 15 · capstone 25 · cert 15 | **0**: no cloud block |
| **T8 Cybersecurity** | VAPT 32 · **Securing cloud deployments 21** · GRC & IR 12 · AI-Assisted Engineering 15 · capstone 25 · cert 15 | 25 → **21**, scoped to deployments |
| **T11 GenAI** | LLM APIs 8 · RAG 17 · agents 17 · evals 8 · fine-tuning & LLMOps 7 · **cloud deployment 8** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 10 → **8** |
| **T12 FDE** | LLM APIs 8 · RAG 12 · agents & integrations 13 · evals 8 · forward-deployed practice 16 · **deploying into the customer's environment 8** · AI-Assisted Engineering 15 · capstone 25 · interview 15 | 10 → **8** |

**What the shorter core module keeps:** all nine capabilities and every lab outcome. The hour comes off each of identity, database, containers, serverless and continuous deployment, so labs run with prepared starter templates and fewer repeat runs. The 90-minute deployment practical and the capstone deployment standard are unchanged.

### T7: DSA, DevOps & Cloud (the rescoped #3, Azure or AWS)

| Block | #3 as proposed (~390 h) | T7 after (290 h) |
|---|---|---|
| Language | 50 | 16, a refresher (entry needs one language) |
| DSA | 100 | 84: 72 in Phase 1, then advanced DSA & mock coding rounds 12 in Phase 2 |
| SQL & CS fundamentals | not included | 17 |
| DevOps | 110 | 50: Linux & shell 24 · Git & CI 8 · **Docker 18** |
| Cloud | 60 | **~53, deployment only:** cloud deployment foundations 12 (IAM/EC2/S3/RDS or Entra ID/VMs/Blob/Azure Database) · **container registry & hosting 17** (ECR/ECS or ACR/Container Apps) · **app platform & serverless 8** (Beanstalk/Lambda or App Service/Functions) · **CI/CD to the cloud 8** · **monitoring & release practices 8** (CloudWatch or Azure Monitor) |
| AI Literacy & AI-Assisted Engineering | not included | 30: 15 in each phase |
| API Lifecycle | 25 | 0: API work sits inside the development tracks |
| Capstone, mocks, certification | 45 | 40: capstone 25 · certification/interview 15 |
| **Total** | **~390 (134% of 290)** | **290 (Phase 1 170 + Phase 2 120)** |

- **Role outcomes:** DevOps / cloud engineer trainee and build & release engineer at product companies, GCCs and services firms' cloud practices, where coding rounds are DSA-heavy.
- **Certifications:**

  | | AWS batch | Azure batch |
  |---|---|---|
  | Foundation | AWS Certified Cloud Practitioner | AZ-900 Azure Fundamentals |
  | Stretch (deployment-centred) | AWS Certified Developer – Associate | AZ-204 Developing Solutions for Microsoft Azure |

  The stretch exams focus on deployment, so they fit this scope better than the architect or administrator exams.
- **Electives (outside the 290 h):** Kubernetes and Terraform, for students heading to infrastructure-heavy roles.

---

## 7. Deployment standard for capstones (either cloud)

Each capstone in T1, T2, T3, T7, T9, T11 and T12 counts as complete only when it is **live on the batch's cloud** and meets all of the following:

1. **Hosting:** the backend runs on the managed app platform (Beanstalk / App Service), container hosting (ECS / Container Apps) or serverless (Lambda / Functions). A VM-only deployment is accepted for T1/T3 only if it also has a load balancer or a documented restart process.
2. **Data:** relational data is on the managed database, and files and static assets are in object storage (S3 / Blob Storage).
3. **Security:** each component has its own least-privilege identity (IAM role / managed identity). No keys or connection secrets are in the repository. The database is not publicly accessible.
4. **Pipeline:** a push to the main branch deploys automatically through GitHub Actions using short-lived credentials (OIDC / workload identity federation).
5. **Observability:** a monitoring dashboard and at least one alert (CloudWatch / Azure Monitor), which the student demonstrates firing.
6. **Cost hygiene:** a budget alert is set, and resources are tagged and stopped or deleted after assessment.

**Assessment:** a 90-minute practical. The student deploys a provided app version to their stack, diagnoses one planted fault from the logs, and rolls back.

---

## 8. Lab and delivery requirements

| Need | AWS batches | Azure batches |
|---|---|---|
| **Student accounts** | AWS Academy Learner Labs, or institution-managed sandbox accounts with spending limits | Azure for Students credits, or institution-managed subscriptions with spending limits |
| **Guardrails** | Budgets, auto-stop schedules for EC2/RDS, nightly clean-up script | Cost Management budgets, auto-shutdown for VMs, a stop schedule for databases, nightly clean-up script |
| **Trainer level** | AWS Developer – Associate or equivalent deployment experience | AZ-204 or equivalent deployment experience |

- Students must never need a personal payment card.
- **Reuse:** one set of Cloud Deployment Essentials lab guides, with an AWS and an Azure version of each lab, in Java, Node, Python and C#/.NET. This keeps T1, T2, T3 and T9 (about 37% of the suggested cohort mix) consistent whichever cloud a batch uses.

---

## 9. Effect on earlier recommendations

- **Feasibility:** all 12 tracks fit LPU's revised 290 h exactly, on either cloud.
- **Gain:** a deeper, more consistent cloud component in the development tracks (25 h, against 20 h in the first drafts), the freedom to match each batch's cloud to its target recruiters, and one deployment standard that recruiters can see in each student's GitHub capstone.
- **Trade-offs:**
  - Next.js moves to an elective in T3.
  - With the hours cut from 340 to 290, every cloud block is about a sixth shorter (core module 30 → 25 h; T7 ~65 → ~53 h), alongside the rest of Phase 2 (listed in the 290-hour review, §4.4). Labs lean more on starter templates.
  - T7 (the rescoped #3) does not prepare students for infrastructure-administration roles, which matches the stated focus.
- **Earlier documents** have been updated to the same "Azure or AWS" choice and deployment-focused scope.
