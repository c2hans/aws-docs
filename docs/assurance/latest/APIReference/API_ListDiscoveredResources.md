---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ListDiscoveredResources.html
---

# ListDiscoveredResources

Lists the resources that are in scope for an environment or project. Results are paginated. If more results are available, use the `nextToken` value returned in the response to retrieve the next page.

## Request Parameters
<a name="API_ListDiscoveredResources_RequestParameters"></a>

 ** accountId **
The AWS account whose resources the operation returns. When set, the operation returns only resources owned by this account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** environmentArn **
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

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

 ** project **
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

## Response Elements
<a name="API_ListDiscoveredResources_ResponseElements"></a>

The following elements are returned by the service.

 ** coverage **
Specifies whether the environment's resource inventory has finished loading. When the value is absent, treat it as `COMPLETE`. Valid values:
+  `COMPLETE` – The inventory has finished loading.
+  `PARTIAL` – The inventory is still loading after the environment was created, so the list can be missing resources that a later call returns.
Type: String
Valid Values: `COMPLETE | PARTIAL`

 ** nextToken **
The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** resourceIdentifiers **
The resources for this page of results.
Type: Array of [DiscoveredResource](API_DiscoveredResource.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

## Errors
<a name="API_ListDiscoveredResources_Errors"></a>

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
<a name="API_ListDiscoveredResources_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/ListDiscoveredResources)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ListDiscoveredResources)
