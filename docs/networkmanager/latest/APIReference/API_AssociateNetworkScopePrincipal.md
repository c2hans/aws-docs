---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_AssociateNetworkScopePrincipal.html
---

# AssociateNetworkScopePrincipal

Associates an AWS account with a network scope as a principal. The network scope must be in the `AVAILABLE` state, and the account can't already be a principal of the network scope in any state. To associate a principal again, disassociate it and wait until `ListNetworkScopePrincipals` no longer returns it. The principal is returned in a transitional state. To track it, call `ListNetworkScopePrincipals`. An association becomes `ASSOCIATED` or `FAILED`. A disassociated principal is removed and is no longer returned.

## Request Syntax
<a name="API_AssociateNetworkScopePrincipal_RequestSyntax"></a>

```
POST /network-scopes/{{networkScopeId}}/principals HTTP/1.1
Content-type: application/json

{
   "Principal": "{{string}}"
}
```

## URI Request Parameters
<a name="API_AssociateNetworkScopePrincipal_RequestParameters"></a>

The request uses the following URI parameters.

 ** [networkScopeId](#API_AssociateNetworkScopePrincipal_RequestSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-request-uri-NetworkScopeId"></a>
The ID of the network scope to associate the principal with.
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

## Request Body
<a name="API_AssociateNetworkScopePrincipal_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Principal](#API_AssociateNetworkScopePrincipal_RequestSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-request-Principal"></a>
The 12-digit ID of the AWS account to associate with the network scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `[\s\S]*`
Required: Yes

## Response Syntax
<a name="API_AssociateNetworkScopePrincipal_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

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
```

## Response Elements
<a name="API_AssociateNetworkScopePrincipal_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NetworkScopeId](#API_AssociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-response-NetworkScopeId"></a>
The ID of the network scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`

 ** [Principal](#API_AssociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-response-Principal"></a>
The principal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `[\s\S]*`

 ** [PrincipalRegions](#API_AssociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-response-PrincipalRegions"></a>
The AWS Regions of the network scope. A principal always has all of the Regions of the network scope. To see whether the account is covered in each Region, call `ListNetworkScopePrincipals`.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`

 ** [State](#API_AssociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-response-State"></a>
The state of the principal, which is `ASSOCIATING` while the association is being applied.
Type: String
Valid Values: `ASSOCIATING | ASSOCIATED | FAILED | DISASSOCIATING | DISASSOCIATED | INACTIVE`

 ** [StateReason](#API_AssociateNetworkScopePrincipal_ResponseSyntax) **   <a name="networkmanager-AssociateNetworkScopePrincipal-response-StateReason"></a>
The reason for the current state of the principal, if a reason applies.
Type: [NetworkScopePrincipalStateReason](API_NetworkScopePrincipalStateReason.md) object

## Errors
<a name="API_AssociateNetworkScopePrincipal_Errors"></a>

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

 ** ServiceQuotaExceededException **
A service limit was exceeded.
 ** LimitCode **
The limit code.
 ** Message **
The error message.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
 ** ServiceCode **
The service code.
HTTP Status Code: 402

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
<a name="API_AssociateNetworkScopePrincipal_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/AssociateNetworkScopePrincipal)
