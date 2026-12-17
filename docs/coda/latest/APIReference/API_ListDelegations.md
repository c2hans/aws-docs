---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_ListDelegations.html
---

# ListDelegations

Lists the delegations that you offered (`OUTGOING`) or that target your account (`INCOMING`).

## Request Syntax
<a name="API_ListDelegations_RequestSyntax"></a>

```
{
   "Direction": "{{string}}",
   "MaxResults": {{number}},
   "NextToken": "{{string}}",
   "RenewalStatus": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "Status": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "TargetAccountId": [
      {
         "Comparison": "{{string}}",
         "Value": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_ListDelegations_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Direction](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-Direction"></a>
The direction of the listing. `OUTGOING` lists delegations that you offered. `INCOMING` lists delegations whose `TargetAccountId` is your account; member accounts of a targeted organization do not see the delegation. If you do not specify this parameter, the default is `OUTGOING`.
Type: String
Valid Values: `INCOMING | OUTGOING`
Required: No

 ** [MaxResults](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-MaxResults"></a>
The maximum number of results to return per page. If you do not specify this parameter, the default is 50. A page can contain fewer results, or none, when more are available.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** [NextToken](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-NextToken"></a>
The pagination token returned by a previous request. Use it with the same request parameters. If the token is expired or not valid, the request fails.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** [RenewalStatus](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-RenewalStatus"></a>
A filter that returns only delegations with the specified renewal status. You can combine this filter with `Status`, which remains `ACCEPTED` throughout a renewal. This filter accepts the `EQUALS` comparison.
Type: Array of [RenewalStatusFilter](API_RenewalStatusFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [Status](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-Status"></a>
A filter that returns only delegations with the specified status. This filter accepts the `EQUALS` comparison.
Type: Array of [DelegationStatusFilter](API_DelegationStatusFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [TargetAccountId](#API_ListDelegations_RequestSyntax) **   <a name="CODA-ListDelegations-request-TargetAccountId"></a>
A filter that returns only delegations that target the specified AWS account. For a delegation that targets an organization or organizational units (OUs), this is the organization's management account, not a member account. If `Direction` is `INCOMING`, the request fails. This filter accepts the `EQUALS` comparison.
Type: Array of [StringFilter](API_StringFilter.md) objects
Array Members: Fixed number of 1 item.
Required: No

## Response Syntax
<a name="API_ListDelegations_ResponseSyntax"></a>

```
{
   "Delegations": [
      {
         "AcceptedAt": number,
         "CreatedAt": number,
         "DelegationArn": "string",
         "Description": "string",
         "ExpiresAt": number,
         "PackageArn": "string",
         "RenewalStatus": "string",
         "RevokedAt": number,
         "Status": "string",
         "StatusReason": "string",
         "Tags": {
            "string" : "string"
         },
         "TargetAccountId": "string",
         "TargetName": "string",
         "UpdatedAt": number
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListDelegations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Delegations](#API_ListDelegations_ResponseSyntax) **   <a name="CODA-ListDelegations-response-Delegations"></a>
A list of delegations.
Type: Array of [DelegationSummary](API_DelegationSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [NextToken](#API_ListDelegations_ResponseSyntax) **   <a name="CODA-ListDelegations-response-NextToken"></a>
The pagination token to pass to the next request. This member is present only when more results are available.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListDelegations_Errors"></a>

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
<a name="API_ListDelegations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/ListDelegations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/ListDelegations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/ListDelegations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/ListDelegations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/ListDelegations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/ListDelegations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/ListDelegations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/ListDelegations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/ListDelegations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/ListDelegations)
