---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_ListNetworkScopes.html
---

# ListNetworkScopes

Lists the network scopes owned by your AWS account in the current Region. Results are paginated. To get the next page of results, use `NextToken`.

## Request Syntax
<a name="API_ListNetworkScopes_RequestSyntax"></a>

```
GET /network-scopes?maxResults={{MaxResults}}&nextToken={{NextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListNetworkScopes_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListNetworkScopes_RequestSyntax) **   <a name="networkmanager-ListNetworkScopes-request-uri-MaxResults"></a>
The maximum number of results to return. Valid values are from 1 to 500.
Valid Range: Minimum value of 1. Maximum value of 500.

 ** [NextToken](#API_ListNetworkScopes_RequestSyntax) **   <a name="networkmanager-ListNetworkScopes-request-uri-NextToken"></a>
The token for the next page of results.
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`

## Request Body
<a name="API_ListNetworkScopes_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListNetworkScopes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NetworkScopes": [
      {
         "AccessMode": "string",
         "CreatedAt": number,
         "Name": "string",
         "NetworkScopeArn": "string",
         "NetworkScopeId": "string",
         "State": "string",
         "StateReason": {
            "Code": "string",
            "Message": "string"
         }
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListNetworkScopes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NetworkScopes](#API_ListNetworkScopes_ResponseSyntax) **   <a name="networkmanager-ListNetworkScopes-response-NetworkScopes"></a>
Information about the network scopes.
Type: Array of [NetworkScopeSummary](API_NetworkScopeSummary.md) objects

 ** [NextToken](#API_ListNetworkScopes_ResponseSyntax) **   <a name="networkmanager-ListNetworkScopes-response-NextToken"></a>
The token for the next page of results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`

## Errors
<a name="API_ListNetworkScopes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 403

 ** InternalServerException **
The request has failed due to an internal error.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied due to request throttling.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints.
 ** Fields **
The fields that caused the error, if applicable.
 ** Reason **
The reason for the error.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 400

## See Also
<a name="API_ListNetworkScopes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/ListNetworkScopes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/ListNetworkScopes)
