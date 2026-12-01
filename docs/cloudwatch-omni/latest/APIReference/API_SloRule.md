---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloRule.html
---

# SloRule

An alert built on a service level objective (SLO). The service evaluates the SLO's published burn rates and error budget on the alert's behalf and GetAlert returns the rule as written. CreateAlert requires sloId, condition and evaluation. UpdateAlert applies each supplied member independently and preserves omitted members.

## Contents
<a name="API_SloRule_Contents"></a>

 ** condition **   <a name="cloudwatchomni-Type-SloRule-condition"></a>
What makes the alert fire. Exactly one member is set. Required on create; omit on update to keep the current condition. When supplied on update, the condition block is replaced whole.
Type: [SloAlertCondition](API_SloAlertCondition.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** evaluation **   <a name="cloudwatchomni-Type-SloRule-evaluation"></a>
The evaluation cadence and durations. Required on create; omit on update to keep the current evaluation settings. When supplied on update, the evaluation block is replaced whole.
Type: [AlertEvaluation](API_AlertEvaluation.md) object
Required: No

 ** noData **   <a name="cloudwatchomni-Type-SloRule-noData"></a>
How the alert behaves when no fresh SLO measurement is available. Omit on create to use NODATA. Omit on update to keep the current behavior. When supplied on update, the noData block is replaced whole.
Type: [NoData](API_NoData.md) object
Required: No

 ** sloId **   <a name="cloudwatchomni-Type-SloRule-sloId"></a>
The SLO the alert is built on. It must be in the same space as the alert, and the caller must be allowed to read it. Required on create; omit on update to keep the current SLO.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: No

## See Also
<a name="API_SloRule_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloRule)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloRule)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloRule)
