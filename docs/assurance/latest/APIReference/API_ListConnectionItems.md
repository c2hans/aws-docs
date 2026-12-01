---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ListConnectionItems.html
---

# ListConnectionItems

Lists the items that a connection can access, one level at a time, to help you find a document without knowing its URL. The list contains only items that the connection is authorized to access. If more results are available, the response includes `nextToken`. To get the next page, call this operation again with that token.

To list the top level, omit `parentId`. To list the contents of an item, such as a repository, site, library, or folder, specify its `id`. You can't list the contents of a `FILE`.

## Request Parameters
<a name="API_ListConnectionItems_RequestParameters"></a>

 ** connectionId **
The ID of the GitHub or SharePoint connection to browse, as returned by `ListEnvironmentConnections`. An Amazon S3 connection has no ID. To browse one, use `providerConfig`.
Specify either `connectionId` or `providerConfig`, but not both.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: No

 ** environmentArn **
The Amazon Resource Name (ARN) of this governance environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** maxResults **
The maximum number of items to return on one page. If you omit it, the operation uses its default page size.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** nextToken **
The token for the next page of results, from a previous response.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

 ** parentId **
The ID of the item whose contents you want to list. To list the top level, omit this parameter.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** providerConfig **
The connection to browse, identified by what it connects to.
Type: [ConnectionProviderKey](API_ConnectionProviderKey.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## Response Elements
<a name="API_ListConnectionItems_ResponseElements"></a>

The following elements are returned by the service.

 ** items **
The items at the requested level.
Type: Array of [ConnectionItem](API_ConnectionItem.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** nextToken **
The token to pass to get the next page of results. Absent on the last page.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

## Errors
<a name="API_ListConnectionItems_Errors"></a>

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
<a name="API_ListConnectionItems_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/assurance-2022-07-26/ListConnectionItems)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ListConnectionItems)
