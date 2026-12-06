---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cmmc-level-2-compliance-on-aws/preparing-for-the-c3pao-assessment.html
---

# Preparing for the C3PAO assessment

The Cybersecurity Maturity Model Certification (CMMC) Assessment Process (CAP) v2.0 defines a structured lifecycle for your assessment. Understanding what happens in each phase helps you prepare effectively.

## Assessment phases
<a name="assessment-phases"></a>

|
|
| Phase | Key activities | What to prepare |
| --- |--- |--- |
| Preliminary Proceedings | The Certified Third-Party Assessment Organization (C3PAO) receives your assessment request, confirms your legal entity (Commercial and Government Entity (CAGE) code), frames the assessment scope, identifies conflicts of interest, and signs the contractual agreement. | Your CAGE code, SPRS UID from any prior self-assessment, and a clear definition of your assessment scope. |
| Phase 1: Pre-Assessment | The Lead CCA reviews your SSP for completeness and accuracy, validates the assessment scope per 32 CFR § 170.19(c), and confirms CRM availability and ESP personnel participation. The Lead CCA determines whether you are prepared to proceed. | A complete, final-form SSP. CRM documentation for all ESPs. Evidence that your controls are implemented and operating. ESP contacts available for interviews. |
| Phase 2: Assess Conformity | The Assessment Team evaluates implementation of all 110 requirements using examine, interview, and test methods per NIST SP 800-171A, and performs depth and coverage sampling. The Assessment Team and your organization hold daily checkpoint meetings. | Personnel who can explain control implementation during interviews. Live demonstrations of controls in operation. Access to your evidence repository and compliance dashboards. |
| Phase 3: Report Results | The Assessment Team compiles results per requirement (MET, NOT MET, NOT APPLICABLE), calculates the final SPRS score, documents POA&Ms for eligible NOT MET requirements, and uploads results to CMMC eMASS. | Understanding of your projected score and any remaining gaps. POA&M documentation ready for any controls not yet fully implemented. |

## Preparing for assessor questions
<a name="preparing-for-assessor-questions"></a>

During Phase 2, your Cybersecurity Maturity Model Certification (CMMC) Third-Party Assessment Organization (C3PAO) assessors will ask specific questions mapped to assessment objectives. The CMMC Assessment Guide Level 2 v2.13 includes potential assessment considerations for each control. Preparing your team to answer these questions is as important as having the technical controls in place.

To prepare effectively:
+ Identify which personnel will be interviewed for each control family. Typical interviewees include system and network administrators, personnel with information security responsibilities, personnel with account management responsibilities, incident response team members, and management leads.
+ For each control, review the assessment objectives from NIST SP 800-171A and confirm that your team can explain how your implementation satisfies each objective.
+ Map each assessor question to the evidence artifact that answers it. When the assessor asks "How do you enforce least privilege?", your team should be able to point to specific IAM policies, IAM Access Analyzer findings, and IAM Identity Center permission sets.
+ Conduct mock interviews before the assessment. Have someone unfamiliar with the implementation play the assessor, ask your team the likely assessment questions, and evaluate whether the responses are clear, specific, and supported by evidence.

## Assessment findings
<a name="assessment-findings"></a>

Per the Assessment Guide and 32 CFR § 170.24, each requirement results in one of three findings:

|
|
| Finding | Meaning |
| --- |--- |
| MET | You satisfy all assessment objectives. Provide evidence in final form. Assessors do not accept drafts, working guides, or unapproved policies. |
| NOT MET | You do not satisfy one or more objectives. If the requirement is eligible for a plan of action and milestones (POA&M), you can place it on a POA&M for remediation within 180 days. |
| NOT APPLICABLE | The requirement does not apply to the system as scoped. Justify this finding in the system security plan (SSP). |
