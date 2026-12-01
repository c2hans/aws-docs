---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_AutoInvestigationEntry.html
---

# AutoInvestigationEntry

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

One automatic-investigation entry: the integration that investigates observations, and the lowest severity it investigates. An entry covers the entire account.

## Contents
<a name="API_AutoInvestigationEntry_Contents"></a>

 ** integrationArn **   <a name="cloudwatchomni-Type-AutoInvestigationEntry-integrationArn"></a>
The ARN of an active AWS DevOps Agent integration in the account and Region of the configuration. At most 1011 characters, the AWS-wide ARN limit.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:.+`
Required: Yes

 ** minimumSeverity **   <a name="cloudwatchomni-Type-AutoInvestigationEntry-minimumSeverity"></a>
The lowest observation severity that starts an investigation. An investigation starts only for an observation whose severity, ranked LOW below MEDIUM below HIGH, is at or above this value. In a PutIntelligenceConfiguration request, an entry for the stored entry's integration sent without this member keeps the stored value. A new entry, or an entry for another integration, sent without it gets HIGH, so only HIGH observations start an investigation. GetIntelligenceConfiguration and the PutIntelligenceConfiguration output always show the value in effect, HIGH for an entry stored without one.
Type: String
Valid Values: `LOW | MEDIUM | HIGH`
Required: No

## See Also
<a name="API_AutoInvestigationEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/AutoInvestigationEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/AutoInvestigationEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/AutoInvestigationEntry)
