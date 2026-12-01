---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_DeleteSupplyChainPolicyException.html
---

# DeleteSupplyChainPolicyException

Deletes a policy exception. Subsequent decisions no longer consider this exception.

## Request Syntax
<a name="API_DeleteSupplyChainPolicyException_RequestSyntax"></a>

```
DELETE /supplychain/policy-exceptions/{{id}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteSupplyChainPolicyException_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_DeleteSupplyChainPolicyException_RequestSyntax) **   <a name="continuum-DeleteSupplyChainPolicyException-request-uri-id"></a>
The ID of the policy exception to delete.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_DeleteSupplyChainPolicyException_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteSupplyChainPolicyException_ResponseSyntax"></a>

```
HTTP/1.1 204
```

## Response Elements
<a name="API_DeleteSupplyChainPolicyException_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 204 response with an empty HTTP body.

## Errors
<a name="API_DeleteSupplyChainPolicyException_Errors"></a>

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
<a name="API_DeleteSupplyChainPolicyException_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/DeleteSupplyChainPolicyException)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/DeleteSupplyChainPolicyException)
