---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetNetworkConnector.html
---

# GetNetworkConnector

Retrieves a network connector.

## Request Syntax
<a name="API_GetNetworkConnector_RequestSyntax"></a>

```
GET /network-connectors/{{NetworkConnectorName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetNetworkConnector_RequestParameters"></a>

The request uses the following URI parameters.

 ** [NetworkConnectorName](#API_GetNetworkConnector_RequestSyntax) **   <a name="amplifygen3-GetNetworkConnector-request-uri-NetworkConnectorName"></a>
The name of the network connector.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

## Request Body
<a name="API_GetNetworkConnector_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetNetworkConnector_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "CreatedAt": number,
   "NetworkConnectorArn": "string",
   "NetworkConnectorName": "string",
   "NetworkConnectorRoleArn": "string",
   "SecurityGroupIds": [ "string" ],
   "Status": "string",
   "StatusReason": "string",
   "SubnetIds": [ "string" ],
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetNetworkConnector_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CreatedAt](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-CreatedAt"></a>
The time at which the network connector was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [NetworkConnectorArn](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-NetworkConnectorArn"></a>
The Amazon Resource Name (ARN) of the network connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`

 ** [NetworkConnectorName](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-NetworkConnectorName"></a>
The name of the network connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`

 ** [NetworkConnectorRoleArn](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-NetworkConnectorRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role for the network connector.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+`

 ** [SecurityGroupIds](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-SecurityGroupIds"></a>
The IDs of the security groups.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Length Constraints: Minimum length of 11. Maximum length of 20.
Pattern: `sg-[a-z0-9]+`

 ** [Status](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-Status"></a>
The status of the network connector.
Type: String
Valid Values: `CREATING | ACTIVE | CREATE_FAILED | UPDATING | UPDATE_FAILED | DELETING | DELETE_FAILED`

 ** [StatusReason](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-StatusReason"></a>
The reason for the status.
Type: String

 ** [SubnetIds](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-SubnetIds"></a>
The IDs of the subnets.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 16 items.
Length Constraints: Minimum length of 15. Maximum length of 24.
Pattern: `subnet-[a-z0-9]+`

 ** [UpdatedAt](#API_GetNetworkConnector_ResponseSyntax) **   <a name="amplifygen3-GetNetworkConnector-response-UpdatedAt"></a>
The time at which the network connector was last updated. The value is in ISO-8601 format.
Type: Timestamp

## Errors
<a name="API_GetNetworkConnector_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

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
<a name="API_GetNetworkConnector_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetNetworkConnector)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetNetworkConnector)
