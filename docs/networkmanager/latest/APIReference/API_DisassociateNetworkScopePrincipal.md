---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_DisassociateNetworkScopePrincipal.html
---

# DisassociateNetworkScopePrincipal

Disassociates a principal from a network scope. The network scope must be in the `AVAILABLE` state. This operation is idempotent: if the principal is already `DISASSOCIATING`, the operation returns it unchanged. When the removal is complete, the principal is deleted, and later requests return `ResourceNotFoundException`. The principal is returned in a transitional state. To track it, call `ListNetworkScopePrincipals`. An association becomes `ASSOCIATED` or `FAILED`. A disassociated principal is removed and is no longer returned.

## Request Syntax
<a name="API_DisassociateNetworkScopePrincipal_RequestSyntax"></a>

```
DELETE /network-scopes/{{networkScopeId}}/principals/{{principal}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DisassociateNetworkScopePrincipal_RequestParameters"></a>

The request uses the following URI parameters.

 ** [networkScopeId](#API_DisassociateNetworkScopePrincipal_RequestSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-request-uri-NetworkScopeId"></a>
The ID of the network scope to disassociate the principal from.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

 ** [principal](#API_DisassociateNetworkScopePrincipal_RequestSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-request-uri-Principal"></a>
The principal to disassociate.
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `[\s\S]*`
Required: Yes

## Request Body
<a name="API_DisassociateNetworkScopePrincipal_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DisassociateNetworkScopePrincipal_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NetworkScopeId": "string",
   "Principal": "string",
   "State": "string",
   "StateReason": {
      "Code": "string",
      "Message": "string"
   }
}
```

## Response Elements
<a name="API_DisassociateNetworkScopePrincipal_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NetworkScopeId](#API_DisassociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-response-NetworkScopeId"></a>
The ID of the network scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`

 ** [Principal](#API_DisassociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-response-Principal"></a>
The principal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `[\s\S]*`

 ** [State](#API_DisassociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-response-State"></a>
The state of the principal, which is `DISASSOCIATING` while the principal is being removed.
Type: String
Valid Values: `ASSOCIATING | ASSOCIATED | FAILED | DISASSOCIATING | DISASSOCIATED | INACTIVE`

 ** [StateReason](#API_DisassociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-DisassociateNetworkScopePrincipal-response-StateReason"></a>
The reason for the current state of the principal, if a reason applies. A reason is included only when the removal has already started and is blocked by a prerequisite that you must complete.
Type: [NetworkScopePrincipalStateReason](API_NetworkScopePrincipalStateReason.md) object

## Errors
<a name="API_DisassociateNetworkScopePrincipal_Errors"></a>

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
<a name="API_DisassociateNetworkScopePrincipal_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/DisassociateNetworkScopePrincipal)
