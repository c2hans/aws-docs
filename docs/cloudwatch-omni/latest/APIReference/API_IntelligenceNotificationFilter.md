---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_IntelligenceNotificationFilter.html
---

# IntelligenceNotificationFilter

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

The routing filter of a notification target, a list of services and a minimum severity. An observation reaches the target only when the service list is empty or absent or the observation names a listed service, and the minimum is absent or the observation's severity is at or above it. An absent filter, or a filter with neither member set, places no restriction on the target. Any other member is rejected.

## Contents
<a name="API_IntelligenceNotificationFilter_Contents"></a>

 ** minimumSeverity **   <a name="cloudwatchomni-Type-IntelligenceNotificationFilter-minimumSeverity"></a>
The lowest severity that reaches this target. The observation reaches the target when its severity, ranked LOW below MEDIUM below HIGH, is at or above this value. Absent means all severities. LOW has the same effect as absent.
Type: String
Valid Values: `LOW | MEDIUM | HIGH`
Required: No

 ** services **   <a name="cloudwatchomni-Type-IntelligenceNotificationFilter-services"></a>
The services whose observations reach this target. The observation reaches the target when any of its affected service names equals a listed name, ignoring case. An observation can name several services, and one match is enough. An observation with no affected services matches no list. Empty or absent means all services. Each name is 1 to 256 characters with no leading or trailing whitespace, and two names that differ only in case are rejected as duplicates. Names are stored as given and are not checked against the account's services.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `\S(?:[\s\S]*\S)?`
Required: No

## See Also
<a name="API_IntelligenceNotificationFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/IntelligenceNotificationFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/IntelligenceNotificationFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/IntelligenceNotificationFilter)
