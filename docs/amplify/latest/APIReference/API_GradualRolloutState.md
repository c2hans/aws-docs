---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GradualRolloutState.html
---

# GradualRolloutState

The current state of a gradual rollout.

## Contents
<a name="API_GradualRolloutState_Contents"></a>

 ** CurrentStageIndex **   <a name="amplifygen3-Type-GradualRolloutState-CurrentStageIndex"></a>
The index of the current gradual rollout stage.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 19.
Required: Yes

 ** Schedule **   <a name="amplifygen3-Type-GradualRolloutState-Schedule"></a>
The stages of the gradual rollout.
Type: Array of [RolloutStage](API_RolloutStage.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

 ** SourceRoutingConfig **   <a name="amplifygen3-Type-GradualRolloutState-SourceRoutingConfig"></a>
The traffic routing at the start of the gradual rollout.
Type: Array of [RoutingConfigEntry](API_RoutingConfigEntry.md) objects
Array Members: Fixed number of 1 item.
Required: Yes

 ** StartedAt **   <a name="amplifygen3-Type-GradualRolloutState-StartedAt"></a>
The time at which processing started. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** Status **   <a name="amplifygen3-Type-GradualRolloutState-Status"></a>
The status of the resource.
Type: String
Valid Values: `IN_PROGRESS | COMPLETED | CANCELLED`
Required: Yes

 ** TargetRoutingConfig **   <a name="amplifygen3-Type-GradualRolloutState-TargetRoutingConfig"></a>
The traffic routing at the end of the gradual rollout.
Type: Array of [RoutingConfigEntry](API_RoutingConfigEntry.md) objects
Array Members: Fixed number of 1 item.
Required: Yes

 ** EndedAt **   <a name="amplifygen3-Type-GradualRolloutState-EndedAt"></a>
The time at which processing ended. The value is in ISO-8601 format.
Type: Timestamp
Required: No

## See Also
<a name="API_GradualRolloutState_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GradualRolloutState)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GradualRolloutState)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GradualRolloutState)
