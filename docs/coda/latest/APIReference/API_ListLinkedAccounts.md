---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_ListLinkedAccounts.html
---

# ListLinkedAccounts

Lists your linked accounts, which are the accounts that you have capability grants for.

## Request Syntax
<a name="API_ListLinkedAccounts_RequestSyntax"></a>

```
{
   "DisplayName": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "MaxResults": {{number}},
   "NextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_ListLinkedAccounts_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [DisplayName](#API_ListLinkedAccounts_RequestSyntax) **   <a name="CODA-ListLinkedAccounts-request-DisplayName"></a>
A filter that returns only linked accounts whose display name contains the specified value (case-sensitive). The value can have up to 256 characters. This filter accepts the `CONTAINS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [MaxResults](#API_ListLinkedAccounts_RequestSyntax) **   <a name="CODA-ListLinkedAccounts-request-MaxResults"></a>
The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_ListLinkedAccounts_RequestSyntax) **   <a name="CODA-ListLinkedAccounts-request-NextToken"></a>
The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## Response Syntax
<a name="API_ListLinkedAccounts_ResponseSyntax"></a>

```
{
   "LinkedAccounts": [
      {
         "CreatedAt": number,
         "DisplayName": "string",
         "LinkedAccountArn": "string",
         "UpdatedAt": number
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListLinkedAccounts_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [LinkedAccounts](#API_ListLinkedAccounts_ResponseSyntax) **   <a name="CODA-ListLinkedAccounts-response-LinkedAccounts"></a>
A list of linked accounts.
Type: Array of [LinkedAccountSummary](API_LinkedAccountSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [NextToken](#API_ListLinkedAccounts_ResponseSyntax) **   <a name="CODA-ListLinkedAccounts-response-NextToken"></a>
The pagination token to pass to the next request. This member is present only when more results are available.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListLinkedAccounts_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ThrottlingException **
The request was rejected because of throttling.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ValidationException **
The request was rejected because the input is not valid.
 ** Message **
The error description.
HTTP Status Code: 400

## See Also
<a name="API_ListLinkedAccounts_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/ListLinkedAccounts)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/ListLinkedAccounts)
