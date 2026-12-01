---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetPackageDecision.html
---

# GetPackageDecision

Returns one package decision owned by the calling account. Never re-evaluates. Use ListDecisionEvidence to read the evidence recorded for the decision.

## Request Syntax
<a name="API_GetPackageDecision_RequestSyntax"></a>

```
GET /supplychain/package-decisions/{{decisionId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetPackageDecision_RequestParameters"></a>

The request uses the following URI parameters.

 ** [decisionId](#API_GetPackageDecision_RequestSyntax) **   <a name="continuum-GetPackageDecision-request-uri-decisionId"></a>
The ID of the decision, as returned by CreatePackageDecision.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_GetPackageDecision_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetPackageDecision_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "canonicalPurl": "string",
   "completedAt": "string",
   "decisionId": "string",
   "enforcementAction": "string",
   "enforcementMode": "string",
   "evaluatedAction": "string",
   "evaluatedAt": "string",
   "reason": "string"
}
```

## Response Elements
<a name="API_GetPackageDecision_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [canonicalPurl](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-canonicalPurl"></a>
The package URL (purl) that was evaluated, as accepted by the service.
Type: String
Length Constraints: Minimum length of 7. Maximum length of 4096.
Pattern: `pkg:[a-z][a-z0-9-\.]+/.*`

 ** [completedAt](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-completedAt"></a>
The time the decision was recorded.
Type: Timestamp

 ** [decisionId](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-decisionId"></a>
The ID of the decision.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [enforcementAction](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-enforcementAction"></a>
The action the caller was told to take. It differs from evaluatedAction only when enforcementMode is AUDIT.
Type: String
Valid Values: `ALLOW | DENY`

 ** [enforcementMode](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-enforcementMode"></a>
The strongest enforcement mode among matches that a policy exception didn't suppress: ENFORCE for the malicious-package baseline or an enforced rule, AUDIT for an audit-mode rule. NONE when there is no such match, including when policy exceptions suppressed every match.
Type: String
Valid Values: `NONE | AUDIT | ENFORCE`

 ** [evaluatedAction](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-evaluatedAction"></a>
The result of policy evaluation: DENY when the malicious-package baseline or a deny rule matched and no policy exception suppressed it, otherwise ALLOW.
Type: String
Valid Values: `ALLOW | DENY`

 ** [evaluatedAt](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-evaluatedAt"></a>
The time the package was evaluated. Policy exceptions are applied based on this time.
Type: Timestamp

 ** [reason](#API_GetPackageDecision_ResponseSyntax) **   <a name="continuum-GetPackageDecision-response-reason"></a>
Why the decision was made.
Type: String
Valid Values: `NO_DENY_MATCH | MALICIOUS_PACKAGE | POLICY_RULE_MATCHED`

## Errors
<a name="API_GetPackageDecision_Errors"></a>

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
<a name="API_GetPackageDecision_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/GetPackageDecision)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GetPackageDecision)
