---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/compliance-mapping.html
---

# Compliance mapping

Many organizations that migrate analytics workloads to Amazon EMR must meet regulatory and compliance obligations. Amazon Web Services and the customer share responsibility for compliance. For more information, see the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/).

Third-party auditors assess the security and compliance of AWS services as part of multiple [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/). To determine whether Amazon EMR and the other services referenced in this guide, such as Amazon S3, AWS Glue, and Amazon Athena, are in scope for a specific program, use the [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/) reference.

To map your compliance requirements to your Amazon EMR migration, take the following steps:
+ Identify the compliance frameworks that apply to your workloads, for example SOC, PCI DSS, HIPAA, FedRAMP, or GDPR.
+ Use [AWS Artifact](https://aws.amazon.com/artifact/) on the AWS website to download AWS audit reports and accept agreements.
+ Map your control requirements to the Amazon EMR security controls described in the [Securing your Resources on Amazon EMR](securing-resources.md) chapter: encryption at rest and in transit, authentication and authorization, network isolation, auditing, and patching.
+ Use AWS Lake Formation and the AWS Glue Data Catalog for centralized, auditable, fine-grained access control.
+ Enable AWS CloudTrail and Amazon S3 access logging to maintain an audit trail of data and control-plane actions.

Compliance is an ongoing, shared effort. Validate your Amazon EMR configuration against your organization's control requirements before and after migration.
