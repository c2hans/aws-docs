---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_UpdateSupplyChainPolicy.html
---

# UpdateSupplyChainPolicy

Updates an existing policy. You can change the description, add rules, and change rules that have no active policy exception. The name can't be changed, existing rules can't be removed, and rules with an active policy exception can't be changed until the exception expires or is deleted. The policy's ID, ARN, and tags don't change.

## Request Syntax
<a name="API_UpdateSupplyChainPolicy_RequestSyntax"></a>

```
PATCH /supplychain/policies/{{id}} HTTP/1.1
Content-type: application/json

{
   "policy": {
      "description": "{{string}}",
      "name": "{{string}}",
      "rules": [
         {
            "denyWhen": {
               "allOf": [
                  {
                     "operator": "{{string}}",
                     "signal": "{{string}}",
                     "value": { ... }
                  }
               ]
            },
            "enforcementMode": "{{string}}",
            "ruleId": "{{string}}"
         }
      ]
   }
}
```

## URI Request Parameters
<a name="API_UpdateSupplyChainPolicy_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_UpdateSupplyChainPolicy_RequestSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-request-uri-id"></a>
The ID of the policy to update.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_UpdateSupplyChainPolicy_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [policy](#API_UpdateSupplyChainPolicy_RequestSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-request-policy"></a>
The updated policy. The name must match the existing name, and the rules must include every existing rule ID.
Type: [SupplyChainPolicy](API_SupplyChainPolicy.md) object
Required: Yes

## Response Syntax
<a name="API_UpdateSupplyChainPolicy_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string",
   "createdAt": "string",
   "id": "string",
   "policy": {
      "description": "string",
      "name": "string",
      "rules": [
         {
            "denyWhen": {
               "allOf": [
                  {
                     "operator": "string",
                     "signal": "string",
                     "value": { ... }
                  }
               ]
            },
            "enforcementMode": "string",
            "ruleId": "string"
         }
      ]
   },
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_UpdateSupplyChainPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_UpdateSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-response-arn"></a>
The ARN of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}`

 ** [createdAt](#API_UpdateSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-response-createdAt"></a>
The time the policy was created.
Type: Timestamp

 ** [id](#API_UpdateSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-response-id"></a>
The ID of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [policy](#API_UpdateSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-response-policy"></a>
The policy as stored after the update.
Type: [SupplyChainPolicy](API_SupplyChainPolicy.md) object

 ** [updatedAt](#API_UpdateSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicy-response-updatedAt"></a>
The time of this update.
Type: Timestamp

## Errors
<a name="API_UpdateSupplyChainPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Check the state of the resource and try again.
 ** message **
Error description.
HTTP Status Code: 409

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
<a name="API_UpdateSupplyChainPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/UpdateSupplyChainPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/UpdateSupplyChainPolicy)
