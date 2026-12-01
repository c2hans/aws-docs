---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_QuarantineRegisteredWorkload.html
---

# QuarantineRegisteredWorkload

Quarantines the workload that a registry record describes. The service denies invocations of the workload and stops its active sessions. The operation is asynchronous, so call `GetRegistryRecord` to check the quarantine status.

## Request Syntax
<a name="API_QuarantineRegisteredWorkload_RequestSyntax"></a>

```
POST /registries/{{registryId}}/records/{{recordId}}/quarantine HTTP/1.1
Content-type: application/json

{
   "reason": "{{string}}"
}
```

## URI Request Parameters
<a name="API_QuarantineRegisteredWorkload_RequestParameters"></a>

The request uses the following URI parameters.

 ** [recordId](#API_QuarantineRegisteredWorkload_RequestSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-request-uri-recordId"></a>
The identifier of the registry record. You can specify:
+ The registry record ARN.
+ The registry record ID.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}`
Required: Yes

 ** [registryId](#API_QuarantineRegisteredWorkload_RequestSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-request-uri-registryId"></a>
The identifier of the registry. You can specify:
+ The registry ARN.
+ The registry ID.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}`
Required: Yes

## Request Body
<a name="API_QuarantineRegisteredWorkload_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [reason](#API_QuarantineRegisteredWorkload_RequestSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-request-reason"></a>
The reason for quarantining the workload.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

## Response Syntax
<a name="API_QuarantineRegisteredWorkload_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "quarantineRequestedAt": "string",
   "quarantineStatus": "string",
   "reason": "string",
   "recordArn": "string",
   "recordId": "string",
   "registryArn": "string"
}
```

## Response Elements
<a name="API_QuarantineRegisteredWorkload_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [quarantineRequestedAt](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-quarantineRequestedAt"></a>
The timestamp when you requested the quarantine.
Type: Timestamp

 ** [quarantineStatus](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-quarantineStatus"></a>
The quarantine status of the record. Because the operation is asynchronous, this is `QUARANTINING`.
Type: String
Valid Values: `QUARANTINING | QUARANTINED | UNQUARANTINING`

 ** [reason](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-reason"></a>
The reason you provided for the quarantine.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.

 ** [recordArn](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-recordArn"></a>
The ARN of the registry record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}`

 ** [recordId](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-recordId"></a>
The ID of the registry record.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[a-zA-Z0-9]{12}`

 ** [registryArn](#API_QuarantineRegisteredWorkload_ResponseSyntax) **   <a name="agentregistrycontrol-QuarantineRegisteredWorkload-response-registryArn"></a>
The ARN of the registry.
Type: String
Length Constraints: Minimum length of 46. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}`

## Errors
<a name="API_QuarantineRegisteredWorkload_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform the requested action.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed due to an unexpected internal error; the caller may retry.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling; the caller may retry after a delay.
HTTP Status Code: 429

 ** ValidationException **
The request failed validation of one or more input fields.
 ** fieldList **
The list of input fields that failed validation.
 ** reason **
The reason the request failed validation.
HTTP Status Code: 400

## See Also
<a name="API_QuarantineRegisteredWorkload_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/QuarantineRegisteredWorkload)
