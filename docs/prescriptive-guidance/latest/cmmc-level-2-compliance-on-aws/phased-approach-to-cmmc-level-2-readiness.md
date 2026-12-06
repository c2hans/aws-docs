---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cmmc-level-2-compliance-on-aws/phased-approach-to-cmmc-level-2-readiness.html
---

# A phased approach to CMMC Level 2 readiness

After reading this guide you will be able to:
+ Scope your Controlled Unclassified Information (CUI) boundary on AWS using multi-account architecture
+ Implement the 110 security requirements in National Institute of Standards and Technology (NIST) Special Publication (SP) 800-171 Revision 2 using AWS services
+ Build automated evidence collection pipelines for Cybersecurity Maturity Model Certification (CMMC) Third-Party Assessment Organization (C3PAO) assessments
+ Establish continuous monitoring to help sustain compliance
+ Understand Supplier Performance Risk System (SPRS) scoring, Plan of Action and Milestones (POA&M) eligibility, and remediation prioritization
+ Prepare personnel and documentation for C3PAO assessment phases

## Phases of CMMC Level 2 readiness
<a name="phases-of-cmmc-level-2-readiness"></a>

These three phases provide a concrete path from initial scoping through assessment readiness. Each phase builds on the previous one. The timeline depends on whether you are working with an existing AWS environment or are building from scratch.

## Phase 1: Assess and scope your CUI environment
<a name="assess-and-scope-your-cui-environment"></a>
+ Identify all contracts that involve Controlled Unclassified Information (CUI) and determine your required Cybersecurity Maturity Model Certification (CMMC) level
+ Choose your deployment Region: AWS GovCloud (US) for International Traffic in Arms Regulations (ITAR)/Security Requirements Guide (SRG) Impact Level 4 (IL4)\+ workloads, or commercial US East/West with Federal Information Processing Standards (FIPS) endpoints for CUI workloads without those overlays
+ Design your multi-account structure: management account, CUI workload account(s), shared services account, and security and log archive account
+ Classify all assets using the five CMMC scoping categories: CUI Assets, Security Protection Assets, Contractor Risk Managed Assets (CRMAs), Specialized Assets, and Out-of-Scope Assets
+ Map your CUI data flows and define your assessment boundary using AWS Organizations and Amazon Virtual Private Cloud (Amazon VPC)
+ Inventory all external service providers (ESPs) and cloud service providers (CSPs), determine Federal Risk and Authorization Management Program (FedRAMP) status, and begin Customer Responsibility Matrix (CRM) documentation
+ Enable foundational services: AWS Config, AWS CloudTrail (organization trail), AWS Security Hub, Amazon GuardDuty and Amazon Inspector
+ Conduct an initial gap assessment against National Institute of Standards and Technology (NIST) Special Publication (SP) 800-171 Revision 2 requirements and calculate your Supplier Performance Risk System (SPRS) score
+ Prioritize remediation in this order: Plan of Action and Milestones (POA&M)-ineligible requirements first, then 5-point Basic requirements, then 1-point Derived requirements

## Phase 2: Implement controls and automate evidence
<a name="implement-controls-and-automate-evidence"></a>
+ Deploy the Cybersecurity Maturity Model Certification (CMMC) 2.0 Level 2 conformance pack in AWS Config for continuous compliance evaluation
+ Configure Federal Information Processing Standard (FIPS)-validated endpoints for all AWS service calls within your controlled unclassified information (CUI) boundary
+ Implement access control, encryption, and boundary protection controls using AWS Identity and Access Management (IAM), AWS Key Management Service (AWS KMS), and AWS Network Firewall
+ Address the 10 customer-only controls that require organizational policies or non-AWS technology
+ Build continuous vulnerability scanning and patch management workflows with [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/) and AWS Systems Manager
+ Set up your security protection data (SPD) evidence pipeline: AWS Security Hub findings, AWS Config evaluations, CloudTrail logs, and Amazon Inspector reports flowing into the evidence repository
+ Document your System Security Plan (SSP), addressing all assessment objectives per control, plans of action and milestones (POA&Ms), and network diagrams
+ Complete customer responsibility matrix (CRM) documentation for all external service providers (ESPs) and confirm ESP personnel availability for assessment interviews

## Phase 3: Validate and prepare for assessment
<a name="validate-and-prepare-for-assessment"></a>
+ Run a mock assessment against all 110 controls and 320 assessment objectives using your automated evidence
+ Conduct mock interviews with the personnel that the C3PAO will interview
+ Close any remaining POA&M items. You must close POA&Ms within 180 days
+ Verify your SPRS score meets the 88-point threshold for Conditional status (or 110 for Final status)
+ Engage your C3PAO and provide access to your evidence repository and compliance dashboards
+ Establish continuous monitoring processes and annual affirmation procedures to maintain certification between assessments

Organizations with existing AWS environments and security tooling can typically complete Phases 1-3 in 90-120 days. Organizations building new environments should plan for 150-180 days. In either case, starting now helps you meet the November 2026 Phase 2 deadline.
