---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdateAgentInsightStore.html
---

# UpdateAgentInsightStore

Updates the enablement status or encryption configuration of an Agent Insight Store.

## Request Syntax
<a name="API_UpdateAgentInsightStore_RequestSyntax"></a>

```
PUT /agent-insight-stores/{{agentInsightStoreId}} HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "enablementStatus": "{{string}}",
   "encryptionConfiguration": {
      "kmsKeyArn": "{{string}}",
      "mode": "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_UpdateAgentInsightStore_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentInsightStoreId](#API_UpdateAgentInsightStore_RequestSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-request-uri-agentInsightStoreId"></a>
Specifies the unique identifier of the Agent Insight Store to update.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: Yes

## Request Body
<a name="API_UpdateAgentInsightStore_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_UpdateAgentInsightStore_RequestSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html).
Type: String
Length Constraints: Minimum length of 33. Maximum length of 256.
Pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}`
Required: No

 ** [enablementStatus](#API_UpdateAgentInsightStore_RequestSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-request-enablementStatus"></a>
Specifies whether the Agent Insight Store accepts new Agent Insights. If you don't specify this parameter, the store's current enablement setting remains unchanged.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** [encryptionConfiguration](#API_UpdateAgentInsightStore_RequestSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-request-encryptionConfiguration"></a>
Specifies the encryption mode and key configuration to use for new Agent Insights. If you don't specify this parameter, the store's current encryption configuration remains unchanged.
Type: [AgentInsightStoreEncryptionConfiguration](API_AgentInsightStoreEncryptionConfiguration.md) object
Required: No

## Response Syntax
<a name="API_UpdateAgentInsightStore_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "agentInsightStoreArn": "string",
   "agentInsightStoreId": "string",
   "enablementStatus": "string",
   "failureReason": "string",
   "status": "string",
   "updatedAt": number
}
```

## Response Elements
<a name="API_UpdateAgentInsightStore_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [agentInsightStoreArn](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-agentInsightStoreArn"></a>
The Amazon Resource Name (ARN) of the updated Agent Insight Store.
Type: String
Pattern: `arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}`

 ** [agentInsightStoreId](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-agentInsightStoreId"></a>
The unique identifier of the updated Agent Insight Store.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`

 ** [enablementStatus](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-enablementStatus"></a>
Specifies whether the Agent Insight Store accepts new Agent Insights after the update request.
Type: String
Valid Values: `ENABLED | DISABLED`

 ** [failureReason](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-failureReason"></a>
Describes the failure that prevented the Agent Insight Store from reaching its requested lifecycle status.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** [status](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-status"></a>
The lifecycle status of the Agent Insight Store after the update request. Valid values:
ACTIVE
The store is available.
UPDATING
The service is applying a requested change.
INACTIVE
The store does not accept new Agent Insights.
ERROR
The store requires intervention.
Type: String
Valid Values: `ACTIVE | UPDATING | INACTIVE | ERROR`

 ** [updatedAt](#API_UpdateAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-UpdateAgentInsightStore-response-updatedAt"></a>
The date and time when the Agent Insight Store was last updated.
Type: Timestamp

## Errors
<a name="API_UpdateAgentInsightStore_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
This exception is thrown when a request is denied per access permissions
HTTP Status Code: 403

 ** ConflictException **
This exception is thrown when there is a conflict performing an operation
HTTP Status Code: 409

 ** InternalServerException **
This exception is thrown if there was an unexpected error during processing of request
HTTP Status Code: 500

 ** ResourceNotFoundException **
This exception is thrown when a resource referenced by the operation does not exist
HTTP Status Code: 404

 ** ServiceQuotaExceededException **
This exception is thrown when a request is made beyond the service quota
HTTP Status Code: 402

 ** ThrottlingException **
This exception is thrown when the number of requests exceeds the limit
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints specified by the service.
HTTP Status Code: 400

## See Also
<a name="API_UpdateAgentInsightStore_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/UpdateAgentInsightStore)
