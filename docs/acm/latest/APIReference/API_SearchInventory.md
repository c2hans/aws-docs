---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_SearchInventory.html
---

# SearchInventory

Searches certificate inventory for organizations in AWS Certificate Manager (ACM) and returns one page of certificates, with the number that match. `Filter` combines typed predicates with `And`, `Or`, and `Not`. Omit it to search every certificate. Results are sorted by `NotAfter`, latest first, unless `SortBy` and `SortOrder` say otherwise. To get the next page, pass the `NextToken` from the response.

You must call this operation from the organization's management account or its delegated administrator account. Otherwise, the operation returns `AccessDeniedException`. Before the first [PutInventoryConfiguration](API_PutInventoryConfiguration.md) call, the management account gets `ResourceNotFoundException`, and a delegated administrator gets `AccessDeniedException`.

## Request Syntax
<a name="API_SearchInventory_RequestSyntax"></a>

```
{
   "Filter": { ... },
   "MaxResults": {{number}},
   "NextToken": "{{string}}",
   "SortBy": "{{string}}",
   "SortOrder": "{{string}}"
}
```

## Request Parameters
<a name="API_SearchInventory_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

**Note**
In the following list, the required parameters are described first.

 ** [Filter](#API_SearchInventory_RequestSyntax) **   <a name="ACM-SearchInventory-request-Filter"></a>
Which certificates to return. Omit it to return every certificate.
Type: [InventoryFilterStatement](API_InventoryFilterStatement.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [MaxResults](#API_SearchInventory_RequestSyntax) **   <a name="ACM-SearchInventory-request-MaxResults"></a>
The maximum number of certificates to return, 1 to 100. Defaults to 25.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_SearchInventory_RequestSyntax) **   <a name="ACM-SearchInventory-request-NextToken"></a>
The `NextToken` from the previous response, to read the next page. Use the same `Filter`, `SortBy`, and `SortOrder`. Otherwise, the operation returns `ValidationException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** [SortBy](#API_SearchInventory_RequestSyntax) **   <a name="ACM-SearchInventory-request-SortBy"></a>
The field to sort by. Defaults to `NOT_AFTER`.
Type: String
Valid Values: `NOT_AFTER | NOT_BEFORE | USAGE_COUNT | SUBJECT | HIGHEST_FINDING_SEVERITY`
Required: No

 ** [SortOrder](#API_SearchInventory_RequestSyntax) **   <a name="ACM-SearchInventory-request-SortOrder"></a>
The sort direction. Defaults to `DESCENDING`.
Type: String
Valid Values: `ASCENDING | DESCENDING`
Required: No

## Response Syntax
<a name="API_SearchInventory_ResponseSyntax"></a>

```
{
   "Certificates": [
      {
         "FindingCounts": {
            "Critical": number,
            "High": number,
            "Informational": number,
            "Low": number,
            "Medium": number
         },
         "HighestFindingSeverity": "string",
         "Identifier": "string",
         "Identity": {
            "HasAdditionalIdentifiers": boolean,
            "Identifiers": [ "string" ],
            "Subject": "string"
         },
         "MaterialType": "string",
         "RelatedResourceCount": number,
         "UsageCount": number,
         "Validity": {
            "NotAfter": number,
            "NotBefore": number
         },
         "X509Details": {
            "IssuanceType": "string",
            "Issuer": "string",
            "KeyAlgorithm": "string",
            "KeySizeBits": number,
            "NotAfter": number,
            "NotBefore": number,
            "SerialNumber": "string",
            "SignatureAlgorithm": "string",
            "SubjectAlternativeNames": [ "string" ]
         }
      }
   ],
   "NextToken": "string",
   "TotalCount": number,
   "TotalCountRelation": "string"
}
```

## Response Elements
<a name="API_SearchInventory_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Certificates](#API_SearchInventory_ResponseSyntax) **   <a name="ACM-SearchInventory-response-Certificates"></a>
The certificates on this page, in the requested order.
Type: Array of [InventoryCertificate](API_InventoryCertificate.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [TotalCount](#API_SearchInventory_ResponseSyntax) **   <a name="ACM-SearchInventory-response-TotalCount"></a>
How many certificates match the filter in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes.
Type: Long

 ** [TotalCountRelation](#API_SearchInventory_ResponseSyntax) **   <a name="ACM-SearchInventory-response-TotalCountRelation"></a>
Whether `TotalCount` is exact or a lower bound.
Type: String
Valid Values: `EXACT | AT_LEAST`

 ** [NextToken](#API_SearchInventory_ResponseSyntax) **   <a name="ACM-SearchInventory-response-NextToken"></a>
Pass this value as `NextToken` to read the next page. Absent on the last page.
Type: String

## Errors
<a name="API_SearchInventory_Errors"></a>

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
<a name="API_SearchInventory_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/SearchInventory)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/SearchInventory)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/SearchInventory)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/SearchInventory)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/SearchInventory)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/SearchInventory)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/SearchInventory)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/SearchInventory)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/SearchInventory)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/SearchInventory)
