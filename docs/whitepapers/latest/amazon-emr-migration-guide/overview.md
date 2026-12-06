---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/overview.html
---

# Overview

Organizations across the globe increasingly recognize the transformative potential of big data processing frameworks such as Apache Spark, alongside modern AI and ML tools. Deploying and managing these technologies in on-premises data lake environments presents challenges: the big data industry evolves rapidly and the vendor landscape is in constant flux, so organizations need a reliable, future-proof platform. Modern data analytics platforms must also meet growing demand for integrated AI and ML capabilities. Organizations must make strategic technology decisions that stand the test of time and position them to harness data-driven innovation.

Common problems include a lack of agility, excessive costs, and administrative overhead as IT organizations provision resources, handle uneven workloads at large scale, and keep pace with rapidly changing community-driven open-source software. Many big data initiatives suffer from the burden of evaluating, selecting, purchasing, deploying, integrating, provisioning, patching, maintaining, upgrading, and supporting the underlying hardware and software.

A subtler but critical problem: on-premises deployments of Apache Hadoop and Apache Spark tie compute and storage together in the same servers, forcing them to scale in lock step. Almost any on-premises environment therefore pays for under-used disk, processing power, or memory, because each workload has different requirements.

## How can businesses find success with data analytics, machine learning, and AI initiatives?
<a name="overview-success"></a>

Migrating these workloads to the cloud offers many advantages. Cloud providers such as AWS offer on-demand elastic compute, resilient inexpensive persistent storage, and managed services providing familiar environments to develop and operate big data applications, so you can focus on preparing data and extracting insights. Services like Amazon EMR, AWS Glue, and Amazon S3 decouple and scale compute and storage independently in an integrated, resilient environment, leading to faster, more agile, and more cost-efficient big data and data lake initiatives.

Note that the conventional wisdom of traditional on-premises Hadoop and Spark isn't always best in the cloud: a simple lift-and-shift of cluster nodes is conceptually easy but suboptimal; different design decisions maximize gains.

This guide provides the best practices for:
+ Migrating data, applications, and catalogs
+ Using persistent and transient resources
+ Configuring security policies, access controls, and audit logs
+ Estimating and minimizing costs, while maximizing value
+ Leveraging the AWS Cloud for high availability (HA) and disaster recovery (DR)
+ Automating common administrative tasks

Although not intended as a replacement for professional services, this guide covers a wide range of common questions and scenarios as you migrate your big data, machine learning, and AI workloads to the cloud.
