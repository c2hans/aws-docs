---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetAgentInsight.html
---

# GetAgentInsight

Amazon Bedrock AgentCore Agent Insights identifies patterns detected across your agent sessions. Use Agent Insights to identify recurring issues and prioritize fixes.

Retrieves detailed information about an Amazon Bedrock AgentCore Agent Insight, including its archive status, affected sessions, and, when applicable, the batch evaluation that produced it.

## Request Syntax
<a name="API_GetAgentInsight_RequestSyntax"></a>

```
GET /agentinsights/{{agentInsightId}}?applicationName={{applicationName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetAgentInsight_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentInsightId](#API_GetAgentInsight_RequestSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-request-uri-agentInsightId"></a>
The unique identifier of the Agent Insight to retrieve.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** [applicationName](#API_GetAgentInsight_RequestSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-request-uri-applicationName"></a>
The application that the Agent Insight belongs to.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## Request Body
<a name="API_GetAgentInsight_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetAgentInsight_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "affectedSessionCount": number,
   "agentInsightId": "string",
   "applicationName": "string",
   "archiveStatus": "string",
   "batchEvaluationId": "string",
   "createdAt": "string",
   "customerMetadataStatus": "string",
   "description": "string",
   "lastSeenAt": "string",
   "name": "string",
   "rootCauses": [
      {
         "affectedSessionCount": number,
         "explanation": "string",
         "name": "string",
         "sampleSessions": [
            {
               "findings": [
                  {
                     "category": "string",
                     "confidence": number,
                     "description": "string",
                     "targetId": "string",
                     "targetType": "string"
                  }
               ],
               "lastSeenAt": "string",
               "sessionId": "string"
            }
         ],
         "suggestedFix": "string"
      }
   ],
   "sampleSessions": [
      {
         "findings": [
            {
               "category": "string",
               "confidence": number,
               "description": "string",
               "targetId": "string",
               "targetType": "string"
            }
         ],
         "lastSeenAt": "string",
         "sessionId": "string"
      }
   ],
   "type": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_GetAgentInsight_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [affectedSessionCount](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-affectedSessionCount"></a>
The number of sessions affected by the insight pattern.
Type: Integer
Valid Range: Minimum value of 0.

 ** [agentInsightId](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-agentInsightId"></a>
The unique identifier of the Agent Insight.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [applicationName](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-applicationName"></a>
The application that the Agent Insight belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [archiveStatus](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-archiveStatus"></a>
Specifies whether the Agent Insight is active or archived. Valid values:
+  `ACTIVE` - The insight is currently active.
+  `ARCHIVED` - The insight has been archived.
Type: String
Valid Values: `ACTIVE | ARCHIVED`

 ** [batchEvaluationId](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-batchEvaluationId"></a>
The unique identifier for a batch evaluation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`

 ** [createdAt](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-createdAt"></a>
The date and time when the Agent Insight was first created.
Type: Timestamp

 ** [customerMetadataStatus](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-customerMetadataStatus"></a>
Specifies whether customer-encrypted metadata is available for the Agent Insight.
Type: String
Valid Values: `AVAILABLE | CUSTOMER_KEY_UNAVAILABLE | UNAVAILABLE`

 ** [description](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-description"></a>
A generated description of the Agent Insight that explains the detected pattern and its observed behavior across sessions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4000.

 ** [lastSeenAt](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-lastSeenAt"></a>
The most recent date and time when the insight pattern was observed.
Type: Timestamp

 ** [name](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-name"></a>
A generated display label for the Agent Insight. This is a human-readable summary of the detected pattern, not an identifier.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 200.

 ** [rootCauses](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-rootCauses"></a>
The root causes identified for the Agent Insight, each with an explanation, an affected session count, an optional suggested fix, and sample sessions that illustrate the root cause.
Type: Array of [InsightRootCause](API_InsightRootCause.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [sampleSessions](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-sampleSessions"></a>
A list of sample sessions that illustrate the Agent Insight, including per-session findings that point to the relevant spans or traces.
Type: Array of [SampleSession](API_SampleSession.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [type](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-type"></a>
The type of insight.
Type: String
Valid Values: `FAILURE`

 ** [updatedAt](#API_GetAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-GetAgentInsight-response-updatedAt"></a>
The date and time when the Agent Insight was last updated.
Type: Timestamp

## Errors
<a name="API_GetAgentInsight_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.
HTTP Status Code: 403

 ** InternalServerException **
The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.
HTTP Status Code: 404

 ** ThrottlingException **
The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.
HTTP Status Code: 429

 ** ValidationException **
The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.
HTTP Status Code: 400

## See Also
<a name="API_GetAgentInsight_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/GetAgentInsight)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GetAgentInsight)
