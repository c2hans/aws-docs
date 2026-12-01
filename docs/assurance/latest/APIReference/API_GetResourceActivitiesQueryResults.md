---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GetResourceActivitiesQueryResults.html
---

# GetResourceActivitiesQueryResults

Gets the status of a query that `StartResourceActivitiesQuery` started, and one page of its results. To get the next page, pass the `nextToken` value from the response in your next request.

Call this operation until `status` is `COMPLETE`, `FAILED`, or `EXPIRED`. The response includes results and a pagination token only when `status` is `COMPLETE`.

## Request Parameters
<a name="API_GetResourceActivitiesQueryResults_RequestParameters"></a>

 ** environmentArn **
The ARN of the environment that the query ran in.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** maxResults **
The maximum number of results to return on one page. The default is 50. If more results are available, use the `nextToken` value from the response to get the next page.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** nextToken **
The pagination token returned by a previous request for the same `queryId`. Use it to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

 ** project **
The project that the query ran in.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** queryId **
The ID of the query, as returned by `StartResourceActivitiesQuery`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

## Response Elements
<a name="API_GetResourceActivitiesQueryResults_ResponseElements"></a>

The following elements are returned by the service.

 ** entries **
A page of query results. The response includes this field only when `status` is `COMPLETE` and the query found activity.
Type: Array of [ResourceActivitiesEntry](API_ResourceActivitiesEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** nextToken **
The pagination token for the next page of results. The response includes this field only when `status` is `COMPLETE` and more results are available.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** status **
The status of the query. Valid values:
+  `COMPLETE` – The query finished, and the results are available.
+  `EXPIRED` – The query and its results are no longer available. Start a new query.
+  `FAILED` – The query failed, and no results are available.
+  `RUNNING` – The query is still running. Call the operation again later.
Type: String
Valid Values: `RUNNING | COMPLETE | FAILED | EXPIRED`

## Errors
<a name="API_GetResourceActivitiesQueryResults_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.
HTTP Status Code: 403

 ** InternalServerException **
An internal server error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was throttled.
HTTP Status Code: 429

 ** ValidationException **
The request failed validation.
HTTP Status Code: 400

## See Also
<a name="API_GetResourceActivitiesQueryResults_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/GetResourceActivitiesQueryResults)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GetResourceActivitiesQueryResults)
