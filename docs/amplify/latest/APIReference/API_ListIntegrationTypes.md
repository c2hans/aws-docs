---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ListIntegrationTypes.html
---

# ListIntegrationTypes

Returns a list of the available integrations.

## Request Syntax
<a name="API_ListIntegrationTypes_RequestSyntax"></a>

```
GET /integration-types?maxResults={{MaxResults}}&nextToken={{NextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListIntegrationTypes_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListIntegrationTypes_RequestSyntax) **   <a name="amplifygen3-ListIntegrationTypes-request-uri-MaxResults"></a>
The maximum number of integration types to return in one page.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [NextToken](#API_ListIntegrationTypes_RequestSyntax) **   <a name="amplifygen3-ListIntegrationTypes-request-uri-NextToken"></a>
A pagination token returned from a previous request.
Length Constraints: Minimum length of 1. Maximum length of 2000.

## Request Body
<a name="API_ListIntegrationTypes_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListIntegrationTypes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "IntegrationTypes": [
      {
         "EnvironmentVariables": [
            {
               "Key": "string"
            }
         ],
         "Id": "string",
         "Name": "string"
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListIntegrationTypes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [IntegrationTypes](#API_ListIntegrationTypes_ResponseSyntax) **   <a name="amplifygen3-ListIntegrationTypes-response-IntegrationTypes"></a>
The available integration types.
Type: Array of [IntegrationType](API_IntegrationType.md) objects

 ** [NextToken](#API_ListIntegrationTypes_ResponseSyntax) **   <a name="amplifygen3-ListIntegrationTypes-response-NextToken"></a>
A pagination token to retrieve the next page of results. Absent on the last page.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.

## Errors
<a name="API_ListIntegrationTypes_Errors"></a>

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
<a name="API_ListIntegrationTypes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ListIntegrationTypes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ListIntegrationTypes)
