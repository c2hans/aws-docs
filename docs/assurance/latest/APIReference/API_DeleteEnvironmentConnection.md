---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_DeleteEnvironmentConnection.html
---

# DeleteEnvironmentConnection

Deletes a connection from a governance environment. Specify the connection in `providerConfig`. Deleting a connection doesn't delete any evidence.

If the connection doesn't exist, the operation succeeds without returning an error.

## Request Parameters
<a name="API_DeleteEnvironmentConnection_RequestParameters"></a>

 ** connectionId **
The ID of the GitHub or SharePoint connection to delete, as returned by `ListEnvironmentConnections`. An Amazon S3 connection has no ID. To delete one, use `providerConfig`.
Specify either `connectionId` or `providerConfig`, but not both.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: No

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** providerConfig **
The connection to delete, identified by the source that it connects to.
Type: [ConnectionProviderKey](API_ConnectionProviderKey.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## Errors
<a name="API_DeleteEnvironmentConnection_Errors"></a>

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
<a name="API_DeleteEnvironmentConnection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/DeleteEnvironmentConnection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/DeleteEnvironmentConnection)
