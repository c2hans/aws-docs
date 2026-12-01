---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CreateNetworkConnector.html
---

# CreateNetworkConnector

Creates a network connector that provides an Amplify Gen 3 app with access to a virtual private cloud (VPC).

## Request Syntax
<a name="API_CreateNetworkConnector_RequestSyntax"></a>

```
POST /network-connectors HTTP/1.1
Content-type: application/json

{
   "NetworkConnectorName": "{{string}}",
   "NetworkConnectorRoleArn": "{{string}}",
   "SecurityGroupIds": [ "{{string}}" ],
   "SubnetIds": [ "{{string}}" ],
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateNetworkConnector_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateNetworkConnector_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [NetworkConnectorName](#API_CreateNetworkConnector_RequestSyntax) **   <a name="amplifygen3-CreateNetworkConnector-request-NetworkConnectorName"></a>
The name of the network connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

 ** [NetworkConnectorRoleArn](#API_CreateNetworkConnector_RequestSyntax) **   <a name="amplifygen3-CreateNetworkConnector-request-NetworkConnectorRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role for the network connector.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+`
Required: Yes

 ** [SecurityGroupIds](#API_CreateNetworkConnector_RequestSyntax) **   <a name="amplifygen3-CreateNetworkConnector-request-SecurityGroupIds"></a>
The IDs of the security groups for the network connector.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Length Constraints: Minimum length of 11. Maximum length of 20.
Pattern: `sg-[a-z0-9]+`
Required: Yes

 ** [SubnetIds](#API_CreateNetworkConnector_RequestSyntax) **   <a name="amplifygen3-CreateNetworkConnector-request-SubnetIds"></a>
The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 16 items.
Length Constraints: Minimum length of 15. Maximum length of 24.
Pattern: `subnet-[a-z0-9]+`
Required: Yes

 ** [Tags](#API_CreateNetworkConnector_RequestSyntax) **   <a name="amplifygen3-CreateNetworkConnector-request-Tags"></a>
The tags to apply to the resource.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]*`
Required: No

## Response Syntax
<a name="API_CreateNetworkConnector_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Status": "string"
}
```

## Response Elements
<a name="API_CreateNetworkConnector_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Status](#API_CreateNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-CreateNetworkConnector-response-Status"></a>
The status of the network connector.
Type: String
Valid Values: `CREATING | ACTIVE | CREATE_FAILED | UPDATING | UPDATE_FAILED | DELETING | DELETE_FAILED`

## Errors
<a name="API_CreateNetworkConnector_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 409

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ServiceQuotaExceededException **
The request would exceed a service quota for your account.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that was exceeded.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied because the request rate exceeds the allowed limit.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that caused the throttling.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters or is otherwise malformed.
 ** message **
A message that describes the error.
HTTP Status Code: 400

## See Also
<a name="API_CreateNetworkConnector_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/CreateNetworkConnector)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CreateNetworkConnector)
