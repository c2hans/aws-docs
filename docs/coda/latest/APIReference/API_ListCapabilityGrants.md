---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_ListCapabilityGrants.html
---

# ListCapabilityGrants

Lists your capability grants. The target account of a delegation can list that delegation's grants; see `CapabilityArn`.

## Request Syntax
<a name="API_ListCapabilityGrants_RequestSyntax"></a>

```
{
   "AccessGroupArn": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "CapabilityArn": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "DelegationArn": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "LinkedAccountArn": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "MaxResults": {{number}},
   "NextToken": "{{string}}",
   "Status": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "Type": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_ListCapabilityGrants_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [AccessGroupArn](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-AccessGroupArn"></a>
A filter that returns only grants associated with the specified access group. This filter accepts the `EQUALS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [CapabilityArn](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-CapabilityArn"></a>
A filter on the capability of the grants. If you own the grants, only grants for the specified capability are returned. If you are the delegation's target account, you must specify this filter with `DelegationArn`, the capability must be in the delegation, and the grants of all of the delegation's capabilities are returned. This filter accepts the `EQUALS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [DelegationArn](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-DelegationArn"></a>
A filter that returns only grants produced by the specified delegation. This filter accepts the `EQUALS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [LinkedAccountArn](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-LinkedAccountArn"></a>
A filter that returns only grants for the specified linked account. This filter accepts the `EQUALS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [MaxResults](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-MaxResults"></a>
The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-NextToken"></a>
The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** [Status](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-Status"></a>
A filter that returns only grants with the specified status. This filter accepts the `EQUALS` comparison.
Type: Array of [GrantStatusFilter](API_GrantStatusFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [Type](#API_ListCapabilityGrants_RequestSyntax) **   <a name="CODA-ListCapabilityGrants-request-Type"></a>
A filter that returns only grants of the specified type. This filter accepts the `EQUALS` comparison.
Type: Array of [GrantTypeFilter](API_GrantTypeFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

## Response Syntax
<a name="API_ListCapabilityGrants_ResponseSyntax"></a>

```
{
   "CapabilityGrants": [
      {
         "CapabilityArn": "string",
         "CapabilityGrantArn": "string",
         "CreatedAt": number,
         "DelegationArn": "string",
         "LinkedAccountArn": "string",
         "Status": "string",
         "Type": "string",
         "UpdatedAt": number
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListCapabilityGrants_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CapabilityGrants](#API_ListCapabilityGrants_ResponseSyntax) **   <a name="CODA-ListCapabilityGrants-response-CapabilityGrants"></a>
A list of capability grants.
Type: Array of [CapabilityGrantSummary](API_CapabilityGrantSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [NextToken](#API_ListCapabilityGrants_ResponseSyntax) **   <a name="CODA-ListCapabilityGrants-response-NextToken"></a>
The pagination token to pass to the next request. This member is present only when more results are available.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListCapabilityGrants_Errors"></a>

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
<a name="API_ListCapabilityGrants_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/ListCapabilityGrants)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/ListCapabilityGrants)
