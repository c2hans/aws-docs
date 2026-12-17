---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_ListAgentInsights.html
---

# ListAgentInsights

Lists Amazon Bedrock AgentCore Agent Insight summaries in your account and Region. Use this operation to review patterns across sessions before you investigate or archive an insight. The response paginates the results. Use the `nextToken` parameter to retrieve additional results.

## Request Syntax
<a name="API_ListAgentInsights_RequestSyntax"></a>

```
GET /agentinsights?applicationName={{applicationName}}&archiveStatus={{archiveStatus}}&batchEvaluationId={{batchEvaluationId}}&maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListAgentInsights_RequestParameters"></a>

The request uses the following URI parameters.

 ** [applicationName](#API_ListAgentInsights_RequestSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-request-uri-applicationName"></a>
Filters the results to Agent Insights for an application.
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [archiveStatus](#API_ListAgentInsights_RequestSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-request-uri-archiveStatus"></a>
Filters the results by archive status.
Valid Values: `ACTIVE | ARCHIVED`

 ** [batchEvaluationId](#API_ListAgentInsights_RequestSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-request-uri-batchEvaluationId"></a>
Filters the results to Agent Insights produced by a batch evaluation.
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`

 ** [maxResults](#API_ListAgentInsights_RequestSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-request-uri-maxResults"></a>
The maximum number of Agent Insight summaries to return in one response. If you don't specify a value, the operation returns up to 50 summaries.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [nextToken](#API_ListAgentInsights_RequestSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-request-uri-nextToken"></a>
A token to specify where to start paginating the results. This token is returned in a previous response.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `\S*`

## Request Body
<a name="API_ListAgentInsights_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListAgentInsights_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "agentInsights": [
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
         "type": "string",
         "updatedAt": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListAgentInsights_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [agentInsights](#API_ListAgentInsights_ResponseSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-response-agentInsights"></a>
The Agent Insight summaries.
Type: Array of [AgentInsightSummary](API_AgentInsightSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [nextToken](#API_ListAgentInsights_ResponseSyntax) **   <a name="BedrockAgentCore-ListAgentInsights-response-nextToken"></a>
A token to use to retrieve the next page of results. This value is present only when additional results are available.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `\S*`

## Errors
<a name="API_ListAgentInsights_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.
HTTP Status Code: 403

 ** InternalServerException **
The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.
HTTP Status Code: 500

 ** ThrottlingException **
The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.
HTTP Status Code: 429

 ** ValidationException **
The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.
HTTP Status Code: 400

## See Also
<a name="API_ListAgentInsights_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/ListAgentInsights)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/ListAgentInsights)
