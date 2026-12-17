---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GetDatasetGeneration.html
---

# GetDatasetGeneration

Gets a dataset generation, including its status, the request it was started with, its progress counts, its redaction summary and its errors. Call this operation to track a generation that you started with `StartDatasetGeneration`.

## Request Syntax
<a name="API_GetDatasetGeneration_RequestSyntax"></a>

```
GET /datasets/{{datasetId}}/generations/{{generationId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetDatasetGeneration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [datasetId](#API_GetDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-request-uri-datasetId"></a>
The unique identifier of the dataset.
Pattern: `[a-zA-Z0-9_-]{1,110}`
Required: Yes

 ** [generationId](#API_GetDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-request-uri-generationId"></a>
The unique identifier of the dataset generation.
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`
Required: Yes

## Request Body
<a name="API_GetDatasetGeneration_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetDatasetGeneration_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "completedAt": "string",
   "createdAt": "string",
   "datasetId": "string",
   "description": "string",
   "errorDetails": [
      {
         "count": number,
         "errorCode": "string",
         "errorMessage": "string",
         "sessionIds": [ "string" ]
      }
   ],
   "failureReason": "string",
   "generationId": "string",
   "generationResults": {
      "examplesWithGroundTruth": number,
      "examplesWritten": number,
      "scenariosDeduplicated": number,
      "scenariosGenerated": number,
      "sessionsFailed": number,
      "sessionsMatched": number,
      "sessionsSelected": number,
      "sessionsUnscored": number
   },
   "name": "string",
   "redactionSummary": {
      "findingCounts": {
         "string" : number
      },
      "scenariosScanned": number
   },
   "scenarioType": "string",
   "source": { ... },
   "status": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_GetDatasetGeneration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [completedAt](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-completedAt"></a>
The time at which the dataset generation finished. Present only when the generation has finished.
Type: Timestamp

 ** [createdAt](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-createdAt"></a>
The time at which the dataset generation started.
Type: Timestamp

 ** [datasetId](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-datasetId"></a>
The unique identifier of the dataset.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,110}`

 ** [description](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-description"></a>
The description of the dataset generation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 200.

 ** [errorDetails](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-errorDetails"></a>
The errors the generation hit, grouped by error code. The list holds the 10 most frequent error codes, most frequent first.
Type: Array of [GenerationErrorDetail](API_GenerationErrorDetail.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [failureReason](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-failureReason"></a>
The reason the dataset generation failed. Present only when the status is `FAILED`.
Type: String

 ** [generationId](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-generationId"></a>
The unique identifier of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`

 ** [generationResults](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-generationResults"></a>
Counts of the sessions, scenarios and examples the generation has processed.
Type: [GenerationResults](API_GenerationResults.md) object

 ** [name](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-name"></a>
The name of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9_-]{0,47}`

 ** [redactionSummary](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-redactionSummary"></a>
A summary of what redaction found. Present only when the generation was started with redaction.
Type: [RedactionSummary](API_RedactionSummary.md) object

 ** [scenarioType](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-scenarioType"></a>
The type of scenario the generation produces. This is the value from the request, or `DYNAMIC` if the request didn't specify one.
Type: String
Valid Values: `FIXED | DYNAMIC`

 ** [source](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-source"></a>
The source the generation was started with, including the resolved time window. If you selected sessions and traces by ID, the response gives the number of IDs instead of the IDs.
Type: [GenerationSourceRecord](API_GenerationSourceRecord.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [status](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-status"></a>
The status of the dataset generation.
Type: String
Valid Values: `IN_PROGRESS | COMPLETED | COMPLETED_WITH_ERRORS | FAILED | DELETING`

 ** [updatedAt](#API_GetDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-GetDatasetGeneration-response-updatedAt"></a>
The time at which the dataset generation last changed status.
Type: Timestamp

## Errors
<a name="API_GetDatasetGeneration_Errors"></a>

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

 ** UnauthorizedException **
This exception is thrown when the JWT bearer token is invalid or not found for OAuth bearer token based access
HTTP Status Code: 401

 ** ValidationException **
The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.
HTTP Status Code: 400

## See Also
<a name="API_GetDatasetGeneration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GetDatasetGeneration)
