---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_IntelligenceNotificationTargetEntry.html
---

# IntelligenceNotificationTargetEntry

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

One notification target stored on the Intelligence configuration, with its service-assigned identifier.

## Contents
<a name="API_IntelligenceNotificationTargetEntry_Contents"></a>

 ** target **   <a name="cloudwatchomni-Type-IntelligenceNotificationTargetEntry-target"></a>
The destination.
Type: [IntelligenceNotificationTarget](API_IntelligenceNotificationTarget.md) object
Required: Yes

 ** filter **   <a name="cloudwatchomni-Type-IntelligenceNotificationTargetEntry-filter"></a>
The routing filter that selects which notifications reach this target. Optional. The filter sent with an entry replaces the stored one, and an entry sent without filter has no filter, so to keep an existing entry's filter, send it back with the entry. Unlike target, the filter of an existing entry may change, and a change to it is a change to notificationTargets.
Type: [IntelligenceNotificationFilter](API_IntelligenceNotificationFilter.md) object
Required: No

 ** targetId **   <a name="cloudwatchomni-Type-IntelligenceNotificationTargetEntry-targetId"></a>
The identifier the service assigns to the entry when it is first saved. Omit it on a new entry. To keep an existing entry, echo its targetId and its target unchanged; its filter may change. An entry whose targetId is not stored on the configuration, or whose target differs from the stored target for that targetId, is rejected.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: No

## See Also
<a name="API_IntelligenceNotificationTargetEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/IntelligenceNotificationTargetEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/IntelligenceNotificationTargetEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/IntelligenceNotificationTargetEntry)
