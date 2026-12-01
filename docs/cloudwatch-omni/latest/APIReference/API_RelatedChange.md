---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_RelatedChange.html
---

# RelatedChange

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A change that an observation cites as related.

## Contents
<a name="API_RelatedChange_Contents"></a>

 ** changedAt **   <a name="cloudwatchomni-Type-RelatedChange-changedAt"></a>
When the change happened at its source.
Type: Timestamp
Required: Yes

 ** changeId **   <a name="cloudwatchomni-Type-RelatedChange-changeId"></a>
The identifier of the change.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** node **   <a name="cloudwatchomni-Type-RelatedChange-node"></a>
The node where the change happened, in the same shape as an affected node.
Type: [ObservationNode](API_ObservationNode.md) object
Required: Yes

 ** source **   <a name="cloudwatchomni-Type-RelatedChange-source"></a>
The system that reported the change.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** summary **   <a name="cloudwatchomni-Type-RelatedChange-summary"></a>
One line on what the change did.
Type: String
Required: Yes

 ** type **   <a name="cloudwatchomni-Type-RelatedChange-type"></a>
The kind of change.
Type: String
Valid Values: `DEPLOY | CONFIG_CHANGE`
Required: Yes

## See Also
<a name="API_RelatedChange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/RelatedChange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/RelatedChange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/RelatedChange)
