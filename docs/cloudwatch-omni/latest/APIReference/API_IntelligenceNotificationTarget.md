---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_IntelligenceNotificationTarget.html
---

# IntelligenceNotificationTarget

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A destination for Intelligence notifications.

## Contents
<a name="API_IntelligenceNotificationTarget_Contents"></a>

 ** arn **   <a name="cloudwatchomni-Type-IntelligenceNotificationTarget-arn"></a>
For slack and pagerduty, the ARN of the connected integration, as returned by ListIntegrations, in the account and Region of the configuration. This is the integration ARN, not a channel or service ARN. For sns, the ARN of a standard SNS topic in the same partition and Region, in any account. At most 1011 characters, the AWS-wide ARN limit.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:.+`
Required: Yes

 ** type **   <a name="cloudwatchomni-Type-IntelligenceNotificationTarget-type"></a>
The kind of destination.
Type: String
Valid Values: `sns | slack | pagerduty`
Required: Yes

 ** metadata **   <a name="cloudwatchomni-Type-IntelligenceNotificationTarget-metadata"></a>
Target-specific metadata. The accepted keys depend on type, and any other key is rejected with ValidationException.
- slack: channel (required), the Slack channel name, and channelId (optional), the Slack channel identifier. When a target is added, the service resolves the channel name to its identifier and stores it as channelId, and notifications are posted to that identifier, so renaming the channel does not break the target. A channel the integration's app cannot see is rejected. A channelId sent with a new target must identify the named channel. No other key is accepted. - pagerduty: service\_name (required), the exact, case-sensitive name of the PagerDuty service or event orchestration to page, and the optional keys serviceId (the PagerDuty service identifier), class, group, and component. No other key is accepted. - sns: absent or empty. No key is accepted.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[A-Za-z][A-Za-z0-9_]*`
Value Length Constraints: Minimum length of 0. Maximum length of 1024.
Value Pattern: `[^\x00-\x1F\x7F-\x9F<>]*`
Required: No

## See Also
<a name="API_IntelligenceNotificationTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/IntelligenceNotificationTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/IntelligenceNotificationTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/IntelligenceNotificationTarget)
