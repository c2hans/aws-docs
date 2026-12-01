---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetAlias.html
---

# GetAlias

Retrieves an alias for an environment of an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetAlias_RequestSyntax"></a>

```
GET /apps/{{AppName}}/environments/{{EnvironmentName}}/aliases/{{AliasName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetAlias_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AliasName](#API_GetAlias_RequestSyntax) **   <a name="amplifygen3-GetAlias-request-uri-AliasName"></a>
The name of the alias.
Length Constraints: Minimum length of 2. Maximum length of 128.
Pattern: `[a-z0-9][a-z0-9-]*[a-z0-9]`
Required: Yes

 ** [AppName](#API_GetAlias_RequestSyntax) **   <a name="amplifygen3-GetAlias-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_GetAlias_RequestSyntax) **   <a name="amplifygen3-GetAlias-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetAlias_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetAlias_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AliasArn": "string",
   "AliasName": "string",
   "CreatedAt": number,
   "GradualRolloutConfig": { ... },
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
   },
   "RoutingConfig": [
      {
         "DeploymentId": "string",
         "Weight": number
      }
   ],
   "Type": "string",
   "UpdatedAt": number,
   "Url": "string"
}
```

## Response Elements
<a name="API_GetAlias_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AliasArn](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-AliasArn"></a>
The Amazon Resource Name (ARN) of the alias.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [AliasName](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-AliasName"></a>
The name of the alias.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 128.
Pattern: `[a-z0-9][a-z0-9-]*[a-z0-9]`

 ** [CreatedAt](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-CreatedAt"></a>
The time at which the alias was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [GradualRolloutConfig](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-GradualRolloutConfig"></a>
The gradual rollout settings.
Type: [GradualRolloutConfig](API_GradualRolloutConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [GradualRolloutState](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-GradualRolloutState"></a>
The current state of the gradual rollout.
Type: [GradualRolloutState](API_GradualRolloutState.md) object

 ** [RoutingConfig](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-RoutingConfig"></a>
The traffic routing configuration.
Type: Array of [RoutingConfigEntry](API_RoutingConfigEntry.md) objects
Array Members: Fixed number of 1 item.

 ** [Type](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-Type"></a>
The type of the alias.
Type: String
Valid Values: `ENVIRONMENT | BRANCH | PULL_REQUEST`

 ** [UpdatedAt](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-UpdatedAt"></a>
The time at which the alias was last updated. The value is in ISO-8601 format.
Type: Timestamp

 ** [Url](#API_GetAlias_ResponseSyntax) **   <a name="amplifygen3-GetAlias-response-Url"></a>
The URL of the alias.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_GetAlias_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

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
<a name="API_GetAlias_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetAlias)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetAlias)
