---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CreateAccessGroup.html
---

# CreateAccessGroup

Creates an access group. The default resource policy of the access group allows principals in your account to call the IssueGrantContext operation of IAM CODA Access if their identity-based policies also allow it.

## Request Syntax
<a name="API_CreateAccessGroup_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "Description": "{{string}}",
   "Name": "{{string}}",
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## Request Parameters
<a name="API_CreateAccessGroup_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateAccessGroup_RequestSyntax) **   <a name="CODA-CreateAccessGroup-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [Description](#API_CreateAccessGroup_RequestSyntax) **   <a name="CODA-CreateAccessGroup-request-Description"></a>
A description of the access group.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** [Name](#API_CreateAccessGroup_RequestSyntax) **   <a name="CODA-CreateAccessGroup-request-Name"></a>
The name of the access group. Names do not have to be unique.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** [Tags](#API_CreateAccessGroup_RequestSyntax) **   <a name="CODA-CreateAccessGroup-request-Tags"></a>
The tags to attach to the access group.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## Response Syntax
<a name="API_CreateAccessGroup_ResponseSyntax"></a>

```
{
   "AccessGroup": {
      "AccessGroupArn": "string",
      "CreatedAt": number,
      "Description": "string",
      "Name": "string",
      "Tags": {
         "string" : "string"
      },
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_CreateAccessGroup_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AccessGroup](#API_CreateAccessGroup_ResponseSyntax) **   <a name="CODA-CreateAccessGroup-response-AccessGroup"></a>
The created access group.
Type: [AccessGroupDetail](API_AccessGroupDetail.md) object

## Errors
<a name="API_CreateAccessGroup_Errors"></a>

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

 ** ServiceQuotaExceededException **
The request was rejected because it would exceed a service quota.
 ** Message **
The error description.
 ** QuotaCode **
The Service Quotas quota code of the quota that was exceeded.
 ** ResourceType **
The type of the resource that the quota limits.
 ** ServiceCode **
The service code of the quota.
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
<a name="API_CreateAccessGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/CreateAccessGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CreateAccessGroup)
