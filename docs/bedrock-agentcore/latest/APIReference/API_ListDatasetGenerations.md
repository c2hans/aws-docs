---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_ListDatasetGenerations.html
---

# ListDatasetGenerations

Lists the generations for a dataset. AgentCore keeps a generation until you delete it with `DeleteDatasetGeneration` or delete the dataset. To get a generation's counts and the request it was started with, call `GetDatasetGeneration`.

## Request Syntax
<a name="API_ListDatasetGenerations_RequestSyntax"></a>

```
GET /datasets/{{datasetId}}/generations?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListDatasetGenerations_RequestParameters"></a>

The request uses the following URI parameters.

 ** [datasetId](#API_ListDatasetGenerations_RequestSyntax) **   <a name="BedrockAgentCore-ListDatasetGenerations-request-uri-datasetId"></a>
The unique identifier of the dataset.
Pattern: `[a-zA-Z0-9_-]{1,110}`
Required: Yes

 ** [maxResults](#API_ListDatasetGenerations_RequestSyntax) **   <a name="BedrockAgentCore-ListDatasetGenerations-request-uri-maxResults"></a>
The maximum number of results to return in the response. The default is 20. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListDatasetGenerations_RequestSyntax) **   <a name="BedrockAgentCore-ListDatasetGenerations-request-uri-nextToken"></a>
If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results.

## Request Body
<a name="API_ListDatasetGenerations_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListDatasetGenerations_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "datasetGenerations": [
      {
         "completedAt": "string",
         "createdAt": "string",
         "datasetId": "string",
         "description": "string",
         "generationId": "string",
         "name": "string",
         "scenarioType": "string",
         "status": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListDatasetGenerations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [datasetGenerations](#API_ListDatasetGenerations_ResponseSyntax) **   <a name="BedrockAgentCore-ListDatasetGenerations-response-datasetGenerations"></a>
The dataset generations.
Type: Array of [DatasetGenerationSummary](API_DatasetGenerationSummary.md) objects

 ** [nextToken](#API_ListDatasetGenerations_ResponseSyntax) **   <a name="BedrockAgentCore-ListDatasetGenerations-response-nextToken"></a>
If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results.
Type: String

## Errors
<a name="API_ListDatasetGenerations_Errors"></a>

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
<a name="API_ListDatasetGenerations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/ListDatasetGenerations)
