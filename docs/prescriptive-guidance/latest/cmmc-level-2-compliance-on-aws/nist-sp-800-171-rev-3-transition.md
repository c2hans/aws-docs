---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cmmc-level-2-compliance-on-aws/nist-sp-800-171-rev-3-transition.html
---

# NIST SP 800-171 Rev 3 transition

Cybersecurity Maturity Model Certification (CMMC) Level 2 currently assesses against National Institute of Standards and Technology (NIST) Special Publication (SP) 800-171 Revision 2. However, NIST published [SP 800-171 Revision 3](https://csrc.nist.gov/publications/detail/sp/800-171/rev-3/final) in May 2024, and the US Department of Defense (DoD) published mandatory [Organization-Defined Parameters (ODPs) for Revision 3](https://dodcio.defense.gov/Portals/0/Documents/CMMC/OrgDefinedParmsNISTSP800-171.pdf) in April 2025. The DoD hasn't yet amended Title 32 of the Code of Federal Regulations (CFR) Part 170 to incorporate Revision 3, and the transition timeline isn't publicly defined. Monitor DoD announcements and plan for the coming changes.

## Key changes in Rev 3
<a name="key-changes-in-rev-3"></a>
+ Three new control families are added: Planning (PL), System and Services Acquisition (SA), and Supply Chain Risk Management (SR).
+ Rev 3 introduces ODPs across 50 of its 97 controls, requiring organizations to define specific values for frequencies, time periods, event types, and thresholds. The DoD has published mandatory values for all ODPs.
+ Of the 124 mapped requirements between Rev 2 and Rev 3, 47 gained new ODPs, 46 had significant language changes, 33 were withdrawn (consolidated or removed), 13 are entirely new with no Rev 2 equivalent, 18 had no significant change, and 15 had minor changes.
+ The identifier format changes from "3.1.1" (Rev 2) to "03.01.01" (Rev 3). Do not mix these formats in the same document.

## Preparing for the transition
<a name="preparing-for-the-transition"></a>

Organizations that implement Rev 2 controls effectively are better prepared for Rev 3 because the core security intent remains consistent across revisions. To reduce future rework:
+ Structure your SSP sections modularly by control family so you can update individual controls without rewriting the entire document.
+ Design automation (AWS Config rules, service control policies (SCPs), conformance packs) with metadata tags that can accommodate Rev 3 control identifiers.
+ When building Rev 2 documentation, note the Rev 3 mapping where relevant.

Current engagements should focus on Rev 2 compliance while structuring documentation for Rev 3 adaptability.
