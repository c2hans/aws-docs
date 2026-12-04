---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_CreateTransitGatewayRouteTableAttachment.html
---

# CreateTransitGatewayRouteTableAttachment

Creates a transit gateway route table attachment.

## Request Syntax
<a name="API_CreateTransitGatewayRouteTableAttachment_RequestSyntax"></a>

```
POST /transit-gateway-route-table-attachments HTTP/1.1
Content-type: application/json

{
   "ClientToken": "{{string}}",
   "PeeringId": "{{string}}",
   "RoutingPolicyLabel": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "TransitGatewayRouteTableArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateTransitGatewayRouteTableAttachment_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateTransitGatewayRouteTableAttachment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateTransitGatewayRouteTableAttachment_RequestSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-request-ClientToken"></a>
The client token associated with the request.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [PeeringId](#API_CreateTransitGatewayRouteTableAttachment_RequestSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-request-PeeringId"></a>
The ID of the peer for the
Type: String
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `^peering-([0-9a-f]{8,17})$`
Required: Yes

 ** [RoutingPolicyLabel](#API_CreateTransitGatewayRouteTableAttachment_RequestSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-request-RoutingPolicyLabel"></a>
The routing policy label to apply to the Transit Gateway route table attachment for traffic routing decisions.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [Tags](#API_CreateTransitGatewayRouteTableAttachment_RequestSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-request-Tags"></a>
The list of key-value tags associated with the request.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** [TransitGatewayRouteTableArn](#API_CreateTransitGatewayRouteTableAttachment_RequestSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-request-TransitGatewayRouteTableArn"></a>
The ARN of the transit gateway route table for the attachment request. For example, `"TransitGatewayRouteTableArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway-route-table/tgw-rtb-9876543210123456"`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 500.
Pattern: `[\s\S]*`
Required: Yes

## Response Syntax
<a name="API_CreateTransitGatewayRouteTableAttachment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "TransitGatewayRouteTableAttachment": {
      "Attachment": {
         "AttachmentId": "string",
         "AttachmentPolicyRuleNumber": number,
         "AttachmentType": "string",
         "CoreNetworkArn": "string",
         "CoreNetworkId": "string",
         "CreatedAt": number,
         "EdgeLocation": "string",
         "EdgeLocations": [ "string" ],
         "LastModificationErrors": [
            {
               "Code": "string",
               "Message": "string",
               "RequestId": "string",
               "ResourceArn": "string"
            }
         ],
         "NatGatewaySupport": "string",
         "NatSystemRouteSupport": boolean,
         "NetworkFunctionGroupName": "string",
         "OwnerAccountId": "string",
         "ProposedNetworkFunctionGroupChange": {
            "AttachmentPolicyRuleNumber": number,
            "NetworkFunctionGroupName": "string",
            "Tags": [
               {
                  "Key": "string",
                  "Value": "string"
               }
            ]
         },
         "ProposedSegmentChange": {
            "AttachmentPolicyRuleNumber": number,
            "SegmentName": "string",
            "Tags": [
               {
                  "Key": "string",
                  "Value": "string"
               }
            ]
         },
         "ResourceArn": "string",
         "SegmentName": "string",
         "State": "string",
         "Tags": [
            {
               "Key": "string",
               "Value": "string"
            }
         ],
         "UpdatedAt": number
      },
      "PeeringId": "string",
      "TransitGatewayRouteTableArn": "string"
   }
}
```

## Response Elements
<a name="API_CreateTransitGatewayRouteTableAttachment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [TransitGatewayRouteTableAttachment](#API_CreateTransitGatewayRouteTableAttachment_ResponseSyntax) **   <a name="networkmanager-CreateTransitGatewayRouteTableAttachment-response-TransitGatewayRouteTableAttachment"></a>
The route table associated with the create transit gateway route table attachment request.
Type: [TransitGatewayRouteTableAttachment](API_TransitGatewayRouteTableAttachment.md) object

## Errors
<a name="API_CreateTransitGatewayRouteTableAttachment_Errors"></a>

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
<a name="API_CreateTransitGatewayRouteTableAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/CreateTransitGatewayRouteTableAttachment)
