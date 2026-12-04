---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_DeleteNetworkScope.html
---

# DeleteNetworkScope

Deletes a network scope. You can delete a network scope that is in the `AVAILABLE`, `UPDATING`, or `FAILED` state. The response returns the network scope in the `DELETING` state. `GetNetworkScope` and `ListNetworkScopes` return the network scope while it's being deleted and for 2 hours after it's deleted. This operation is idempotent: if the network scope is already `DELETING`, or it became `DELETED` less than 2 hours ago, the operation returns it unchanged. After that, the operation returns `ResourceNotFoundException`.

## Request Syntax
<a name="API_DeleteNetworkScope_RequestSyntax"></a>

```
DELETE /network-scopes/{{networkScopeId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteNetworkScope_RequestParameters"></a>

The request uses the following URI parameters.

 ** [networkScopeId](#API_DeleteNetworkScope_RequestSyntax) **   <a name="networkmanager-DeleteNetworkScope-request-uri-NetworkScopeId"></a>
The ID of the network scope to delete.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

## Request Body
<a name="API_DeleteNetworkScope_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteNetworkScope_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NetworkScope": {
      "AccessMode": "string",
      "CreatedAt": number,
      "Name": "string",
      "NetworkScopeArn": "string",
      "NetworkScopeId": "string",
      "NetworkScopeRegions": [ "string" ],
      "State": "string",
      "StateReason": {
         "Code": "string",
         "Message": "string"
      }
   }
}
```

## Response Elements
<a name="API_DeleteNetworkScope_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NetworkScope](#API_DeleteNetworkScope_ResponseSyntax) **   <a name="networkmanager-DeleteNetworkScope-response-NetworkScope"></a>
Information about the network scope.
Type: [NetworkScope](API_NetworkScope.md) object

## Errors
<a name="API_DeleteNetworkScope_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 403

 ** ConflictException **
There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 409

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
<a name="API_DeleteNetworkScope_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/DeleteNetworkScope)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/DeleteNetworkScope)
