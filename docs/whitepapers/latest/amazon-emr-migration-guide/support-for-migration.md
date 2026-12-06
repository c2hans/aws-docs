---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/support-for-migration.html
---

# Support for Your Migration

AWS offers multiple programs, services, and partnerships to help organizations at every stage of their EMR migration, from initial assessment through execution and optimization. This chapter outlines the support resources available, including the AWS Data Processing Modernization Program, AWS Professional Services engagements, certified migration partners, and AWS Support plans.

## Choosing the right support model
<a name="support-choosing-model"></a>

The right engagement model depends on your migration's scale, complexity, timeline, and internal expertise. Use the following table to compare the available options.

**Support model comparison**

| Factor | Self-Service \+ AWS Support | AWS Partner | AWS Professional Services | Data Processing Modernization Program |
| --- | --- | --- | --- | --- |
| Migration size | < 10 jobs, single cluster | 10–100 jobs, 1–3 clusters | 50–500\+ jobs, multiple clusters | Enterprise-scale, strategic initiative |
| Internal Hadoop/Spark expertise | Strong — team can self-execute | Moderate — need augmentation | Limited — need hands-on delivery | Varies — program provides full support |
| Timeline pressure | Flexible | 3–6 months target | Aggressive (< 6 months for large scope) | Phased over 6–18 months |
| Budget model | Pay-as-you-go AWS costs only | Fixed-price or T&M engagement | SOW-based engagement | MAP credits offset migration costs |
| Best for | Teams familiar with AWS who need guidance on EMR specifics | Organizations that need execution capacity and migration tooling | Complex environments with strict compliance, custom frameworks, or tight deadlines | Strategic migrations where cost justification and executive sponsorship drive the initiative |

**Recommended starting point**: If you're unsure, begin with a Data Processing Modernization assessment, which is free and carries no commitment. AWS evaluates your environment and recommends the right combination of self-service, partner, and AWS Professional Services support.

## AWS Data Processing Modernization Program
<a name="support-dpm-program"></a>

The AWS Data Processing Modernization Program helps organizations migrate legacy data processing workloads to fully managed, cloud-native AWS services such as Amazon EMR, AWS Glue, Amazon Athena, and Amazon MWAA. These workloads include on-premises Hadoop clusters (Cloudera, Hortonworks, MapR), commercial ETL tools (Informatica, Talend, Ab Initio), and workflow orchestration systems (Autosys, Control-M). The program provides a structured migration path with expert guidance, assessment tooling, and hands-on support to reduce risk and accelerate time-to-value.

### Key benefits
<a name="support-dpm-benefits"></a>

An IDC study of organizations running Apache Spark and Hadoop on Amazon EMR found the following outcomes.
+ 56% year-one cost savings compared to on-premises Hadoop.
+ 3.5x faster Spark workload performance.
+ 626% five-year return on investment.
+ 99% reduction in unplanned downtime.

### Migration tracks
<a name="support-dpm-tracks"></a>

The program supports three primary migration tracks.

**Data Processing Modernization migration tracks**

| Track | Migrate From | Migrate To |
| --- | --- | --- |
| Big Data / Analytics | Cloudera, Hortonworks, MapR, on-premises Hadoop/Spark | Amazon EMR — managed Hadoop, Spark, Hive, Presto |
| ETL / Data Integration | Informatica, Talend, Ab Initio, SSIS, DataStage | AWS Glue — serverless data integration service |
| Workflow Orchestration | Autosys, Control-M, Oozie, Airflow (self-managed) | Amazon MWAA — managed Apache Airflow |

### How the program works
<a name="support-dpm-how-it-works"></a>

The program follows a proven three-phase methodology.
+ **Phase 1: Assess** — Workload discovery and profiling, TCO analysis, migration complexity scoring, and architecture recommendation.
+ **Phase 2: Mobilize** — Detailed migration plan, proof-of-concept migration, team enablement, and partner engagement.
+ **Phase 3: Migrate and Modernize** — Phased migration execution, performance optimization, cost right-sizing, and production cutover support.

### What you get
<a name="support-dpm-what-you-get"></a>

The program provides the following resources.
+ **Expert guidance** — AWS Solutions Architects and specialist engineers work alongside your team.
+ **Assessment tooling** — Automated workload profiling and TCO estimation.
+ **Migration credits** — Eligible customers might qualify for AWS credits through the Migration Acceleration Program (MAP).
+ **Partner ecosystem** — Access to AWS-certified migration partners.
+ **Operational best practices** — Production-ready architectures following AWS Well-Architected Framework principles.
+ **Ongoing optimization** — Post-migration cost optimization including instance right-sizing, Graviton adoption, and auto-scaling.

### Migration Acceleration Program credits
<a name="support-dpm-map-credits"></a>

AWS offers Migration Acceleration Program (MAP) credits to help offset the costs of migrating database and analytics workloads to AWS services like Amazon EMR. MAP provides service credits based on your anticipated Annual Recurring Revenue (ARR). For migrations under USD $500K ARR, all eligible database and analytics services qualify for an additional 10% incentive on top of standard MAP credits. For larger migrations (USD $500K–USD $10M ARR), you can earn additional DB&A-specific credits by tagging your migrated workloads accordingly. To get started, contact your AWS Account Manager to determine eligibility and initiate a MAP funding request.

### Getting started
<a name="support-dpm-getting-started"></a>

Follow these steps to begin.

**Getting started with the Data Processing Modernization Program**

| Step | Action |
| --- | --- |
| 1 | Contact your AWS Account Manager or reach out at [aws.amazon.com/contact-us](https://aws.amazon.com/contact-us). |
| 2 | Request a Data Processing Modernization assessment for your environment. |
| 3 | AWS conducts workload discovery and delivers a TCO analysis with a migration roadmap. |
| 4 | Upon approval, begin phased migration with AWS and partner support. |

For more information, visit [aws.amazon.com/emr](https://aws.amazon.com/emr), [aws.amazon.com/glue](https://aws.amazon.com/glue), or [aws.amazon.com/managed-workflows-for-apache-airflow](https://aws.amazon.com/managed-workflows-for-apache-airflow).

## AWS Professional Services
<a name="support-proserv"></a>

AWS Professional Services provides a global specialty practice to support focused areas of enterprise cloud computing, delivering targeted guidance through best practices, frameworks, tools, and services. Specific to Amazon EMR, the Data Analytics practice helps organizations derive more value from their data assets. For Hadoop migrations, AWS Professional Services has a prescriptive and proven methodology that includes an alignment phase and a launch phase.

### Hadoop migration alignment to Amazon EMR and Amazon S3 data lake
<a name="support-proserv-alignment"></a>

AWS Professional Services partners with you to document your current state and desired future state. The alignment phase typically covers the following activities.
+ **Business understanding**.
+ **Data prioritization**.
+ **Data assessment** — Recommend a future state inclusive of source and target destinations, file formats, and table format strategy (Apache Iceberg, Hudi, or Delta Lake).
+ **Technical understanding** — Deconstruct Hadoop workloads to determine a migration path to EMR.
+ **Hands-on labs** — Application mapping exercises such as Impala to Trino and Hive to Spark SQL, and use case validation such as data science notebooks on SageMaker Unified Studio.
+ **Security deep dive** — Assess current Ranger/Sentry/Kerberos/LDAP configurations and design the target security architecture using Lake Formation, IAM Identity Center, and EMR security configurations.
+ **Data Catalog strategy** — Evaluate migration from Hive Metastore to AWS Glue Data Catalog.
+ **EMR service pricing exercise** — What-if analysis comparing EMR on EC2, EMR on EKS, and EMR Serverless against current on-premises costs.
+ **Detailed work plan** — Migration roadmap with phasing, resource requirements, and risk mitigation.

The second part of the alignment phase focuses on the S3 data lake.
+ Lake Formation architecture.
+ Data ingestion architecture.
+ Data storage architecture — S3 bucket strategy, lifecycle policies, storage class tiering, and encryption standards.
+ Data Catalog approach.
+ Data serving layer.
+ Compute-storage decoupling.

The alignment phase produces the following outcomes.
+ Identification of up to five priority use cases for initial migration.
+ Closure Architecture document aligning requirements to architectural design.
+ Detailed migration path for execution of the EMR Launch work.
+ AWS Services cost estimate (platform spend).
+ Recommendations on selecting the right deployment option per workload.
+ S3 bucket strategy.

### Amazon EMR Launch
<a name="support-proserv-emr-launch"></a>

During the Amazon EMR Launch implementation, the AWS Professional Services team delivers an EMR platform foundation architecture that enables Hadoop workloads to execute with compute decoupled from storage on an S3 data lake using infrastructure as code. The team helps with the following work.
+ Deploying EMR using CloudFormation or AWS CDK templates.
+ Designing and implementing data security requirements on EMR (Lake Formation, IAM, encryption).
+ Ensuring EMR can access defined S3 buckets with appropriate IAM roles and policies.
+ Setting up IAM roles, security groups, and identity federation using infrastructure as code.
+ Setting up AWS Glue Data Catalog as the external Apache Hive Metastore for EMR.
+ Setting up EMR cluster configurations and performing tuning for priority workloads.
+ Validating data quality and functional equivalence between on-premises and EMR outputs.

The launch phase produces the following outcomes.
+ A defined workload automated and tuned on EMR.
+ Automated EMR infrastructure as code to support transient clusters and end-user access.
+ Documented performance and testing results.
+ Refined AWS Services cost estimate (platform spend).
+ Runbook for ongoing operations and incident response.

For more information on work effort, timeline, and cost, contact your AWS account team or reach out to AWS Professional Services leadership at aws-proserv-data-analytics-leads@amazon.com.

## AWS Partners
<a name="support-partners"></a>

AWS has a robust network of validated partners with deep expertise in data platform migrations. Partners complement AWS Professional Services by providing additional execution capacity, specialized tooling, and industry-specific knowledge.

### Partner types for EMR migrations
<a name="support-partners-types"></a>

Three partner types support EMR migrations.

**Partner types for EMR migrations**

| Partner Type | What They Provide | Best For |
| --- | --- | --- |
| Consulting Partners | End-to-end migration delivery: assessment, architecture, execution, and optimization | Organizations that need a partner to lead or co-execute the migration |
| Technology Partners | Migration tooling, automated assessment, workload conversion, and testing automation | Accelerating specific migration phases (for example, code conversion, data validation) |
| Managed Service Partners | Ongoing EMR operations: monitoring, optimization, patching, scaling, and incident response | Organizations that want to offload day-2 cluster operations post-migration |

### Selecting a partner
<a name="support-partners-selecting"></a>

Consider the following criteria when you select a partner.
+ **AWS Service Delivery Program validation** — Partners validated for Amazon EMR have demonstrated customer experience and technical depth. Find validated partners at [aws.amazon.com/emr/partners](https://aws.amazon.com/emr/partners).
+ **AWS Data and Analytics Competency**.
+ **Migration experience at your scale**.
+ **Tooling and automation**.
+ **Industry expertise** — HIPAA, PCI-DSS, FedRAMP.

### Engagement models
<a name="support-partners-engagement"></a>

Partners offer several engagement models.

**Partner engagement models**

| Model | Structure | When to Use |
| --- | --- | --- |
| Fixed-price | Defined scope, deliverables, and timeline at agreed cost | Well-understood migrations with clear scope boundaries |
| Time and Materials | Hourly/daily rates with flexible scope | Exploratory phases, POCs, or migrations where scope might evolve |
| Managed services | Monthly retainer for ongoing operations | Post-migration steady-state operations and optimization |
| Staff augmentation | Partner engineers embedded in your team | When you want to maintain control but need additional capacity |

### Getting started with partners
<a name="support-partners-getting-started"></a>

Follow these steps to engage a partner.

**Getting started with partners**

| Step | Action |
| --- | --- |
| 1 | Visit [aws.amazon.com/emr/partners](https://aws.amazon.com/emr/partners) to browse validated partners by geography and specialization. |
| 2 | Ask your AWS Account Manager for partner recommendations based on your specific requirements. |
| 3 | Request references and case studies from shortlisted partners. |
| 4 | Conduct a technical evaluation or POC with your top candidate. |

## AWS Support
<a name="support-aws-support"></a>

AWS Support plans give you the right mix of tools and access to expertise to be successful with AWS while optimizing cost, performance, and managing risk.

### Basic Support for Amazon EMR
<a name="support-basic"></a>

Basic Support includes the following.
+ **Customer Service and Communities** — 24x7 access to customer service, documentation, whitepapers, and support forums.
+ **AWS Trusted Advisor** — Core checks focused on service limits, security, and cost optimization.
+ **Health Dashboard** — A personalized view of service health and alerts when your resources are impacted.

### AWS Premium Support for Amazon EMR
<a name="support-premium"></a>

For applications and configurations found within AWS documentation, AWS Support provides the necessary protocols to resolve your issue. However, since an EMR cluster can be infinitely customized, applications and configurations outside AWS documentation (including changes on Custom AMI features) are supported at best effort as long as the AMI has not been deprecated. The EMR team recommends engaging your Technical Account Manager to find a supported solution.

AWS Premium Support includes the following.
+ Answering "how to" questions about AWS services and features.
+ Providing best practices to integrate, deploy, and manage applications.
+ Troubleshooting API and AWS SDK issues.
+ Troubleshooting operational or systemic problems with AWS resources.
+ Troubleshooting issues with the AWS Management Console or other AWS tools.
+ Debugging problems detected by EC2 health checks.
+ Troubleshooting third-party applications such as OS, web servers, email, VPN, databases, and storage configuration.

AWS Premium Support does not include the following.
+ Code development.
+ Debugging custom software.
+ Performing system administration tasks.
+ Tuning queries.

### Recommended support plan for migrations
<a name="support-recommended-plan"></a>

For production EMR migrations, AWS recommends Business Support or Enterprise Support.

**Recommended support plans for EMR migrations**

| Plan | Key Benefits for EMR Migrations |
| --- | --- |
| Business Support | 24/7 phone/chat access, < 1-hour response for production system down, AWS Trusted Advisor full checks, Infrastructure Event Management (additional fee) |
| Enterprise Support | All Business features plus designated Technical Account Manager (TAM), Concierge support team, Infrastructure Event Management (included), proactive reviews and operational support |

**Technical Account Manager (TAM) value during migration**: Your TAM provides proactive architectural guidance, coordinates with EMR service teams for complex issues, conducts Well-Architected reviews of your EMR architecture, and helps plan go-live events with Infrastructure Event Management support.

### Third-party and Marketplace support
<a name="support-third-party"></a>

Third-party products, including partner solutions, are typically outside AWS Support scope. Source guidance from the AWS Partner Network or directly from the vendor. Several AWS Marketplace products include support either in Marketplace or through the originating vendor website.

## Community and self-service resources
<a name="support-community"></a>

Beyond formal support engagements, the following resources are available at no cost.

**Community and self-service resources**

| Resource | What It Provides | URL |
| --- | --- | --- |
| AWS Big Data Blog | Migration patterns, best practices, new feature announcements | [aws.amazon.com/blogs/big-data](https://aws.amazon.com/blogs/big-data) |
| AWS re:Post | Community Q&A with AWS engineers and experienced practitioners | [repost.aws](https://repost.aws) |
| EMR Workshop | Hands-on labs covering EMR deployment, optimization, and migration scenarios | [catalog.workshops.aws](https://catalog.workshops.aws) (search "EMR") |
| AWS Well-Architected Labs | Self-service architecture review exercises for analytics workloads | [wellarchitectedlabs.com](https://wellarchitectedlabs.com) |
| EMR Best Practices Guide | Comprehensive operational guidance maintained by the EMR service team | [docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan.html](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan.html) |
| AWS Prescriptive Guidance | Step-by-step migration patterns including Hadoop-to-EMR guides | [docs.aws.amazon.com/prescriptive-guidance](https://docs.aws.amazon.com/prescriptive-guidance) |
