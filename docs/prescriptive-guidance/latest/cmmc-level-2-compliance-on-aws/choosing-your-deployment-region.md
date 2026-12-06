---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cmmc-level-2-compliance-on-aws/choosing-your-deployment-region.html
---

# Choosing your deployment Region

One of the first architectural decisions you make is where to deploy your CUI workloads. CMMC Level 2 doesn't mandate a specific AWS Region. It requires that you implement NIST SP 800-171 controls and that any cloud service provider (CSP) you use meets the FedRAMP Moderate baseline equivalent, as required by DFARS 252.204-7012. Both [AWS GovCloud (US)](https://aws.amazon.com/govcloud-us/) and the commercial US East and US West Regions can help you meet this requirement.

## Decision flow for deployment region identification
<a name="decision-flow-for-deployment-region-identification"></a>

Use the following decision logic to determine the right deployment target for each workload:
+ Does your contract involve International Traffic in Arms Regulations (ITAR) or Export Administration Regulations (EAR) controlled data? If yes, deploy in AWS GovCloud (US). ITAR workloads require the jurisdictional isolation that AWS GovCloud (US) provides.
+ Does your contract require US Department of Defense (DoD) Cloud Computing Security Requirements Guide (SRG) Impact Level 4 or 5? If yes, deploy in AWS GovCloud (US). Commercial AWS Regions support Impact Level 2 (IL2) only.
+ Do your workloads involve Controlled Unclassified Information (CUI) without ITAR/EAR restrictions and without Impact Level 4 or 5 requirements? You can deploy in the commercial US East and US West AWS Regions by using Federal Information Processing Standard (FIPS) validated endpoints, which can help you meet Cybersecurity Maturity Model Certification (CMMC) Level 2 requirements.
+ Do you have mixed workloads with different regulatory overlays? Consider a hybrid approach: AWS GovCloud (US) for ITAR programs, commercial AWS Regions for standard CUI workloads. Use separate AWS Organizations to maintain clear boundaries.

## Comparison of deployment options
<a name="comparison-of-deployment-options"></a>

|
|
| Attribute | AWS GovCloud (US) | Commercial US East/West \+ FIPS |
| --- |--- |--- |
| FedRAMP authorization | FedRAMP High | FedRAMP Moderate |
| FIPS 140-2/3 endpoints | Default for all services | Available via FIPS-specific endpoints |
| DoD SRG impact levels | IL2, IL4, IL5 | IL2 |
| Operator citizenship | U.S. persons only | No restriction |
| Service availability | Subset of commercial services | Larger service catalog |
| CMMC Level 2 eligible | Yes | Yes |
| Recommended for | ITAR, IL4/5, additional isolation | Standard CUI, broader services, lower cost |

If your contract involves CUI without ITAR or EAR restrictions, and you don't require DoD SRG Impact Levels 4 or 5, you can deploy in commercial US East/West Regions using FIPS-validated endpoints to help meet CMMC Level 2 requirements. If your workloads carry ITAR obligations or require higher DoD SRG impact levels, AWS GovCloud (US) provides additional isolation and regulatory coverage.

## FIPS endpoints in GovCloud and commercial regions
<a name="fips-endpoints-in-gov-cloud-and-commercial-regions"></a>

When deploying in commercial or AWS GovCloud (US) Regions, you activate FIPS-validated cryptography by directing application traffic to FIPS-specific service endpoints. For example, instead of calling `kms.us-east-1.amazonaws.com`, you use `kms-fips.us-east-1.amazonaws.com`. AWS publishes a [complete list of FIPS endpoints](https://aws.amazon.com/compliance/fips/) for each service and Region. You must update your SDK configurations and service endpoint URLs to reference these endpoints throughout your CUI boundary in both partitions.
