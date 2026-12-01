---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListDecisionEvidence.html
---

# ListDecisionEvidence

Returns the immutable evidence recorded for one decision: which baseline, rules, and policy exceptions applied to the package. Never re-evaluates.

## Request Syntax
<a name="API_ListDecisionEvidence_RequestSyntax"></a>

```
GET /supplychain/package-decisions/{{decisionId}}/evidence?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListDecisionEvidence_RequestParameters"></a>

The request uses the following URI parameters.

 ** [decisionId](#API_ListDecisionEvidence_RequestSyntax) **   <a name="continuum-ListDecisionEvidence-request-uri-decisionId"></a>
The ID of the decision, as returned by CreatePackageDecision.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** [maxResults](#API_ListDecisionEvidence_RequestSyntax) **   <a name="continuum-ListDecisionEvidence-request-uri-maxResults"></a>
The maximum number of evidence items to return, from 1 to 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListDecisionEvidence_RequestSyntax) **   <a name="continuum-ListDecisionEvidence-request-uri-nextToken"></a>
The token returned by a previous call, to get the next page of evidence.
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Request Body
<a name="API_ListDecisionEvidence_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListDecisionEvidence_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "evidence": [
      { ... }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListDecisionEvidence_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [evidence](#API_ListDecisionEvidence_ResponseSyntax) **   <a name="continuum-ListDecisionEvidence-response-evidence"></a>
The evidence recorded for the decision.
Type: Array of [DecisionEvidence](API_DecisionEvidence.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [nextToken](#API_ListDecisionEvidence_ResponseSyntax) **   <a name="continuum-ListDecisionEvidence-response-nextToken"></a>
The token to pass in the next call to get the next page of evidence. Absent when there is no more evidence.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListDecisionEvidence_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred on the server. Try the request again.
 ** message **
Error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource you requested doesn't exist. Check the identifier and try again.
 ** message **
Error description.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Description of the throttling error.
HTTP Status Code: 429

 ** ValidationException **
The request isn't valid. Check the request parameters and try again.
 ** fieldList **
The fields that failed validation, if the failure is about specific fields.
 ** message **
Error description.
HTTP Status Code: 400

## See Also
<a name="API_ListDecisionEvidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/ListDecisionEvidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ListDecisionEvidence)
