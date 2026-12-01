---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_StartResourceActivitiesQuery.html
---

# StartResourceActivitiesQuery

Starts a query of the AWS API calls that an artificial intelligence (AI) agent on Amazon Bedrock AgentCore Runtime made. Use the results to audit which resources the agent touched in your account. Returns a query ID. To check the status of the query and get its results, call `GetResourceActivitiesQueryResults`.

The agent runtime that you query must be in your AWS account.

## Request Parameters
<a name="API_StartResourceActivitiesQuery_RequestParameters"></a>

 ** actorArn **
The ARN of the agent runtime whose activity to query. The agent runtime must be in your AWS account.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `arn:.+`
Required: Yes

 ** aggregationLevels **
The ways to group the results. By default, the results include every grouping. Valid values:
+  `ACTION` – Call counts for each AWS service and API action.
+  `RESOURCE` – Call counts for each resource.
+  `SESSION` – The agent sessions in the time range.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 3 items.
Valid Values: `ACTION | RESOURCE | SESSION`
Required: No

 ** endTime **
The end of the time range to query, exclusive. The default is the time of the request.
Type: Timestamp
Required: No

 ** environmentArn **
The ARN of the environment to query in.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** filters **
The filters to apply to the results. A result must match every filter. Within one filter, a result must match at least one of the values. If you don't specify any filters, the query returns all activity in the time range.
Type: Array of [ResourceActivitiesFilter](API_ResourceActivitiesFilter.md) objects
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Required: No

 ** project **
The project to query in.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** startTime **
The start of the time range to query, inclusive. The default is 24 hours before the request.
Type: Timestamp
Required: No

## Response Elements
<a name="API_StartResourceActivitiesQuery_ResponseElements"></a>

The following element is returned by the service.

 ** queryId **
The ID of the query. Pass it to `GetResourceActivitiesQueryResults` to get the status and results of the query. The ID doesn't give access to the results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[A-Za-z0-9_-]+`

## Errors
<a name="API_StartResourceActivitiesQuery_Errors"></a>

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
<a name="API_StartResourceActivitiesQuery_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/StartResourceActivitiesQuery)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/StartResourceActivitiesQuery)
