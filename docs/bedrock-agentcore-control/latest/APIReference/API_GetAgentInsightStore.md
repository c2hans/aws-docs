---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_GetAgentInsightStore.html
---

# GetAgentInsightStore

Gets the default Agent Insight Store for your account. AgentCore provides one Agent Insight Store for each account, so you don't create it yourself.

## Request Syntax
<a name="API_GetAgentInsightStore_RequestSyntax"></a>

```
GET /agent-insight-stores/{{agentInsightStoreId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetAgentInsightStore_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentInsightStoreId](#API_GetAgentInsightStore_RequestSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-request-uri-agentInsightStoreId"></a>
Specifies the unique identifier of the Agent Insight Store to retrieve.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: Yes

## Request Body
<a name="API_GetAgentInsightStore_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetAgentInsightStore_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "agentInsightStoreArn": "string",
   "agentInsightStoreId": "string",
   "createdAt": number,
   "enablementStatus": "string",
   "encryptionConfiguration": {
      "kmsKeyArn": "string",
      "mode": "string"
   },
   "failureReason": "string",
   "status": "string",
   "updatedAt": number
}
```

## Response Elements
<a name="API_GetAgentInsightStore_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [agentInsightStoreArn](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-agentInsightStoreArn"></a>
The Amazon Resource Name (ARN) of the Agent Insight Store.
Type: String
Pattern: `arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}`

 ** [agentInsightStoreId](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-agentInsightStoreId"></a>
The unique identifier of the Agent Insight Store.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`

 ** [createdAt](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-createdAt"></a>
The date and time when the Agent Insight Store was created.
Type: Timestamp

 ** [enablementStatus](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-enablementStatus"></a>
Specifies whether the Agent Insight Store accepts new Agent Insights. The default value is enabled.
Type: String
Valid Values: `ENABLED | DISABLED`

 ** [encryptionConfiguration](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-encryptionConfiguration"></a>
Specifies the encryption mode and key configuration that encrypts new Agent Insights and protects the data at rest.
Type: [AgentInsightStoreEncryptionConfiguration](API_AgentInsightStoreEncryptionConfiguration.md) object

 ** [failureReason](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-failureReason"></a>
Describes the failure that prevented the Agent Insight Store from reaching its requested lifecycle status.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** [status](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-status"></a>
The current lifecycle status of the Agent Insight Store. Valid values:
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

 ** [updatedAt](#API_GetAgentInsightStore_ResponseSyntax) **   <a name="bedrockagentcorecontrol-GetAgentInsightStore-response-updatedAt"></a>
The date and time when the Agent Insight Store was last updated.
Type: Timestamp

## Errors
<a name="API_GetAgentInsightStore_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
This exception is thrown when a request is denied per access permissions
HTTP Status Code: 403

 ** InternalServerException **
This exception is thrown if there was an unexpected error during processing of request
HTTP Status Code: 500

 ** ResourceNotFoundException **
This exception is thrown when a resource referenced by the operation does not exist
HTTP Status Code: 404

 ** ThrottlingException **
This exception is thrown when the number of requests exceeds the limit
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints specified by the service.
HTTP Status Code: 400

## See Also
<a name="API_GetAgentInsightStore_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/GetAgentInsightStore)
