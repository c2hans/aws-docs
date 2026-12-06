---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryFinding.html
---

# InventoryFinding

One open finding: a problem a rule found in what it evaluated. Only open findings are returned, so a finding has no status.

## Contents
<a name="API_InventoryFinding_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CertificateIdentifier **   <a name="ACM-Type-InventoryFinding-CertificateIdentifier"></a>
The identifier of the certificate whose findings were requested.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** EvaluatedAt **   <a name="ACM-Type-InventoryFinding-EvaluatedAt"></a>
When the finding was opened or its content last changed, to the second. A change in severity counts as a change in content. Evaluating an unchanged finding again does not change this time.
Type: Timestamp
Required: Yes

 ** FindingId **   <a name="ACM-Type-InventoryFinding-FindingId"></a>
The finding's identifier. It stays the same for the same rule and subject, across evaluations and pages.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** RuleId **   <a name="ACM-Type-InventoryFinding-RuleId"></a>
The rule that produced the finding.
Type: String
Valid Values: `NO_VALID_CERTIFICATE | ACM_RENEWAL_OVERDUE | EXPIRING_SOON | NO_USAGE_EVIDENCE | EXPIRED_CERTIFICATE_IN_USE`
Required: Yes

 ** Scope **   <a name="ACM-Type-InventoryFinding-Scope"></a>
What the rule evaluated.
Type: [FindingScope](API_FindingScope.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** Severity **   <a name="ACM-Type-InventoryFinding-Severity"></a>
How severe the finding is.
Type: String
Valid Values: `CRITICAL | HIGH | MEDIUM | LOW | INFORMATIONAL`
Required: Yes

 ** Actual **   <a name="ACM-Type-InventoryFinding-Actual"></a>
What the rule found, up to 1,024 characters. Absent when the rule does not describe it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** Expected **   <a name="ACM-Type-InventoryFinding-Expected"></a>
What the rule requires, up to 1,024 characters. Absent when the rule does not describe it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** Reason **   <a name="ACM-Type-InventoryFinding-Reason"></a>
Why the rule fired, for a rule with more than one cause. `FindingReason` lists which rules return which reasons. Absent for a rule with one cause.
Type: String
Valid Values: `USAGE_NOT_OBSERVABLE | EXPIRED_NOT_IN_USE | NOT_IN_USE`
Required: No

 ** Remediation **   <a name="ACM-Type-InventoryFinding-Remediation"></a>
How to resolve the finding, up to 1,024 characters. Absent when the rule does not describe it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_InventoryFinding_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryFinding)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryFinding)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryFinding)
