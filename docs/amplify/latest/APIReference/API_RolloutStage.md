---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RolloutStage.html
---

# RolloutStage

A stage in a gradual rollout schedule.

## Contents
<a name="API_RolloutStage_Contents"></a>

 ** Weight **   <a name="amplifygen3-Type-RolloutStage-Weight"></a>
The percentage of traffic shifted to the new deployment at this stage.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: Yes

 ** EffectiveAt **   <a name="amplifygen3-Type-RolloutStage-EffectiveAt"></a>
The time at which this rollout stage takes effect. The value is in ISO-8601 format.
Type: Timestamp
Required: No

## See Also
<a name="API_RolloutStage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RolloutStage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RolloutStage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RolloutStage)
