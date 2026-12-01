---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_CreateAgenticContext.html
---

# CreateAgenticContext

Creates an agentic context, which is Markdown content that the service writes to a file on the WorkSpace for the agent to use. The name must be unique among the contexts in your account. If it isn't, the operation returns `ConflictException`, and its `ResourceId` identifies the existing context. If the tags would exceed the limit of 50 tags per resource, the operation returns `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_CreateAgenticContext_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "ContextBody": "{{string}}",
   "ContextType": "{{string}}",
   "Description": "{{string}}",
   "Name": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "TargetFilePath": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateAgenticContext_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another context.
If you reuse the token with different parameters, the operation returns `ValidationException`. If you deleted the context created with this token, the operation returns `ResourceNotFoundException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[\x21-\x7E]+$`
Required: No

 ** [ContextBody](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-ContextBody"></a>
The Markdown content of the context, up to 1 MiB of UTF-8 text. Currently, you must specify this field.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1048576.
Required: No

 ** [ContextType](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-ContextType"></a>
The type of the context. Valid values:
+  `STEERING` – Guidance that shapes how the agent behaves.
+  `SKILL` – A reusable capability that the agent can use.
+  `WORKFLOW` – A multi-step procedure that the agent follows.
Type: String
Valid Values: `STEERING | SKILL | WORKFLOW`
Required: Yes

 ** [Description](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-Description"></a>
The description of the context.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

 ** [Name](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-Name"></a>
The name of the context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** [Tags](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-Tags"></a>
The tags to add to the context. Each tag key can appear only once.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** [TargetFilePath](#API_CreateAgenticContext_RequestSyntax) **   <a name="WorkSpaces-CreateAgenticContext-request-TargetFilePath"></a>
The name of the Markdown file that the context is written to on the WorkSpace, for example `code-review.md`. This is a file name, not a path. It can contain letters, digits, periods (.), underscores (\_), and hyphens (-), can be 1–255 characters long, and can't be `.` or `..`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `^(?!\.\.?$)[A-Za-z0-9._-]+$`
Required: Yes

## Response Syntax
<a name="API_CreateAgenticContext_ResponseSyntax"></a>

```
{
   "AgenticContextId": "string"
}
```

## Response Elements
<a name="API_CreateAgenticContext_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AgenticContextId](#API_CreateAgenticContext_ResponseSyntax) **   <a name="WorkSpaces-CreateAgenticContext-response-AgenticContextId"></a>
The identifier of the context.
Type: String
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`

## Errors
<a name="API_CreateAgenticContext_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
HTTP Status Code: 400

 ** ConflictException **
The request conflicts with the current state of a resource, for example because a name is already in use or the resource is still in use. Resolve the conflict, and then retry your request.
 ** ResourceId **
The identifier of the existing resource that the request conflicts with. This field is present only when known.
HTTP Status Code: 400

 ** ResourceNotFoundException **
The resource could not be found.
 ** message **
The resource could not be found.
 ** ResourceId **
The ID of the resource that could not be found.
 ** ResourceType **
The type of the resource that wasn't found. This field is present only when known.
HTTP Status Code: 400

 ** ServiceQuotaExceededException **
The request would exceed a service quota. Request a quota increase or reduce the number of resources in your request.
 ** message **
The exception error message.
 ** QuotaCode **
The code of the quota that would be exceeded. This field is present only when known.
 ** ResourceId **
The identifier of the resource whose quota would be exceeded. This field is present only when known.
 ** ResourceType **
The type of the resource whose quota would be exceeded. This field is present only when known.
 ** ServiceCode **
The code of the service that owns the quota. This field is present only when known.
HTTP Status Code: 400

 ** ThrottlingException **
The request was throttled. Retry the request with exponential backoff.
 ** message **
The exception error message.
HTTP Status Code: 400

 ** ValidationException **
Your request failed validation. Check the error message for the parameter that isn't valid.
HTTP Status Code: 400

## See Also
<a name="API_CreateAgenticContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/CreateAgenticContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/CreateAgenticContext)
