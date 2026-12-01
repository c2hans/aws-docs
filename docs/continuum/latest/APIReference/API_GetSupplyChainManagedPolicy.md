---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetSupplyChainManagedPolicy.html
---

# GetSupplyChainManagedPolicy

Returns one read-only policy created and managed by an AWS service, such as the malicious-package baseline. You can read a service-managed policy and create policy exceptions for it, but you can't change or delete it.

## Request Syntax
<a name="API_GetSupplyChainManagedPolicy_RequestSyntax"></a>

```
GET /supplychain/managed-policies/{{id}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetSupplyChainManagedPolicy_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_GetSupplyChainManagedPolicy_RequestSyntax) **   <a name="continuum-GetSupplyChainManagedPolicy-request-uri-id"></a>
The ID of the service-managed policy. ListSupplyChainPolicies returns the IDs.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_GetSupplyChainManagedPolicy_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetSupplyChainManagedPolicy_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string",
   "id": "string",
   "managedBy": "string",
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
   }
}
```

## Response Elements
<a name="API_GetSupplyChainManagedPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_GetSupplyChainManagedPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainManagedPolicy-response-arn"></a>
The ARN of the service-managed policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}`

 ** [id](#API_GetSupplyChainManagedPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainManagedPolicy-response-id"></a>
The ID of the service-managed policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [managedBy](#API_GetSupplyChainManagedPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainManagedPolicy-response-managedBy"></a>
The AWS service that manages the policy, as a service principal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9-]+(\.[a-z0-9-]+)*\.amazonaws\.com`

 ** [policy](#API_GetSupplyChainManagedPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainManagedPolicy-response-policy"></a>
The name, description, and rules of the policy.
Type: [SupplyChainPolicy](API_SupplyChainPolicy.md) object

## Errors
<a name="API_GetSupplyChainManagedPolicy_Errors"></a>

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
<a name="API_GetSupplyChainManagedPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/GetSupplyChainManagedPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GetSupplyChainManagedPolicy)
