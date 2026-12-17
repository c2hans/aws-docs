---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_UpdateLinkedAccount.html
---

# UpdateLinkedAccount

Updates the display name of the specified linked account.

## Request Syntax
<a name="API_UpdateLinkedAccount_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "DisplayName": "{{string}}",
   "LinkedAccountArn": "{{string}}"
}
```

## Request Parameters
<a name="API_UpdateLinkedAccount_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [ClientToken](#API_UpdateLinkedAccount_RequestSyntax) **   <a name="CODA-UpdateLinkedAccount-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [DisplayName](#API_UpdateLinkedAccount_RequestSyntax) **   <a name="CODA-UpdateLinkedAccount-request-DisplayName"></a>
The new display name of the linked account. If you do not specify this parameter, the display name does not change. Specify an empty string to remove the display name.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

 ** [LinkedAccountArn](#API_UpdateLinkedAccount_RequestSyntax) **   <a name="CODA-UpdateLinkedAccount-request-LinkedAccountArn"></a>
The ARN of the linked account to update.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}`
Required: Yes

## Response Syntax
<a name="API_UpdateLinkedAccount_ResponseSyntax"></a>

```
{
   "LinkedAccount": {
      "CreatedAt": number,
      "DisplayName": "string",
      "LinkedAccountArn": "string",
      "Tags": {
         "string" : "string"
      },
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_UpdateLinkedAccount_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [LinkedAccount](#API_UpdateLinkedAccount_ResponseSyntax) **   <a name="CODA-UpdateLinkedAccount-response-LinkedAccount"></a>
The updated linked account.
Type: [LinkedAccountDetail](API_LinkedAccountDetail.md) object

## Errors
<a name="API_UpdateLinkedAccount_Errors"></a>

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
<a name="API_UpdateLinkedAccount_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/UpdateLinkedAccount)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/UpdateLinkedAccount)
