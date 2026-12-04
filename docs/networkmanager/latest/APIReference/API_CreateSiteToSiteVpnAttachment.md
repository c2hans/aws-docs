---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_CreateSiteToSiteVpnAttachment.html
---

# CreateSiteToSiteVpnAttachment

Creates an Amazon Web Services site-to-site VPN attachment on an edge location of a core network.

## Request Syntax
<a name="API_CreateSiteToSiteVpnAttachment_RequestSyntax"></a>

```
POST /site-to-site-vpn-attachments HTTP/1.1
Content-type: application/json

{
   "ClientToken": "{{string}}",
   "CoreNetworkId": "{{string}}",
   "NatGatewayRules": [
      {
         "MatchSourceCidr": "{{string}}",
         "NatCidr": "{{string}}",
         "RuleNumber": {{number}}
      }
   ],
   "NatGatewaySupport": "{{string}}",
   "NatSystemRouteSupport": {{boolean}},
   "RoutingPolicyLabel": "{{string}}",
   "Tags": [
      {
         "Key": "{{string}}",
         "Value": "{{string}}"
      }
   ],
   "VpnConnectionArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateSiteToSiteVpnAttachment_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateSiteToSiteVpnAttachment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-ClientToken"></a>
The client token associated with the request.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [CoreNetworkId](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-CoreNetworkId"></a>
The ID of a core network where you're creating a site-to-site VPN attachment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `^core-network-([0-9a-f]{8,17})$`
Required: Yes

 ** [NatGatewayRules](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-NatGatewayRules"></a>
The NAT rules for the Site-to-Site VPN attachment, up to 50 rules.
Type: Array of [NatRuleRequest](API_NatRuleRequest.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [NatGatewaySupport](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-NatGatewaySupport"></a>
Specifies whether to enable NAT gateway support on the Site-to-Site VPN attachment. To enable NAT gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is disabled. Only the core network owner can configure NAT on an attachment.
Type: String
Valid Values: `ENABLE | DISABLE`
Required: No

 ** [NatSystemRouteSupport](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-NatSystemRouteSupport"></a>
Specifies whether the core network installs system routes for the NAT CIDR blocks of the attachment's NAT rules. System routes have a route type of `SYSTEM`. NAT is applied to traffic whether or not this option is enabled. The default is `true` for VPN connections that use BGP and `false` for VPN connections that use static routing. If the VPN connection uses static routing, you must specify `false` or omit this parameter.
Type: Boolean
Required: No

 ** [RoutingPolicyLabel](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-RoutingPolicyLabel"></a>
The routing policy label to apply to the Site-to-Site VPN attachment for traffic routing decisions.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** [Tags](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-Tags"></a>
The tags associated with the request.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** [VpnConnectionArn](#API_CreateSiteToSiteVpnAttachment_RequestSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-request-VpnConnectionArn"></a>
The ARN identifying the VPN attachment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 500.
Pattern: `^arn:[^:]{1,63}:ec2:[^:]{0,63}:[^:]{0,63}:vpn-connection\/vpn-[0-9a-f]{8,17}$`
Required: Yes

## Response Syntax
<a name="API_CreateSiteToSiteVpnAttachment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "SiteToSiteVpnAttachment": {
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
      "VpnConnectionArn": "string"
   }
}
```

## Response Elements
<a name="API_CreateSiteToSiteVpnAttachment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [SiteToSiteVpnAttachment](#API_CreateSiteToSiteVpnAttachment_ResponseSyntax) **   <a name="networkmanager-CreateSiteToSiteVpnAttachment-response-SiteToSiteVpnAttachment"></a>
Details about a site-to-site VPN attachment.
Type: [SiteToSiteVpnAttachment](API_SiteToSiteVpnAttachment.md) object

## Errors
<a name="API_CreateSiteToSiteVpnAttachment_Errors"></a>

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
<a name="API_CreateSiteToSiteVpnAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/CreateSiteToSiteVpnAttachment)
