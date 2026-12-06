---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_ListInventoryRelatedResources.html
---

# ListInventoryRelatedResources

Lists the resources that one certificate maps to: ACM certificates, AWS Private CA certificates, and AWS Private CA certificate authorities. Related resources are sorted by `ResourceArn`, in ascending order.

You must call this operation from the organization's management account or its delegated administrator account. Otherwise, the operation returns `AccessDeniedException`. The operation returns `ResourceNotFoundException` if the inventory has no certificate with the identifier. Before the first [PutInventoryConfiguration](API_PutInventoryConfiguration.md) call, the management account gets `ResourceNotFoundException`, and a delegated administrator gets `AccessDeniedException`.

## Request Syntax
<a name="API_ListInventoryRelatedResources_RequestSyntax"></a>

```
{
   "CertificateIdentifier": "{{string}}",
   "MaxResults": {{number}},
   "NextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_ListInventoryRelatedResources_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

**Note**
In the following list, the required parameters are described first.

 ** [CertificateIdentifier](#API_ListInventoryRelatedResources_RequestSyntax) **   <a name="ACM-ListInventoryRelatedResources-request-CertificateIdentifier"></a>
The identifier of the certificate whose related resources to list, as [SearchInventory](API_SearchInventory.md) returns it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** [MaxResults](#API_ListInventoryRelatedResources_RequestSyntax) **   <a name="ACM-ListInventoryRelatedResources-request-MaxResults"></a>
The maximum number of related resources to return, 1 to 100. Defaults to 25.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_ListInventoryRelatedResources_RequestSyntax) **   <a name="ACM-ListInventoryRelatedResources-request-NextToken"></a>
The `NextToken` from the previous response, to read the next page. Use the same `CertificateIdentifier`. Otherwise, the operation returns `ValidationException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## Response Syntax
<a name="API_ListInventoryRelatedResources_ResponseSyntax"></a>

```
{
   "NextToken": "string",
   "RelatedResources": [
      {
         "AssociationStatus": "string",
         "IssuanceType": "string",
         "Metadata": { ... },
         "ResourceArn": "string",
         "ResourceType": "string"
      }
   ],
   "TotalCount": number,
   "TotalCountRelation": "string"
}
```

## Response Elements
<a name="API_ListInventoryRelatedResources_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [RelatedResources](#API_ListInventoryRelatedResources_ResponseSyntax) **   <a name="ACM-ListInventoryRelatedResources-response-RelatedResources"></a>
The related resources on this page, sorted by `ResourceArn` in ascending order.
Type: Array of [InventoryRelatedResource](API_InventoryRelatedResource.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [TotalCount](#API_ListInventoryRelatedResources_ResponseSyntax) **   <a name="ACM-ListInventoryRelatedResources-response-TotalCount"></a>
How many related resources the certificate has in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes.
Type: Long

 ** [TotalCountRelation](#API_ListInventoryRelatedResources_ResponseSyntax) **   <a name="ACM-ListInventoryRelatedResources-response-TotalCountRelation"></a>
Whether `TotalCount` is exact or a lower bound.
Type: String
Valid Values: `EXACT | AT_LEAST`

 ** [NextToken](#API_ListInventoryRelatedResources_ResponseSyntax) **   <a name="ACM-ListInventoryRelatedResources-response-NextToken"></a>
Pass this value as `NextToken` to read the next page. Absent on the last page.
Type: String

## Errors
<a name="API_ListInventoryRelatedResources_Errors"></a>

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

 ** ValidationException **
The supplied input failed to satisfy constraints of an AWS service.
HTTP Status Code: 400

## See Also
<a name="API_ListInventoryRelatedResources_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/ListInventoryRelatedResources)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/ListInventoryRelatedResources)
