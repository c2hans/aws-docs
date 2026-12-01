---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_OmniSlo.html
---

# OmniSlo

A service level objective: a reliability target for a service, measured over a time window, for example 99.9 percent of checkout requests succeed over a rolling 30 days.

## Contents
<a name="API_OmniSlo_Contents"></a>

 ** accountId **   <a name="cloudwatchomni-Type-OmniSlo-accountId"></a>
The AWS account ID that owns the SLO.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-OmniSlo-name"></a>
The display name of the SLO.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.@~()-]+`
Required: Yes

 ** objective **   <a name="cloudwatchomni-Type-OmniSlo-objective"></a>
The reliability target, the warning threshold and the window the target is measured over.
Type: [SloObjective](API_SloObjective.md) object
Required: Yes

 ** revision **   <a name="cloudwatchomni-Type-OmniSlo-revision"></a>
Increments when the SLI changes, including its period length. Marks the point at which the window totals restarted.
Type: Integer
Required: Yes

 ** sli **   <a name="cloudwatchomni-Type-OmniSlo-sli"></a>
What the SLO measures.
Type: [Sli](API_Sli.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** sloArn **   <a name="cloudwatchomni-Type-OmniSlo-sloArn"></a>
The Amazon Resource Name (ARN) of the SLO.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`
Required: Yes

 ** sloId **   <a name="cloudwatchomni-Type-OmniSlo-sloId"></a>
The stable identifier of the SLO, used to address it in every operation.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

 ** spaceId **   <a name="cloudwatchomni-Type-OmniSlo-spaceId"></a>
The ID of the space that owns the SLO.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-OmniSlo-updatedAt"></a>
The timestamp when the SLO was last updated.
Type: Timestamp
Required: Yes

 ** description **   <a name="cloudwatchomni-Type-OmniSlo-description"></a>
An optional description of the SLO.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\p{L}\p{N} _.,:/=+\-@%~()]*`
Required: No

 ** serviceAttributes **   <a name="cloudwatchomni-Type-OmniSlo-serviceAttributes"></a>
The service the SLO is about. Absent when the SLO has none. Descriptive only: never used for authorization.
Type: [SloServiceAttributes](API_SloServiceAttributes.md) object
Required: No

 ** state **   <a name="cloudwatchomni-Type-OmniSlo-state"></a>
The current state of the SLO. Read-only and system-managed. Absent when the SLO has not been evaluated yet.
Type: [SloStateInfo](API_SloStateInfo.md) object
Required: No

## See Also
<a name="API_OmniSlo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/OmniSlo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/OmniSlo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/OmniSlo)
