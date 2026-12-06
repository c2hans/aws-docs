---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-networkmanager-sseconnecttransitgatewayattachment.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkManager::SseConnectTransitGatewayAttachment

Describes an attachment between an SSE connect and a transit gateway.

## Syntax
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-syntax.json"></a>

```json
{
  "Type" : "AWS::NetworkManager::SseConnectTransitGatewayAttachment",
  "Properties" : {
      "[SseConnectId](#cfn-networkmanager-sseconnecttransitgatewayattachment-sseconnectid)" : {{String}},
      "[Tags](#cfn-networkmanager-sseconnecttransitgatewayattachment-tags)" : {{[ Tag, ... ]}},
      "[TransitGatewayArn](#cfn-networkmanager-sseconnecttransitgatewayattachment-transitgatewayarn)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-syntax.yaml"></a>

```yaml
Type: AWS::NetworkManager::SseConnectTransitGatewayAttachment
Properties:
  [SseConnectId](#cfn-networkmanager-sseconnecttransitgatewayattachment-sseconnectid): {{String}}
  [Tags](#cfn-networkmanager-sseconnecttransitgatewayattachment-tags): {{
    - Tag}}
  [TransitGatewayArn](#cfn-networkmanager-sseconnecttransitgatewayattachment-transitgatewayarn): {{String}}
```

## Properties
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-properties"></a>

`SseConnectId`  <a name="cfn-networkmanager-sseconnecttransitgatewayattachment-sseconnectid"></a>
The ID of the SSE connect.
*Required*: Yes
*Type*: String
*Pattern*: `^sse-connect-[0-9a-f]{8,17}$`
*Minimum*: `1`
*Maximum*: `50`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-networkmanager-sseconnecttransitgatewayattachment-tags"></a>
The tags associated with the attachment.
*Required*: No
*Type*: Array of [Tag](aws-properties-networkmanager-sseconnecttransitgatewayattachment-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TransitGatewayArn`  <a name="cfn-networkmanager-sseconnecttransitgatewayattachment-transitgatewayarn"></a>
The ARN of the transit gateway.
*Required*: Yes
*Type*: String
*Pattern*: `^[\s\S]*$`
*Minimum*: `0`
*Maximum*: `500`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-return-values"></a>

### Ref
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-return-values-fn--getatt"></a>

####
<a name="aws-resource-networkmanager-sseconnecttransitgatewayattachment-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
Property description not available.

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The timestamp when the attachment was created.

`OwnerAccountId`  <a name="OwnerAccountId-fn::getatt"></a>
The ID of the account that owns the attachment.

`SseConnectTransitGatewayAttachmentArn`  <a name="SseConnectTransitGatewayAttachmentArn-fn::getatt"></a>
The ARN of the SSE connect transit gateway attachment.

`SseConnectTransitGatewayAttachmentId`  <a name="SseConnectTransitGatewayAttachmentId-fn::getatt"></a>
The ID of the SSE connect transit gateway attachment.

`State`  <a name="State-fn::getatt"></a>
The state of the attachment. Valid values:
+ `CREATING` – The attachment is being created.
+ `PENDING_ATTACHMENT_ACCEPTANCE` – The transit gateway owner must accept the attachment.
+ `AVAILABLE` – The attachment is available for routing.
+ `UPDATING` – An update is in progress.
+ `FAILED` – The attachment couldn't be created or updated.
+ `REJECTED` – The transit gateway owner rejected the attachment.
+ `DELETING` – The attachment is being deleted.
+ `DELETED` – The attachment was deleted.

`TransitGatewayAttachmentId`  <a name="TransitGatewayAttachmentId-fn::getatt"></a>
The ID of the underlying transit gateway attachment. Use this ID to accept or reject the attachment and to configure transit gateway route table association and propagation.

`UpdatedAt`  <a name="UpdatedAt-fn::getatt"></a>
The timestamp when the attachment was last updated.
