---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryNotificationDeliveryStatus.html
---

# InventoryNotificationDeliveryStatus

The latest verification or delivery outcome for the configured topic.

## Contents
<a name="API_InventoryNotificationDeliveryStatus_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Status **   <a name="ACM-Type-InventoryNotificationDeliveryStatus-Status"></a>
The latest outcome.
Type: String
Valid Values: `PENDING_VERIFICATION | VERIFIED | VERIFICATION_FAILED | DELIVERED | DELIVERY_FAILED`
Required: Yes

 ** Message **   <a name="ACM-Type-InventoryNotificationDeliveryStatus-Message"></a>
Why verification or delivery failed. Present only for `VERIFICATION_FAILED` and `DELIVERY_FAILED`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** UpdatedAt **   <a name="ACM-Type-InventoryNotificationDeliveryStatus-UpdatedAt"></a>
When `Status` last changed. Can be absent while `PENDING_VERIFICATION`.
Type: Timestamp
Required: No

## See Also
<a name="API_InventoryNotificationDeliveryStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryNotificationDeliveryStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryNotificationDeliveryStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryNotificationDeliveryStatus)
