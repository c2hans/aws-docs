---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ListEnvironmentConnections.html
---

# ListEnvironmentConnections

Lists the connections for a governance environment. To return only some connections, specify `filters`.

## Request Parameters
<a name="API_ListEnvironmentConnections_RequestParameters"></a>

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** filters **
The criteria to filter connections by. Criteria for different attributes are combined with AND, and values within one criterion are combined with OR. If you omit this parameter, the response includes every connection in the environment.
Type: Array of [ConnectionFilter](API_ConnectionFilter.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: No

 ** maxResults **
The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the `nextToken` value from the response to get the next page.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** nextToken **
The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

## Response Elements
<a name="API_ListEnvironmentConnections_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The connections in the environment that match the filters, for this page of results.
Type: Array of [EnvironmentConnectionSummary](API_EnvironmentConnectionSummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** nextToken **
The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

## Errors
<a name="API_ListEnvironmentConnections_Errors"></a>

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
<a name="API_ListEnvironmentConnections_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/ListEnvironmentConnections)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ListEnvironmentConnections)
