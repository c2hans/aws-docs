---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_RejectDelegationRenewal.html
---

# RejectDelegationRenewal

Rejects a pending renewal. The delegation keeps its current `ExpiresAt` value. Only the customer that the delegation targets can call this operation, and only while the delegation is `ACCEPTED` and has a pending renewal. Otherwise, the operation fails with `ConflictException`.

## Request Syntax
<a name="API_RejectDelegationRenewal_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "DelegationArn": "{{string}}",
   "StatusReason": "{{string}}"
}
```

## Request Parameters
<a name="API_RejectDelegationRenewal_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [ClientToken](#API_RejectDelegationRenewal_RequestSyntax) **   <a name="CODA-RejectDelegationRenewal-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [DelegationArn](#API_RejectDelegationRenewal_RequestSyntax) **   <a name="CODA-RejectDelegationRenewal-request-DelegationArn"></a>
The ARN of the delegation whose pending renewal to reject.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** [StatusReason](#API_RejectDelegationRenewal_RequestSyntax) **   <a name="CODA-RejectDelegationRenewal-request-StatusReason"></a>
The reason for rejecting the renewal.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

## Response Syntax
<a name="API_RejectDelegationRenewal_ResponseSyntax"></a>

```
{
   "Delegation": {
      "AcceptanceAcknowledgments": [ "string" ],
      "AcceptedAt": number,
      "CreatedAt": number,
      "DelegationArn": "string",
      "Description": "string",
      "ExpiresAt": number,
      "PackageArn": "string",
      "RenewalStatus": "string",
      "RevokedAt": number,
      "Status": "string",
      "StatusReason": "string",
      "Target": { ... },
      "TargetAccountId": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_RejectDelegationRenewal_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Delegation](#API_RejectDelegationRenewal_ResponseSyntax) **   <a name="CODA-RejectDelegationRenewal-response-Delegation"></a>
The updated delegation.
Type: [DelegationTransition](API_DelegationTransition.md) object

## Errors
<a name="API_RejectDelegationRenewal_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ConflictException **
The request was rejected because it conflicts with the current state of the resource.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that is in conflict. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that is in conflict. This member is present only when the error identifies a resource.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The request was rejected because it referenced a resource that does not exist.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that was not found. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that was not found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was rejected because of throttling.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ValidationException **
The request was rejected because the input is not valid.
 ** Message **
The error description.
HTTP Status Code: 400

## See Also
<a name="API_RejectDelegationRenewal_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/RejectDelegationRenewal)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/RejectDelegationRenewal)
