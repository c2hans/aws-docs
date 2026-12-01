---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GetInvitation.html
---

# GetInvitation

Retrieves a single invitation, identified by `environmentArn` and `inviteeAccountId`. You can call this operation from the account that owns the environment or from the invited account.

## Request Parameters
<a name="API_GetInvitation_RequestParameters"></a>

 ** environmentArn **
The ARN of the environment the invitation is for.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** inviteeAccountId **
The AWS account ID of the invited account. Supply this value when you are the environment owner reading a specific invitee's invitation. Omit it when you are the invited account reading your own invitation for the environment.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

## Response Elements
<a name="API_GetInvitation_ResponseElements"></a>

The following elements are returned by the service.

 ** createdAt **
The time when you created the invitation. If you called `CreateInvitation` again after the invitation was rejected, revoked, or expired, this is the time of your most recent call.
Type: Timestamp

 ** environmentArn **
The ARN of the environment that extended the invitation to you. Use this value to identify the environment or owner account inviting you.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`

 ** expiresAt **
The time when the invitation expires if not accepted.
Type: Timestamp

 ** inviteeAccountId **
The ID of the invited AWS account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`

 ** roleArn **
The ARN of the role that AWS Assurance assumes in the invitee account. Present only when status is ACTIVE.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `arn:aws[a-zA-Z-]*:iam::[0-9]{12}:role/.+`

 ** status **
The current lifecycle state of the invitation.
Type: String
Valid Values: `PENDING | ACTIVE | REJECTED | REVOKED | EXPIRED`

 ** updatedAt **
The time when the invitation last changed state (accept, reject, or revoke).
Type: Timestamp

## Errors
<a name="API_GetInvitation_Errors"></a>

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
<a name="API_GetInvitation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/GetInvitation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GetInvitation)
