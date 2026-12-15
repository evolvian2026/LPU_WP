# Addendum: AWS Cloud Scope (Deployment-Focused)

**Prepared by:** Hitbullseye, for Lovely Professional University (LPU)
**Date:** December 2026
**Amends:** *LPU Training Delivery Scope & Track Feasibility Review (340 Hours)* and *LPU Technical Training Mandate: Track Review*

---

## 1. What this addendum changes

**Decision:** cloud content in every track runs on **AWS** and is limited to **application deployment and hosting**. Deep cloud architecture and infrastructure administration are out of scope.

This replaces the earlier "Azure first" guidance for all cloud content. In practice:

1. **The 20 h "Cloud-Native Delivery" module becomes a 30 h "AWS Deployment Essentials" module** in the three development tracks (T1 Java, T2 JavaScript, T8 Python), covering the eight agreed services. The extra 10 h comes out of each track's Phase 2, so every track still totals **340 h**.
2. **Four other tracks get a shorter, role-specific AWS block inside their existing hours:** T3 SDET, T4 Data, T7 Cybersecurity and T11 GenAI.
3. **T6 "Cloud, DevOps & SRE" becomes "Cloud Deployment & DevOps (AWS)."** Azure administration, Kubernetes, Terraform and SRE operations are removed. The track now teaches deployment pipelines on the agreed services.
4. **T5, T9 and T10 have no AWS module.** Their job lanes don't need one.
5. **Every development capstone must be live on AWS** and meet one deployment standard (§6).

---

## 2. Scope boundary

### In scope: the eight core services

| Service | What students can do by the end |
|---|---|
| **IAM** | Create users, groups and roles; write least-privilege policies; attach roles to EC2, ECS and Lambda; enforce MFA; keep access keys out of code |
| **EC2** | Launch an instance; choose an AMI and instance type; configure security groups and key pairs; deploy an app behind Nginx; attach an Elastic IP |
| **S3** | Create buckets; host a static front end (React build); handle file uploads with pre-signed URLs; set bucket policies and block public access |
| **RDS** | Provision MySQL/PostgreSQL; connect an application securely; manage credentials through environment configuration; take snapshots and restore |
| **ECR / ECS (Fargate)** | Containerise an app with Docker; push images to ECR; write task definitions; run an ECS service behind a load balancer; roll out a new image version |
| **Elastic Beanstalk** | Deploy a Spring Boot, Node or Python app without managing servers; manage environments and variables; do a rolling deploy and a rollback |
| **Lambda** | Write and deploy a function; trigger it over HTTP (through API Gateway, used only as the trigger) and from S3 events; set its IAM role, memory and timeout |
| **CloudWatch** | Read application logs; build a basic dashboard; set an alarm on errors or latency; use logs to debug a failed deployment |

**Supporting topics, taught only as far as deployment needs them:** default VPC and security groups, Application Load Balancer basics, AWS Budgets and billing alarms, and continuous deployment from GitHub Actions to AWS. GitHub Actions authenticates to AWS with short-lived OIDC credentials, not stored access keys.

### Out of scope

| Excluded area | Examples |
|---|---|
| Cloud architecture design | Multi-region HA/DR, Well-Architected reviews, Solutions Architect-level design |
| Network engineering | Custom VPC design, subnetting strategy, Transit Gateway, VPN, Direct Connect |
| Infrastructure administration | Organizations / multi-account set-up, Systems Manager fleet management, patching at scale |
| Container orchestration beyond ECS | EKS / Kubernetes |
| Infrastructure as Code in depth | Terraform, advanced CloudFormation / CDK |
| Data and analytics platforms | Redshift, EMR, Glue and Kinesis in depth |
| Cost and governance programmes | FinOps, Control Tower, enterprise tagging policy |

---

## 3. The core module: AWS Deployment Essentials (30 h)

Used in **T1 Java Full Stack, T2 JavaScript Full Stack and T8 Python Backend & AI Apps**, in Phase 2 after the backend framework is taught. The labs deploy the student's own track application, not a generic sample.

| Block | Hours | Services | Lab outcome |
|---|---|---|---|
| AWS account, cost guardrails & IAM | 3 | IAM, Budgets | Sandbox with MFA, a least-privilege deploy user and a billing alarm |
| Hosting on a virtual server | 4 | EC2, IAM | Backend running on EC2 behind Nginx, reachable on an Elastic IP |
| Static front end & file storage | 3 | S3 | React build hosted on S3; file uploads with pre-signed URLs |
| Managed database | 3 | RDS | App connected to RDS PostgreSQL/MySQL; snapshot taken and restored |
| Platform deployment | 3 | Elastic Beanstalk | Same app deployed on Beanstalk; rolling update and rollback |
| Containers | 6 | Docker, ECR, ECS (Fargate) | Image built and pushed to ECR; ECS service behind a load balancer; new version rolled out |
| Serverless | 3 | Lambda (+ API Gateway trigger) | HTTP function and S3-triggered function deployed with scoped roles |
| Monitoring & troubleshooting | 2 | CloudWatch | Dashboard, error alarm, a broken deployment debugged from the logs |
| Continuous deployment | 3 | GitHub Actions → Beanstalk / ECS | Push-to-deploy pipeline using OIDC (no stored keys) |
| **Total** | **30** | | |

**Certification (optional):** AWS Certified Cloud Practitioner. The module's hands-on work goes further than that exam. The deployment practical in §6 is the real assessment.

---

## 4. Track-by-track AWS coverage

**Key:** ● in depth · ◐ applied, for this role only · blank = not covered

| Track | AWS hours | IAM | EC2 | S3 | RDS | ECR/ECS | Beanstalk | Lambda | CloudWatch |
|---|---|---|---|---|---|---|---|---|---|
| T1 Java Full Stack | **30** | ● | ● | ● | ● | ● | ● | ● | ● |
| T2 JavaScript Full Stack | **30** | ● | ● | ● | ● | ● | ● | ● | ● |
| T8 Python Backend & AI Apps | **30** | ● | ● | ● | ● | ● | ● | ● | ● |
| T6 Cloud Deployment & DevOps (AWS) | **~130** | ● | ● | ● | ● | ● | ● | ● | ● |
| T3 Software Testing & SDET | **15** | ◐ | ◐ | ◐ | | | ◐ | | ◐ |
| T4 Data, engineer lane | **10** + S3 inside Databricks block | ◐ | | ● | ◐ | | | ◐ | ◐ |
| T4 Data, analyst lane | **5** | ◐ | | ◐ | ◐ | | | | |
| T7 Cybersecurity & Secure Cloud | **25** | ● | ◐ | ● | ◐ | ◐ | | ◐ | ● |
| T11 Applied GenAI & Agentic AI | **10** | ◐ | | ◐ | | ◐ | | ● | ◐ |
| T5 Enterprise Platforms | 0 | | | | | | | | |
| T9 Embedded, IoT & Semiconductor | 0 | | | | | | | | |
| T10 Product Engineering | 0 | | | | | | | | |

### What the shorter blocks cover

- **T3 SDET: "CI/CD & AWS for test environments" (15 h, replaces "CI/CD & Docker for test").** Docker basics 3 · GitHub Actions test pipelines 4 · deploying the app under test to EC2/Beanstalk 3 · test reports to S3 1 · reading CloudWatch logs to triage failures 2 · IAM for CI 2.
- **T4 engineer lane (10 h + S3 within the Databricks block).** S3 as the data lake and RDS as a source system, Lambda for event-triggered ingestion, IAM roles for pipelines, CloudWatch for pipeline alerts. Databricks runs on AWS. Glue, Redshift and EMR stay out of scope.
- **T4 analyst lane (5 h).** S3 and RDS as reporting data sources, with read-only IAM access.
- **T7 Cybersecurity: "Securing AWS deployments" (25 h, replaces the generic cloud-security block).** IAM least privilege & roles 6 · security groups & exposure 4 · S3 bucket security & encryption 4 · RDS access & encryption 3 · securing ECS/Lambda deployments (secrets handling, ECR image scanning) 4 · CloudWatch logging and alarms for detection 4. *CloudTrail is shown alongside CloudWatch for audit logging. It is the one addition to the agreed list, and it is needed for security work.*
- **T11 GenAI: "Deploying AI applications on AWS" (10 h).** A RAG/agent app packaged on ECS or Lambda, documents in S3, scoped IAM, and CloudWatch for latency, errors and usage.
- **T5, T9, T10.** No module. Enterprise platforms are hosted SaaS. The IoT block in T9 uses its own MQTT broker, and T10's focus is interviews and system design. T10 students may deploy their capstone on Elastic Beanstalk using the T1 lab guides, self-paced.

---

## 5. Where the hours come from

Every track stays at **200 h (Phase 1) + 140 h (Phase 2) = 340 h**.

| Track | Phase 2 before | Phase 2 after | Net change |
|---|---|---|---|
| **T1 Java FS** | Spring Boot 60 · microservices 15 · Cloud-Native Delivery 20 · capstone 30 · interview 15 | Spring Boot 55 · microservices 10 · **AWS Deployment Essentials 30** · capstone 30 · interview 15 | Spring −5, microservices −5, cloud +10 |
| **T2 JavaScript FS** | Node 35 · databases 20 · Next.js 10 · testing 10 · Cloud-Native Delivery 20 · capstone 30 · interview 15 | Node 35 · databases 20 · testing 10 · **AWS Deployment Essentials 30** · capstone 30 · interview 15 | Next.js moves to an elective; cloud +10 |
| **T8 Python Backend & AI** | REST/auth/ORM 25 · LLM & RAG 35 · async & testing 15 · Cloud-Native Delivery 20 · capstone 30 · interview 15 | REST/auth/ORM 25 · LLM & RAG 30 · async & testing 10 · **AWS Deployment Essentials 30** · capstone 30 · interview 15 | LLM −5, async −5, cloud +10 |
| **T3 SDET** | … CI/CD & Docker 15 … | … **CI/CD & AWS for test environments 15** … | Same hours, AWS-based |
| **T4 Data, engineer** | modelling 20 · Spark 35 · ADF/Databricks 30 · Airflow/dbt 10 · capstone 30 · cert 15 | modelling 20 · Spark 35 · **Databricks on AWS with S3 data lake 20** · **AWS for data pipelines 10** · Airflow/dbt 10 · capstone 30 · cert 15 | Azure Data Factory removed; same total |
| **T4 Data, analyst** | Power BI 30 · cases 25 · Python analytics 25 · ML 15 · capstone 30 · cert 15 | Power BI 30 · cases 20 · Python analytics 25 · ML 15 · **AWS data sources 5** · capstone 30 · cert 15 | Cases −5, cloud +5 |
| **T7 Cybersecurity** | VAPT 50 · cloud security 25 · GRC & IR 20 · capstone 30 · cert 15 | VAPT 50 · **Securing AWS deployments 25** · GRC & IR 20 · capstone 30 · cert 15 | Same hours, AWS-based |
| **T11 GenAI** | LLM APIs 15 · RAG 30 · agents 25 · evals & LLMOps 15 · FDE 10 · capstone 30 · interview 15 | LLM APIs 15 · RAG 25 · agents 25 · evals 10 · FDE 10 · **AWS deployment 10** · capstone 30 · interview 15 | RAG −5, evals −5, cloud +10 |

### T6 rebuilt: Cloud Deployment & DevOps (AWS)

| Phase | Before (Cloud, DevOps & SRE) | After (Cloud Deployment & DevOps, AWS) |
|---|---|---|
| **Phase 1 (200)** | Core 70 · Linux & networking 40 · Python & Bash 25 · Git & CI 15 · Azure administration 50 | Core 70 · Linux & networking fundamentals 35 · Python & Bash 25 · Git & CI 15 · **Docker 20** · **AWS deployment foundations: IAM, EC2, S3, RDS 35** |
| **Phase 2 (140)** | Docker & Kubernetes 40 · Terraform 20 · CI/CD 20 · monitoring & SRE 15 · capstone 30 · cert 15 | **ECR/ECS on Fargate 30** · **Elastic Beanstalk 10** · **Lambda & serverless deployment 15** · **CI/CD to AWS 20** · **CloudWatch monitoring & release practices (blue/green, rollback) 20** · capstone 30 · cert/interview 15 |

- **Role outcomes:** DevOps / deployment engineer trainee, cloud support associate (application side), build & release engineer.
- **Certifications:** AWS Certified Cloud Practitioner, then the **AWS Certified Developer – Associate** as a stretch goal. Its syllabus is deployment-centred, so it fits this scope better than Solutions Architect or SysOps.
- **Electives (outside the 340 h):** Kubernetes and Terraform, for students heading to infrastructure-heavy roles.

---

## 6. Deployment standard for capstones

Each capstone in T1, T2, T6, T8 and T11 counts as complete only when it is **live on AWS** and meets all of the following:

1. **Hosting:** the backend runs on Elastic Beanstalk, ECS (Fargate) or Lambda. An EC2-only deployment is accepted for T1/T2 only if it also has a load balancer or a documented restart process.
2. **Data:** relational data is on RDS, and files and static assets are on S3.
3. **Security:** each component has its own IAM role with least privilege. No access keys are in the repository. RDS is not publicly accessible.
4. **Pipeline:** a push to the main branch deploys automatically through GitHub Actions using OIDC.
5. **Observability:** a CloudWatch dashboard and at least one alarm, which the student demonstrates firing.
6. **Cost hygiene:** a budget alarm is set, and resources are tagged and stopped or deleted after assessment.

**Assessment:** a 90-minute practical. The student deploys a provided app version to their stack, diagnoses one planted fault from the CloudWatch logs, and rolls back.

---

## 7. Lab and delivery requirements

- **Accounts:** use AWS Academy Learner Labs, or institution-managed sandbox accounts with spending limits, so students never put personal payment cards at risk.
- **Guardrails:** budget alarms, auto-stop schedules for EC2/RDS, and a nightly clean-up script for each batch.
- **Trainers:** a trainer with real deployment experience for each development batch; AWS Developer – Associate level preferred.
- **Reuse:** one shared set of AWS Deployment Essentials lab guides, adapted per track (Java / Node / Python samples), keeps content consistent across T1, T2 and T8 (about 37% of the suggested cohort mix).

---

## 8. Effect on earlier recommendations

- **Feasibility is unchanged:** all 11 tracks still fit 340 h exactly.
- **Gain:** a deeper, more consistent cloud component in the three development tracks (30 h, against 20 h before), plus one deployment standard that recruiters can see in each student's GitHub capstone.
- **Trade-offs:**
  - Next.js moves to an elective in T2.
  - Microservices (T1) and LLM/RAG (T8) each lose 5 h.
  - T6 no longer prepares students for infrastructure-administration roles, which matches the stated focus.
- **Market note:** 2026 job postings show Azure slightly ahead of AWS. Deployment skills transfer well between clouds, and the earlier documents' Azure references for cloud content are superseded by this addendum.
