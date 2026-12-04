---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_RegisterTransitGateway.html
---

# RegisterTransitGateway

Registers a transit gateway in your global network. Not all Regions support transit gateways for global networks. For a list of the supported Regions, see [Region Availability](https://docs.aws.amazon.com/network-manager/latest/tgwnm/what-are-global-networks.html#nm-available-regions) in the * AWS Transit Gateways for Global Networks User Guide*. The transit gateway can be in any of the supported AWS Regions, but it must be owned by the same AWS account that owns the global network. You cannot register a transit gateway in more than one global network.

## Request Syntax
<a name="API_RegisterTransitGateway_RequestSyntax"></a>

```
POST /global-networks/{{globalNetworkId}}/transit-gateway-registrations HTTP/1.1
Content-type: application/json

{
   "TransitGatewayArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_RegisterTransitGateway_RequestParameters"></a>

The request uses the following URI parameters.

 ** [globalNetworkId](#API_RegisterTransitGateway_RequestSyntax) **   <a name="networkmanager-RegisterTransitGateway-request-uri-GlobalNetworkId"></a>
The ID of the global network.
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

## Request Body
<a name="API_RegisterTransitGateway_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [TransitGatewayArn](#API_RegisterTransitGateway_RequestSyntax) **   <a name="networkmanager-RegisterTransitGateway-request-TransitGatewayArn"></a>
The Amazon Resource Name (ARN) of the transit gateway.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 500.
Pattern: `[\s\S]*`
Required: Yes

## Response Syntax
<a name="API_RegisterTransitGateway_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "TransitGatewayRegistration": {
      "GlobalNetworkId": "string",
      "State": {
         "Code": "string",
         "Message": "string"
      },
      "TransitGatewayArn": "string"
   }
}
```

## Response Elements
<a name="API_RegisterTransitGateway_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [TransitGatewayRegistration](#API_RegisterTransitGateway_ResponseSyntax) **   <a name="networkmanager-RegisterTransitGateway-response-TransitGatewayRegistration"></a>
Information about the transit gateway registration.
Type: [TransitGatewayRegistration](API_TransitGatewayRegistration.md) object

## Errors
<a name="API_RegisterTransitGateway_Errors"></a>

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
<a name="API_RegisterTransitGateway_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/RegisterTransitGateway)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/RegisterTransitGateway)
