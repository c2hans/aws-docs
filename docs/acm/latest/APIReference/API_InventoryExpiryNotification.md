---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryExpiryNotification.html
---

# InventoryExpiryNotification

Certificate expiry notifications for the organization. A notification is sent at the chosen `Frequency` for each certificate that is not expired or revoked and whose `NotAfter` is within `LeadTimeDays`. Notifications are sent only while inventory `Status` is `ENABLED`.

With `Enabled` `true`, the topic must be a standard Amazon SNS topic in the management account, the home Region, and the partition of the endpoint you call. Nothing is delivered until `LastDeliveryStatus` is `VERIFIED`.

## Contents
<a name="API_InventoryExpiryNotification_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Channel **   <a name="ACM-Type-InventoryExpiryNotification-Channel"></a>
Where notifications are delivered. Set together with `TopicArn`.
Type: String
Valid Values: `SNS`
Required: No

 ** Enabled **   <a name="ACM-Type-InventoryExpiryNotification-Enabled"></a>
Specifies whether notifications are sent. Defaults to `false`. When `true`, `Channel` and `TopicArn` are required.
Type: Boolean
Required: No

 ** Frequency **   <a name="ACM-Type-InventoryExpiryNotification-Frequency"></a>
How often a notification is sent for a certificate within `LeadTimeDays`. Defaults to `ONCE`.
Type: String
Valid Values: `ONCE | DAILY | WEEKLY`
Required: No

 ** LeadTimeDays **   <a name="ACM-Type-InventoryExpiryNotification-LeadTimeDays"></a>
Days before `NotAfter` that notifications start: 7, 30, 60, or 90. Defaults to 7.
Type: Integer
Valid Range: Minimum value of 7. Maximum value of 90.
Required: No

 ** TopicArn **   <a name="ACM-Type-InventoryExpiryNotification-TopicArn"></a>
The Amazon SNS topic to publish to. Set together with `Channel`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `arn:aws(-[a-z]+)*:sns:[a-z]{2,}(-[a-z]+)+-[0-9]+:[0-9]{12}:([A-Za-z0-9_-]{1,256}|[A-Za-z0-9_-]{1,251}\.fifo)`
Required: No

## See Also
<a name="API_InventoryExpiryNotification_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryExpiryNotification)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryExpiryNotification)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryExpiryNotification)
