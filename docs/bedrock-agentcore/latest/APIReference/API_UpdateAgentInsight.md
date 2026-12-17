---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_UpdateAgentInsight.html
---

# UpdateAgentInsight

Updates the archive status of an Amazon Bedrock AgentCore Agent Insight.

## Request Syntax
<a name="API_UpdateAgentInsight_RequestSyntax"></a>

```
PUT /agentinsights/{{agentInsightId}}?applicationName={{applicationName}} HTTP/1.1
Content-type: application/json

{
   "archiveStatus": "{{string}}"
}
```

## URI Request Parameters
<a name="API_UpdateAgentInsight_RequestParameters"></a>

The request uses the following URI parameters.

 ** [agentInsightId](#API_UpdateAgentInsight_RequestSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-request-uri-agentInsightId"></a>
The unique identifier of the Agent Insight to update.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** [applicationName](#API_UpdateAgentInsight_RequestSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-request-uri-applicationName"></a>
The application that the Agent Insight belongs to.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## Request Body
<a name="API_UpdateAgentInsight_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [archiveStatus](#API_UpdateAgentInsight_RequestSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-request-archiveStatus"></a>
The archive status to apply to the Agent Insight. Valid values:
+  `ACTIVE` - Marks the insight as active.
+  `ARCHIVED` - Marks the insight as archived.
Type: String
Valid Values: `ACTIVE | ARCHIVED`
Required: Yes

## Response Syntax
<a name="API_UpdateAgentInsight_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "agentInsightId": "string",
   "archiveStatus": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_UpdateAgentInsight_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [agentInsightId](#API_UpdateAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-response-agentInsightId"></a>
The unique identifier of the updated Agent Insight.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [archiveStatus](#API_UpdateAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-response-archiveStatus"></a>
The archive status of the updated Agent Insight. Valid values:
+  `ACTIVE` - The insight is active.
+  `ARCHIVED` - The insight is archived.
Type: String
Valid Values: `ACTIVE | ARCHIVED`

 ** [updatedAt](#API_UpdateAgentInsight_ResponseSyntax) **   <a name="BedrockAgentCore-UpdateAgentInsight-response-updatedAt"></a>
The date and time when the Agent Insight was updated.
Type: Timestamp

## Errors
<a name="API_UpdateAgentInsight_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.
HTTP Status Code: 403

 ** ConflictException **
The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.
HTTP Status Code: 409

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
<a name="API_UpdateAgentInsight_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/UpdateAgentInsight)
