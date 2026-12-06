---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryConfiguration.html
---

# InventoryConfiguration

The organization's inventory configuration.

## Contents
<a name="API_InventoryConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AccountScope **   <a name="ACM-Type-InventoryConfiguration-AccountScope"></a>
The accounts collected from.
Type: [AccountScope](API_AccountScope.md) object
Required: Yes

 ** DataRetentionDays **   <a name="ACM-Type-InventoryConfiguration-DataRetentionDays"></a>
How many days inventory data is kept.
Type: Integer
Required: Yes

 ** ExpiryNotification **   <a name="ACM-Type-InventoryConfiguration-ExpiryNotification"></a>
Certificate expiry notifications as stored. Until they are configured, `Enabled` is `false`, `LeadTimeDays` is 7, and `Frequency` is `ONCE`.
Type: [InventoryExpiryNotification](API_InventoryExpiryNotification.md) object
Required: Yes

 ** HomeRegion **   <a name="ACM-Type-InventoryConfiguration-HomeRegion"></a>
The Region where the configuration is managed: the Region of your first [PutInventoryConfiguration](API_PutInventoryConfiguration.md) call.
Type: String
Length Constraints: Minimum length of 6. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)+-[0-9]+`
Required: Yes

 ** LifecycleManagement **   <a name="ACM-Type-InventoryConfiguration-LifecycleManagement"></a>
The state of certificate actions for organizations.
Type: [LifecycleManagementConfiguration](API_LifecycleManagementConfiguration.md) object
Required: Yes

 ** ProvisioningStatus **   <a name="ACM-Type-InventoryConfiguration-ProvisioningStatus"></a>
How far setup of the current configuration has progressed in the organization's accounts.
Type: String
Valid Values: `ENABLING | ENABLED | DISABLING | DISABLED | FAILED`
Required: Yes

 ** RegionalScope **   <a name="ACM-Type-InventoryConfiguration-RegionalScope"></a>
The Regions collected from.
Type: [RegionalScope](API_RegionalScope.md) object
Required: Yes

 ** Status **   <a name="ACM-Type-InventoryConfiguration-Status"></a>
Specifies whether collection is on. After a `DISABLED` request, `Status` stays `ENABLED` until the organization's ACM plan ends.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** InventoryTierConfiguration **   <a name="ACM-Type-InventoryConfiguration-InventoryTierConfiguration"></a>
The organization's ACM plan. Absent when the organization has no plan. [PutInventoryConfiguration](API_PutInventoryConfiguration.md) does not return it.
Type: [InventoryTierConfiguration](API_InventoryTierConfiguration.md) object
Required: No

 ** LastDeliveryStatus **   <a name="ACM-Type-InventoryConfiguration-LastDeliveryStatus"></a>
The latest verification or delivery outcome for `ExpiryNotification`. Absent while inventory `Status` is `DISABLED` or notifications are off.
Type: [InventoryNotificationDeliveryStatus](API_InventoryNotificationDeliveryStatus.md) object
Required: No

 ** ProvisioningStatusReason **   <a name="ACM-Type-InventoryConfiguration-ProvisioningStatusReason"></a>
Why setup failed. Present only when `ProvisioningStatus` is `FAILED`.
Type: [ProvisioningStatusReason](API_ProvisioningStatusReason.md) object
Required: No

## See Also
<a name="API_InventoryConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryConfiguration)
