---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AcceptInvitation.html
---

# AcceptInvitation

Accepts a pending invitation to connect your account to an environment. To use this operation, you must have permission to call `iam:CreateServiceLinkedRole`.

The invitation becomes ACTIVE when AWS Assurance can assume its service-linked role in your account. If AWS Assurance can't create or assume the role, the request fails and the invitation stays PENDING.

## Request Parameters
<a name="API_AcceptInvitation_RequestParameters"></a>

 ** environmentArn **
The ARN of the environment that sent the invitation. At most one active or pending invitation exists for a given account and environment at a time.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

## Response Elements
<a name="API_AcceptInvitation_ResponseElements"></a>

The following element is returned by the service.

 ** status **
The lifecycle state of the invitation. ACTIVE when the connection is live.
Type: String
Valid Values: `PENDING | ACTIVE | REJECTED | REVOKED | EXPIRED`

## Errors
<a name="API_AcceptInvitation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.
HTTP Status Code: 403

 ** ConflictException **
A conflict occurred (for example, resource already exists).
HTTP Status Code: 409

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
<a name="API_AcceptInvitation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/AcceptInvitation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AcceptInvitation)
