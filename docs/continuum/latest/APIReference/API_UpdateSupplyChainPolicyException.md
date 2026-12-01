---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_UpdateSupplyChainPolicyException.html
---

# UpdateSupplyChainPolicyException

Replaces the mutable fields of an active policy exception: the rules it suppresses, the package it applies to, the justification, and the expiry time. The name and the referenced policy can't be changed, and an expired exception can't be updated. The exception's ID, ARN, and tags don't change.

## Request Syntax
<a name="API_UpdateSupplyChainPolicyException_RequestSyntax"></a>

```
PATCH /supplychain/policy-exceptions/{{id}} HTTP/1.1
Content-type: application/json

{
   "exception": {
      "expiresAt": "{{string}}",
      "justification": "{{string}}",
      "name": "{{string}}",
      "package": {
         "ecosystem": "{{string}}",
         "name": "{{string}}",
         "version": "{{string}}",
         "versionRange": "{{string}}"
      },
      "policyArn": "{{string}}",
      "ruleIds": [ "{{string}}" ]
   }
}
```

## URI Request Parameters
<a name="API_UpdateSupplyChainPolicyException_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_UpdateSupplyChainPolicyException_RequestSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-request-uri-id"></a>
The ID of the policy exception to update.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_UpdateSupplyChainPolicyException_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [exception](#API_UpdateSupplyChainPolicyException_RequestSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-request-exception"></a>
The updated policy exception. The name and policyArn must match the existing exception.
Type: [SupplyChainPolicyException](API_SupplyChainPolicyException.md) object
Required: Yes

## Response Syntax
<a name="API_UpdateSupplyChainPolicyException_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string",
   "createdAt": "string",
   "exception": {
      "expiresAt": "string",
      "justification": "string",
      "name": "string",
      "package": {
         "ecosystem": "string",
         "name": "string",
         "version": "string",
         "versionRange": "string"
      },
      "policyArn": "string",
      "ruleIds": [ "string" ]
   },
   "id": "string",
   "status": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_UpdateSupplyChainPolicyException_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-arn"></a>
The ARN of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}`

 ** [createdAt](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-createdAt"></a>
The time the policy exception was created.
Type: Timestamp

 ** [exception](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-exception"></a>
The policy exception as stored after the update.
Type: [SupplyChainPolicyException](API_SupplyChainPolicyException.md) object

 ** [id](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-id"></a>
The ID of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [status](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-status"></a>
Computed from expiresAt at read time.
Type: String
Valid Values: `ACTIVE | EXPIRED`

 ** [updatedAt](#API_UpdateSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-UpdateSupplyChainPolicyException-response-updatedAt"></a>
The time of this update.
Type: Timestamp

## Errors
<a name="API_UpdateSupplyChainPolicyException_Errors"></a>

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
<a name="API_UpdateSupplyChainPolicyException_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/UpdateSupplyChainPolicyException)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/UpdateSupplyChainPolicyException)
