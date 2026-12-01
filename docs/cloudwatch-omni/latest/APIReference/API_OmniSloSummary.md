---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_OmniSloSummary.html
---

# OmniSloSummary

A summary of an SLO, returned by ListOmniSlos. It omits the definition; use GetOmniSlo for it.

## Contents
<a name="API_OmniSloSummary_Contents"></a>

 ** name **   <a name="cloudwatchomni-Type-OmniSloSummary-name"></a>
The display name of the SLO.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.@~()-]+`
Required: Yes

 ** sloArn **   <a name="cloudwatchomni-Type-OmniSloSummary-sloArn"></a>
The Amazon Resource Name (ARN) of the SLO.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`
Required: Yes

 ** sloId **   <a name="cloudwatchomni-Type-OmniSloSummary-sloId"></a>
The stable identifier of the SLO.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

 ** spaceId **   <a name="cloudwatchomni-Type-OmniSloSummary-spaceId"></a>
The ID of the space that owns the SLO.
Type: String
Pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-OmniSloSummary-updatedAt"></a>
The timestamp when the SLO was last updated.
Type: Timestamp
Required: Yes

 ** objective **   <a name="cloudwatchomni-Type-OmniSloSummary-objective"></a>
The target, warning ratio and time window of the SLO, so a list page can show them without a GetOmniSlo per item.
Type: [SloObjective](API_SloObjective.md) object
Required: No

 ** serviceAttributes **   <a name="cloudwatchomni-Type-OmniSloSummary-serviceAttributes"></a>
The service the SLO is about. Absent when the SLO has none.
Type: [SloServiceAttributes](API_SloServiceAttributes.md) object
Required: No

 ** state **   <a name="cloudwatchomni-Type-OmniSloSummary-state"></a>
The current state of the SLO. Absent when the SLO has not been evaluated yet.
Type: [SloStateInfo](API_SloStateInfo.md) object
Required: No

## See Also
<a name="API_OmniSloSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/OmniSloSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/OmniSloSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/OmniSloSummary)
