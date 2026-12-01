---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetSupplyChainPolicy.html
---

# GetSupplyChainPolicy

Returns one policy owned by the calling account. The path identifier is the opaque ID returned by CreateSupplyChainPolicy.

## Request Syntax
<a name="API_GetSupplyChainPolicy_RequestSyntax"></a>

```
GET /supplychain/policies/{{id}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetSupplyChainPolicy_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_GetSupplyChainPolicy_RequestSyntax) **   <a name="continuum-GetSupplyChainPolicy-request-uri-id"></a>
The ID of the policy.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_GetSupplyChainPolicy_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetSupplyChainPolicy_ResponseSyntax"></a>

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
   "tags": {
      "string" : "string"
   },
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_GetSupplyChainPolicy_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-arn"></a>
The ARN of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}`

 ** [createdAt](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-createdAt"></a>
The time the policy was created.
Type: Timestamp

 ** [id](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-id"></a>
The ID of the policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [policy](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-policy"></a>
The name, description, and rules of the policy.
Type: [SupplyChainPolicy](API_SupplyChainPolicy.md) object

 ** [tags](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-tags"></a>
The tags on the policy.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [updatedAt](#API_GetSupplyChainPolicy_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicy-response-updatedAt"></a>
The time the policy was last updated.
Type: Timestamp

## Errors
<a name="API_GetSupplyChainPolicy_Errors"></a>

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
<a name="API_GetSupplyChainPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/GetSupplyChainPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GetSupplyChainPolicy)
