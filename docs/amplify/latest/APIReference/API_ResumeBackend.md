---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ResumeBackend.html
---

# ResumeBackend

Resumes the paused backend of an app by restoring its database from a snapshot. The resume runs asynchronously. Call GetApp until the backend status is READY. You can resume only a backend that is PAUSED or PAUSING. For any other status, the request fails with a ConflictException. The operation isn't idempotent: repeating the request after the backend is RESUMING or READY fails with a ConflictException. A backend that was paused because a database reached its storage limit can't be resumed until the plan covers the size of the database or the database is deleted. A backend that used its plan's monthly allowance can't be resumed until the plan is upgraded or the allowance resets at the start of the next month (UTC). In both cases, the request fails with a ConflictException. If the account already has the maximum number of backends and the resume needs a new backend, the request fails with a ServiceQuotaExceededException.

## Request Syntax
<a name="API_ResumeBackend_RequestSyntax"></a>

```
POST /apps/{{AppName}}/backend/resume HTTP/1.1
```

## URI Request Parameters
<a name="API_ResumeBackend_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_ResumeBackend_RequestSyntax) **   <a name="amplifygen3-ResumeBackend-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_ResumeBackend_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ResumeBackend_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Status": "string"
}
```

## Response Elements
<a name="API_ResumeBackend_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Status](#API_ResumeBackend_ResponseSyntax) **   <a name="amplifygen3-ResumeBackend-response-Status"></a>
The status of the backend after the request. The status is RESUMING, or PAUSING if a pause is still in progress. In that case, the resume starts after the pause finishes.
Type: String
Valid Values: `READY | CREATING | DELETING | PAUSING | PAUSED | RESUMING`

## Errors
<a name="API_ResumeBackend_Errors"></a>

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

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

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
<a name="API_ResumeBackend_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ResumeBackend)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ResumeBackend)
