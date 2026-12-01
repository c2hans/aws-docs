---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_CreateEnvironmentConnection.html
---

# CreateEnvironmentConnection

Creates a connection between a governance environment and an evidence source. Specify the source in `providerConfig`.

If you call this operation again for a source that is already connected, AWS Assurance returns the current status of the connection and doesn't create a second one.

## Request Parameters
<a name="API_CreateEnvironmentConnection_RequestParameters"></a>

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** providerConfig **
The evidence source to connect. Set exactly one member.
Type: [ConnectionProviderConfig](API_ConnectionProviderConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## Response Elements
<a name="API_CreateEnvironmentConnection_ResponseElements"></a>

The following elements are returned by the service.

 ** authorizationUrl **
The URL to open in a browser to approve access at GitHub or Microsoft. The response includes this URL only for a `github` or `sharepoint` connection with a status of `PENDING`. The connection becomes `ACTIVE` after you approve access.
The response includes this URL only once. If you lose it, call `CreateEnvironmentConnection` again.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.

 ** status **
The status of the connection. To get the other attributes of the connection, call `ListEnvironmentConnections`.
Type: String
Valid Values: `ACTIVE | PENDING`

## Errors
<a name="API_CreateEnvironmentConnection_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.
HTTP Status Code: 403

 ** InternalServerException **
An internal server error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was throttled.
HTTP Status Code: 429

 ** ValidationException **
The request failed validation.
HTTP Status Code: 400

## See Also
<a name="API_CreateEnvironmentConnection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/CreateEnvironmentConnection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/CreateEnvironmentConnection)
