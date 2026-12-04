---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_ListNetworkScopePrincipals.html
---

# ListNetworkScopePrincipals

Lists the principals associated with a network scope. Results are paginated. To get the next page of results, use `NextToken`.

## Request Syntax
<a name="API_ListNetworkScopePrincipals_RequestSyntax"></a>

```
GET /network-scopes/{{networkScopeId}}/principals?maxResults={{MaxResults}}&nextToken={{NextToken}}&principals={{Principals}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListNetworkScopePrincipals_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListNetworkScopePrincipals_RequestSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-request-uri-MaxResults"></a>
The maximum number of results to return. Valid values are from 1 to 500.
Valid Range: Minimum value of 1. Maximum value of 500.

 ** [networkScopeId](#API_ListNetworkScopePrincipals_RequestSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-request-uri-NetworkScopeId"></a>
The ID of the network scope.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

 ** [NextToken](#API_ListNetworkScopePrincipals_RequestSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-request-uri-NextToken"></a>
The token for the next page of results.
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`

 ** [Principals](#API_ListNetworkScopePrincipals_RequestSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-request-uri-Principals"></a>
The principals to return. Only principals that are associated with the network scope are returned, so a page can contain fewer than `MaxResults` principals and still include a `NextToken`. You can specify from 1 to 100 principals.
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `[\s\S]*`

## Request Body
<a name="API_ListNetworkScopePrincipals_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListNetworkScopePrincipals_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NetworkScopePrincipals": [
      {
         "NetworkScopeId": "string",
         "Principal": "string",
         "PrincipalRegions": [ "string" ],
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
<a name="API_ListNetworkScopePrincipals_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NetworkScopePrincipals](#API_ListNetworkScopePrincipals_ResponseSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-response-NetworkScopePrincipals"></a>
Information about the principals.
Type: Array of [NetworkScopePrincipal](API_NetworkScopePrincipal.md) objects

 ** [NextToken](#API_ListNetworkScopePrincipals_ResponseSyntax) **   <a name="networkmanager-ListNetworkScopePrincipals-response-NextToken"></a>
The token for the next page of results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\s\S]*`

## Errors
<a name="API_ListNetworkScopePrincipals_Errors"></a>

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

 ** ResourceNotFoundException **
The specified resource could not be found.
 ** Context **
The specified resource could not be found.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 404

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
<a name="API_ListNetworkScopePrincipals_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/ListNetworkScopePrincipals)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/ListNetworkScopePrincipals)
