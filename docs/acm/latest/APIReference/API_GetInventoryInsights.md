---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_GetInventoryInsights.html
---

# GetInventoryInsights

Returns certificate counts from certificate inventory for organizations in AWS Certificate Manager (ACM), broken down by the requested aggregates. An aggregate groups the count by one property, such as Region or key algorithm. The counts can be older than the request, so each result carries its own `UpdatedAt`. For a count under any other filter, use [SearchInventory](API_SearchInventory.md).

You must call this operation from the organization's management account or its delegated administrator account. Otherwise, the operation returns `AccessDeniedException`. Before the first [PutInventoryConfiguration](API_PutInventoryConfiguration.md) call, only the management account can call it.

## Request Syntax
<a name="API_GetInventoryInsights_RequestSyntax"></a>

```
{
   "RequestedAggregates": [
      { ... }
   ]
}
```

## Request Parameters
<a name="API_GetInventoryInsights_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

**Note**
In the following list, the required parameters are described first.

 ** [RequestedAggregates](#API_GetInventoryInsights_RequestSyntax) **   <a name="ACM-GetInventoryInsights-request-RequestedAggregates"></a>
The aggregates to return, 0 to 25 entries, each at most once. `CertificateCount` is always returned.
Type: Array of [InventoryAggregateRequest](API_InventoryAggregateRequest.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.
Required: Yes

## Response Syntax
<a name="API_GetInventoryInsights_ResponseSyntax"></a>

```
{
   "Aggregates": [
      {
         "Aggregate": "string",
         "CertificateTypeGroups": [
            {
               "CertificateCount": number,
               "CertificateType": "string",
               "Groups": [
                  {
                     "Count": number,
                     "MaxDays": number,
                     "MinDays": number,
                     "Value": "string"
                  }
               ]
            }
         ],
         "Groups": [
            {
               "Count": number,
               "MaxDays": number,
               "MinDays": number,
               "Value": "string"
            }
         ],
         "OtherCount": number,
         "Status": "string",
         "UpdatedAt": number
      }
   ],
   "CertificateCount": number,
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetInventoryInsights_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Aggregates](#API_GetInventoryInsights_ResponseSyntax) **   <a name="ACM-GetInventoryInsights-response-Aggregates"></a>
One result for each requested aggregate, in request order.
Type: Array of [InventoryAggregateResult](API_InventoryAggregateResult.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

 ** [CertificateCount](#API_GetInventoryInsights_ResponseSyntax) **   <a name="ACM-GetInventoryInsights-response-CertificateCount"></a>
The number of certificates in the organization's inventory.
Type: Long

 ** [UpdatedAt](#API_GetInventoryInsights_ResponseSyntax) **   <a name="ACM-GetInventoryInsights-response-UpdatedAt"></a>
When `CertificateCount` was last recomputed, in UTC. Absent when the organization's counts have not been computed yet.
Type: Timestamp

## Errors
<a name="API_GetInventoryInsights_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have access required to perform this action.
HTTP Status Code: 400

 ** InternalServerException **
The request processing has failed because of an unknown error, exception, or failure.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied because it exceeded a quota.
 ** throttlingReasons **
One or more reasons why the request was throttled.
HTTP Status Code: 400

 ** ValidationException **
The supplied input failed to satisfy constraints of an AWS service.
HTTP Status Code: 400

## See Also
<a name="API_GetInventoryInsights_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/GetInventoryInsights)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/GetInventoryInsights)
