---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_UpdateAliasRouting.html
---

# UpdateAliasRouting

Updates the traffic routing for an alias of an environment.

## Request Syntax
<a name="API_UpdateAliasRouting_RequestSyntax"></a>

```
PATCH /apps/{{AppName}}/environments/{{EnvironmentName}}/aliases/{{AliasName}} HTTP/1.1
Content-type: application/json

{
   "GradualRolloutConfig": { ... },
   "RoutingConfig": [
      {
         "DeploymentId": "{{string}}",
         "Weight": {{number}}
      }
   ]
}
```

## URI Request Parameters
<a name="API_UpdateAliasRouting_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AliasName](#API_UpdateAliasRouting_RequestSyntax) **   <a name="amplifygen3-UpdateAliasRouting-request-uri-AliasName"></a>
The name of the alias.
Length Constraints: Minimum length of 2. Maximum length of 128.
Pattern: `[a-z0-9][a-z0-9-]*[a-z0-9]`
Required: Yes

 ** [AppName](#API_UpdateAliasRouting_RequestSyntax) **   <a name="amplifygen3-UpdateAliasRouting-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_UpdateAliasRouting_RequestSyntax) **   <a name="amplifygen3-UpdateAliasRouting-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_UpdateAliasRouting_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [GradualRolloutConfig](#API_UpdateAliasRouting_RequestSyntax) **   <a name="amplifygen3-UpdateAliasRouting-request-GradualRolloutConfig"></a>
The gradual rollout settings to apply to the alias.
Type: [GradualRolloutConfig](API_GradualRolloutConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [RoutingConfig](#API_UpdateAliasRouting_RequestSyntax) **   <a name="amplifygen3-UpdateAliasRouting-request-RoutingConfig"></a>
The traffic routing configuration to apply to the alias.
Type: Array of [RoutingConfigEntry](API_RoutingConfigEntry.md) objects
Array Members: Fixed number of 1 item.
Required: Yes

## Response Syntax
<a name="API_UpdateAliasRouting_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "GradualRolloutState": {
      "CurrentStageIndex": number,
      "EndedAt": number,
      "Schedule": [
         {
            "EffectiveAt": number,
            "Weight": number
         }
      ],
      "SourceRoutingConfig": [
         {
            "DeploymentId": "string",
            "Weight": number
         }
      ],
      "StartedAt": number,
      "Status": "string",
      "TargetRoutingConfig": [
         {
            "DeploymentId": "string",
            "Weight": number
         }
      ]
   }
}
```

## Response Elements
<a name="API_UpdateAliasRouting_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [GradualRolloutState](#API_UpdateAliasRouting_ResponseSyntax) **   <a name="amplifygen3-UpdateAliasRouting-response-GradualRolloutState"></a>
The current state of the gradual rollout.
Type: [GradualRolloutState](API_GradualRolloutState.md) object

## Errors
<a name="API_UpdateAliasRouting_Errors"></a>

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
<a name="API_UpdateAliasRouting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/UpdateAliasRouting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/UpdateAliasRouting)
