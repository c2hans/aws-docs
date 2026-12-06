---
source_url: https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/architecture-overview.html
---

# Architecture overview

This section provides a high-level overview of how Secure AI Foundations enables flexible deployment of data platforms on AWS. Secure AI Foundations supports multiple architectural patterns that can evolve as your organization’s needs change.

## Architecture diagram
<a name="architecture-diagram"></a>

The first step of building an analytics platform with Secure AI Foundations is to decide on an initial architecture. Secure AI Foundations is extremely flexible, able to be adapted to most common analytics platform architectures on AWS. These include basic Data Lakes and Data Warehouses, Lake House, and complex Data Mesh architectures. Note that the initial architecture does not need to be the target end-state architecture for the platform, as these architectures often build on each other, and a Secure AI Foundations configuration/deployment can be adapted through iteration from one architectural state to another.

As an example, the following is the architecture for the Basic Datalake.

 **Basic Datalake on AWS architecture**

![Basic Datalake reference architecture — S3 data lake with Glue Data Catalog and Lake Formation governance.](https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/images/basic_datalake.png)

1. You install Secure AI Foundations into your environment from [npm](https://www.npmjs.com/package/@aws-mdaa/cli). Your environment must meet prerequisites before deploying the solution. (See [PREDEPLOYMENT](https://github.com/aws/modern-data-architecture-accelerator/blob/main/PREDEPLOYMENT.md).) You define the environment in YAML configuration files, change only what you need, and leave the rest as secure defaults. The solution checks your configuration against security rulesets before it deploys, and a finding stops the deployment. No custom code is required.

1. The Modern Data Architecture (Lake House) framework functions as the core architecture pattern. This way, you can establish a flexible, scalable foundation for solving virtually any data problem—using analytics, data science, or AI/ML—on AWS. The architecture remains fully open and interoperable with data capabilities both inside and outside of AWS.

1. An S3-based data lake serves as the core component, wrapped with a unified data governance layer. The solution deploys AWS Glue and AWS Lake Formation to provide comprehensive data cataloging and access controls. Additionally, the solution implements a DataOps layer to facilitate seamless data movement between the core data lake and purpose-built analytics services on the perimeter.

1. The solution deploys purpose-built analytics services that you can select based on specific use cases. These services support various analytical workloads including traditional BI, data science, and machine learning. The solution maintains flexibility to add or modify analytics services as requirements evolve.

1. For organizations requiring distributed data architecture, Secure AI Foundations supports deployment of Data Mesh patterns. Each business unit can operate an autonomous data mesh node, typically implementing an individual Lake House architecture. The solution enables producer/consumer relationships between nodes while maintaining unified governance.

Supported Architecture Patterns
+ Modern Data Architecture (Lake House) - The AWS reference architecture centered around an S3-based data lake with unified governance and analytics capabilities
+ Data Mesh - A distributed architecture pattern providing autonomy to business units while maintaining centralized governance
+ Hub and Spoke - A hybrid model combining centralized enterprise data assets with distributed business unit capabilities

 **Core Platform Functions**

Secure AI Foundations implements these key platform capabilities:
+ Data Ingest
+ S3 Data Lake/Persistence
+ Governance
+ Processing/Curation (DataOps)
+ Analytics, Query, and Consumption
+ Data Science, AI/ML
+ Visualization

 **Additional notes**

Initial deployment establishes the core data lake, governance framework, and basic analytics capabilities. Additional components can be added iteratively based on specific requirements and use cases.

The solution maintains flexibility to evolve from basic data lake architectures to more sophisticated patterns like Data Mesh. The unified governance model ensures consistent controls even as the architecture grows in complexity. When implementing Data Mesh patterns, each node maintains autonomy while adhering to organization-wide governance standards.

We provide guidance on selecting appropriate architecture patterns based on organizational maturity, use cases, and compliance requirements. The solution documentation includes detailed deployment procedures for each supported pattern.
