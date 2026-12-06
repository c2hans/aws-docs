---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_GetInventoryConfiguration.html
---

# GetInventoryConfiguration

Returns the organization's configuration for certificate inventory for organizations in AWS Certificate Manager (ACM). The configuration says which Regions and accounts are collected, how long data is kept, and whether collection is on. It also shows the setup status, the organization's ACM plan, and whether certificate actions for organizations are on.

You must call this operation from the organization's management account or its delegated administrator account. Otherwise, the operation returns `AccessDeniedException`. Before the first [PutInventoryConfiguration](API_PutInventoryConfiguration.md) call, the operation returns `ResourceNotFoundException`.

## Response Syntax
<a name="API_GetInventoryConfiguration_ResponseSyntax"></a>

```
{
   "Configuration": {
      "AccountScope": {
         "AccountIds": [ "string" ],
         "Mode": "string",
         "OrganizationalUnitIds": [ "string" ]
      },
      "DataRetentionDays": number,
      "ExpiryNotification": {
         "Channel": "string",
         "Enabled": boolean,
         "Frequency": "string",
         "LeadTimeDays": number,
         "TopicArn": "string"
      },
      "HomeRegion": "string",
      "InventoryTierConfiguration": {
         "ScheduledChange": {
            "EffectiveAt": number,
            "Tier": "string"
         },
         "Status": "string",
         "Tier": "string"
      },
      "LastDeliveryStatus": {
         "Message": "string",
         "Status": "string",
         "UpdatedAt": number
      },
      "LifecycleManagement": {
         "ProvisioningStatus": "string",
         "ProvisioningStatusReason": {
            "Code": "string",
            "Message": "string"
         },
         "Status": "string"
      },
      "ProvisioningStatus": "string",
      "ProvisioningStatusReason": {
         "Code": "string",
         "Message": "string"
      },
      "RegionalScope": {
         "Mode": "string",
         "Regions": [ "string" ]
      },
      "Status": "string"
   }
}
```

## Response Elements
<a name="API_GetInventoryConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Configuration](#API_GetInventoryConfiguration_ResponseSyntax) **   <a name="ACM-GetInventoryConfiguration-response-Configuration"></a>
The organization's inventory configuration.
Type: [InventoryConfiguration](API_InventoryConfiguration.md) object

## Errors
<a name="API_GetInventoryConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have access required to perform this action.
HTTP Status Code: 400

 ** InternalServerException **
The request processing has failed because of an unknown error, exception, or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified certificate cannot be found in the caller's account or the caller's account cannot be found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was denied because it exceeded a quota.
 ** throttlingReasons **
One or more reasons why the request was throttled.
HTTP Status Code: 400

## See Also
<a name="API_GetInventoryConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/GetInventoryConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/GetInventoryConfiguration)
