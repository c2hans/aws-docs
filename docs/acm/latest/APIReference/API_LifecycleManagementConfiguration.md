---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_LifecycleManagementConfiguration.html
---

# LifecycleManagementConfiguration

Whether certificate actions for organizations are on, and how far their setup has progressed.

## Contents
<a name="API_LifecycleManagementConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** ProvisioningStatus **   <a name="ACM-Type-LifecycleManagementConfiguration-ProvisioningStatus"></a>
How far setup of certificate actions for organizations has progressed in the organization's member accounts.
Type: String
Valid Values: `ENABLING | ENABLED | DISABLING | DISABLED | FAILED`
Required: Yes

 ** Status **   <a name="ACM-Type-LifecycleManagementConfiguration-Status"></a>
Specifies whether certificate actions for organizations are on.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** ProvisioningStatusReason **   <a name="ACM-Type-LifecycleManagementConfiguration-ProvisioningStatusReason"></a>
Why setup failed. Present only when `ProvisioningStatus` is `FAILED`.
Type: [ProvisioningStatusReason](API_ProvisioningStatusReason.md) object
Required: No

## See Also
<a name="API_LifecycleManagementConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/LifecycleManagementConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/LifecycleManagementConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/LifecycleManagementConfiguration)
