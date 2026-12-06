---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cmmc-level-2-compliance-on-aws/external-service-providers-and-csps.html
---

# External service providers and CSPs

If your organization uses external service providers (ESPs) in your CUI environment, you must understand how they affect your CMMC assessment scope. An ESP is any external company that provides services to your organization. A cloud service provider (CSP) is an ESP that provides its own cloud services. A managed service provider (MSP) that provides technical support but does not host its own cloud services is an ESP, not a CSP.

## FedRAMP requirements for CSPs
<a name="fed-ramp-requirements-for-csps"></a>

Under Defense Federal Acquisition Regulation Supplement (DFARS) 252.204-7012, contractors that use external cloud services to process, store, or transmit Controlled Unclassified Information (CUI) must use a cloud service provider (CSP) that meets security requirements equivalent to the Federal Risk and Authorization Management Program (FedRAMP) Moderate baseline.

|
|
| CSP environment | FedRAMP status | Cybersecurity Maturity Model Certification (CMMC) eligibility |
| --- |--- |--- |
| AWS GovCloud (US) | FedRAMP High authorized | Exceeds the Moderate requirement |
| AWS US East/West (Commercial) | FedRAMP Moderate authorized | Can support the requirement when you configure your workloads to meet applicable controls |

If a CSP is not FedRAMP Authorized, it must demonstrate FedRAMP Moderate equivalency under Department of Defense (DoD) policy. This includes providing a Body of Evidence that a Third-Party Assessment Organization (3PAO) validates and the Defense Industrial Base Cybersecurity Assessment Center (DIBCAC) approves.

## Customer responsibility matrix requirements
<a name="customer-responsibility-matrix-requirements"></a>

Per 32 CFR Part 170, every external service provider (ESP) requires a customer responsibility matrix (CRM). The CRM must:
+ Describe the responsibilities of your organization and the service provider
+ Be documented in or referenced by your system security plan (SSP)
+ Be current and address all in-scope Cybersecurity Maturity Model Certification (CMMC) requirements that the provider performs wholly, partially, or jointly
+ Be available for the Assessment Team to evaluate using examine, interview, and test methods

ESP respondents must demonstrate knowledge and ownership of CRM requirements during interviews with the CMMC third-party assessment organization (C3PAO). This CRM requirement applies to all ESPs, not just cloud service providers (CSPs).

## ESP assessment rules
<a name="esp-assessment-rules"></a>

The assessment treatment of an ESP depends on whether it is a CSP and whether it handles CUI:

|
|
| ESP type | CUI involvement | Assessment treatment |
| --- |--- |--- |
| CSP that processes, stores, or transmits CUI | Yes | The CSP must meet FedRAMP requirements. A C3PAO accepts FedRAMP authorization as evidence and does not directly assess the CSP's services. You need a CRM. |
| CSP that does not handle CUI | No | The CSP doesn't need to meet FedRAMP requirements. Its services remain in your assessment scope. |
| Non-CSP ESP that handles CUI | Yes | Assessors treat the ESP as an extension of your environment. They assess ESP services within your CMMC scope against all applicable requirements. |
| Non-CSP ESP that does not handle CUI | No | Does not require its own CMMC assessment. Services are in your assessment scope. |
| Staff augmentation ESP | Varies | If you provide all processes, technology, and facilities, the ESP does not need a separate CMMC assessment. |

Your on-premises infrastructure that connects to a CSP or ESP is within the CMMC assessment scope. Assessors evaluate it regardless of the provider's own compliance status.
