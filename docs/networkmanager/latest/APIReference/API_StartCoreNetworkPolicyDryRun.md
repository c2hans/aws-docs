---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_StartCoreNetworkPolicyDryRun.html
---

# StartCoreNetworkPolicyDryRun

Starts a dry run of a core network policy version. A dry run calculates the routes that the policy version produces, without applying the policy version to your core network. Use `ListCoreNetworkDryRunRoutes` to compare these routes to the current routes of your core network.

The dry run is in the `PENDING` state when it starts, and changes to `AVAILABLE` when its results are ready. To check the state of a dry run, call `GetCoreNetworkPolicy` and check the `DryRunState` of the policy version.

## Request Syntax
<a name="API_StartCoreNetworkPolicyDryRun_RequestSyntax"></a>

```
POST /core-networks/{{coreNetworkId}}/core-network-policy-versions/{{policyVersionId}}/dry-run HTTP/1.1
Content-type: application/json

{
   "ClientToken": "{{string}}"
}
```

## URI Request Parameters
<a name="API_StartCoreNetworkPolicyDryRun_RequestParameters"></a>

The request uses the following URI parameters.

 ** [coreNetworkId](#API_StartCoreNetworkPolicyDryRun_RequestSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-request-uri-CoreNetworkId"></a>
The ID of the core network.
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `^core-network-([0-9a-f]{8,17})$`
Required: Yes

 ** [policyVersionId](#API_StartCoreNetworkPolicyDryRun_RequestSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-request-uri-PolicyVersionId"></a>
The ID of the policy version for which to start the dry run.
Required: Yes

## Request Body
<a name="API_StartCoreNetworkPolicyDryRun_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_StartCoreNetworkPolicyDryRun_RequestSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If a dry run is already in the `PENDING` state for the policy version, the service returns the current `DryRunState` of that dry run and doesn't start another dry run.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

## Response Syntax
<a name="API_StartCoreNetworkPolicyDryRun_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "CoreNetworkId": "string",
   "DryRunState": "string",
   "PolicyVersionId": number
}
```

## Response Elements
<a name="API_StartCoreNetworkPolicyDryRun_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CoreNetworkId](#API_StartCoreNetworkPolicyDryRun_ResponseSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-response-CoreNetworkId"></a>
The ID of the core network.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `^core-network-([0-9a-f]{8,17})$`

 ** [DryRunState](#API_StartCoreNetworkPolicyDryRun_ResponseSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-response-DryRunState"></a>
The state of the dry run.
Type: String
Valid Values: `PENDING | AVAILABLE | STALE | FAILED`

 ** [PolicyVersionId](#API_StartCoreNetworkPolicyDryRun_ResponseSyntax) **   <a name="networkmanager-StartCoreNetworkPolicyDryRun-response-PolicyVersionId"></a>
The ID of the policy version.
Type: Integer

## Errors
<a name="API_StartCoreNetworkPolicyDryRun_Errors"></a>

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
<a name="API_StartCoreNetworkPolicyDryRun_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/StartCoreNetworkPolicyDryRun)
