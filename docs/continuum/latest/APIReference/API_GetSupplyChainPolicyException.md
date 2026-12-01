---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetSupplyChainPolicyException.html
---

# GetSupplyChainPolicyException

Returns one policy exception owned by the calling account, with its status computed from expiresAt. The path identifier is the opaque ID returned by CreateSupplyChainPolicyException.

## Request Syntax
<a name="API_GetSupplyChainPolicyException_RequestSyntax"></a>

```
GET /supplychain/policy-exceptions/{{id}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetSupplyChainPolicyException_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_GetSupplyChainPolicyException_RequestSyntax) **   <a name="continuum-GetSupplyChainPolicyException-request-uri-id"></a>
The ID of the policy exception.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_GetSupplyChainPolicyException_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetSupplyChainPolicyException_ResponseSyntax"></a>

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
   "tags": {
      "string" : "string"
   },
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_GetSupplyChainPolicyException_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-arn"></a>
The ARN of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}`

 ** [createdAt](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-createdAt"></a>
The time the policy exception was created.
Type: Timestamp

 ** [exception](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-exception"></a>
The definition of the policy exception.
Type: [SupplyChainPolicyException](API_SupplyChainPolicyException.md) object

 ** [id](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-id"></a>
The ID of the policy exception.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [status](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-status"></a>
Computed from expiresAt at read time.
Type: String
Valid Values: `ACTIVE | EXPIRED`

 ** [tags](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-tags"></a>
The tags on the policy exception.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [updatedAt](#API_GetSupplyChainPolicyException_ResponseSyntax) **   <a name="continuum-GetSupplyChainPolicyException-response-updatedAt"></a>
The time the policy exception was last updated.
Type: Timestamp

## Errors
<a name="API_GetSupplyChainPolicyException_Errors"></a>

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
<a name="API_GetSupplyChainPolicyException_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/GetSupplyChainPolicyException)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GetSupplyChainPolicyException)
