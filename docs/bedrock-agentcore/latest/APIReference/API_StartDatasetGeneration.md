---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_StartDatasetGeneration.html
---

# StartDatasetGeneration

Starts a dataset generation, which creates examples for an existing dataset from your agent's traces. The dataset must be `ACTIVE`. Each generation produces one scenario type, set by `scenarioType`. When the generation finishes, AgentCore adds the examples to the dataset's draft. Examples that duplicate each other, or that duplicate examples already in the draft, are left out.

A dataset can have only one generation in progress at a time. While it runs, requests that change the dataset's draft or publish a version are rejected with a `ConflictException`.

AgentCore reads the traces with your credentials, so you need read access to the trace log groups, and to the dataset's AWS KMS key if the dataset uses a customer managed key. The draft can hold at most 1,000 examples, including the examples this generation can add (`maxScenarios`).

The operation returns immediately. To track progress, call `GetDatasetGeneration`.

## Request Syntax
<a name="API_StartDatasetGeneration_RequestSyntax"></a>

```
POST /datasets/{{datasetId}}/generations HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "description": "{{string}}",
   "name": "{{string}}",
   "scenarioType": "{{string}}",
   "source": { ... }
}
```

## URI Request Parameters
<a name="API_StartDatasetGeneration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [datasetId](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-uri-datasetId"></a>
The unique identifier of the dataset to add the generated examples to. The dataset must be `ACTIVE`.
Pattern: `[a-zA-Z0-9_-]{1,110}`
Required: Yes

## Request Body
<a name="API_StartDatasetGeneration_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.
Type: String
Length Constraints: Minimum length of 33. Maximum length of 256.
Pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,256}`
Required: No

 ** [description](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-description"></a>
A description of the dataset generation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 200.
Required: No

 ** [name](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-name"></a>
The name of the dataset generation. The generation ID starts with this name.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9_-]{0,47}`
Required: Yes

 ** [scenarioType](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-scenarioType"></a>
The type of scenario to generate. If you don't specify a value, the generation produces `DYNAMIC` scenarios.
Type: String
Valid Values: `FIXED | DYNAMIC`
Required: No

 ** [source](#API_StartDatasetGeneration_RequestSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-request-source"></a>
Where the generation reads sessions from, and how it selects, samples, labels and redacts them.
Type: [GenerationSource](API_GenerationSource.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## Response Syntax
<a name="API_StartDatasetGeneration_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "createdAt": "string",
   "datasetId": "string",
   "generationId": "string",
   "name": "string",
   "status": "string"
}
```

## Response Elements
<a name="API_StartDatasetGeneration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_StartDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-response-createdAt"></a>
The time at which the dataset generation started.
Type: Timestamp

 ** [datasetId](#API_StartDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-response-datasetId"></a>
The unique identifier of the dataset.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,110}`

 ** [generationId](#API_StartDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-response-generationId"></a>
The unique identifier of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`

 ** [name](#API_StartDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-response-name"></a>
The name of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9_-]{0,47}`

 ** [status](#API_StartDatasetGeneration_ResponseSyntax) **   <a name="BedrockAgentCore-StartDatasetGeneration-response-status"></a>
The status of the dataset generation.
Type: String
Valid Values: `IN_PROGRESS | COMPLETED | COMPLETED_WITH_ERRORS | FAILED | DELETING`

## Errors
<a name="API_StartDatasetGeneration_Errors"></a>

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

 ** ServiceQuotaExceededException **
The exception that occurs when the request would cause a service quota to be exceeded. Review your service quotas and either reduce your request rate or request a quota increase.
HTTP Status Code: 402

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
<a name="API_StartDatasetGeneration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/StartDatasetGeneration)
