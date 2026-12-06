---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-networkmanager-sseconnect.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkManager::SseConnect

Describes an SSE connect, which connects your transit gateways or core network to an SSE provider.

## Syntax
<a name="aws-resource-networkmanager-sseconnect-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-networkmanager-sseconnect-syntax.json"></a>

```json
{
  "Type" : "AWS::NetworkManager::SseConnect",
  "Properties" : {
      "[Description](#cfn-networkmanager-sseconnect-description)" : {{String}},
      "[SseLicenseModel](#cfn-networkmanager-sseconnect-sselicensemodel)" : {{String}},
      "[SseRegions](#cfn-networkmanager-sseconnect-sseregions)" : {{[ SseRegion, ... ]}},
      "[SseVendor](#cfn-networkmanager-sseconnect-ssevendor)" : {{String}},
      "[Tags](#cfn-networkmanager-sseconnect-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-networkmanager-sseconnect-syntax.yaml"></a>

```yaml
Type: AWS::NetworkManager::SseConnect
Properties:
  [Description](#cfn-networkmanager-sseconnect-description): {{String}}
  [SseLicenseModel](#cfn-networkmanager-sseconnect-sselicensemodel): {{String}}
  [SseRegions](#cfn-networkmanager-sseconnect-sseregions): {{
    - SseRegion}}
  [SseVendor](#cfn-networkmanager-sseconnect-ssevendor): {{String}}
  [Tags](#cfn-networkmanager-sseconnect-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-networkmanager-sseconnect-properties"></a>

`Description`  <a name="cfn-networkmanager-sseconnect-description"></a>
The description of the SSE connect.
*Required*: No
*Type*: String
*Pattern*: `^[\s\S]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SseLicenseModel`  <a name="cfn-networkmanager-sseconnect-sselicensemodel"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `BRING_YOUR_OWN_LICENSE | AWS_MARKETPLACE`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SseRegions`  <a name="cfn-networkmanager-sseconnect-sseregions"></a>
The Regions where the SSE connect peers with the SSE provider, and the peer health in each Region.
*Required*: Yes
*Type*: Array of [SseRegion](aws-properties-networkmanager-sseconnect-sseregion.md)
*Minimum*: `2`
*Maximum*: `30`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SseVendor`  <a name="cfn-networkmanager-sseconnect-ssevendor"></a>
The SSE provider.
*Required*: Yes
*Type*: String
*Allowed values*: `CISCO | PALO_ALTO | NETSKOPE | VERSA | MOCK`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-networkmanager-sseconnect-tags"></a>
The tags associated with the SSE connect.
*Required*: No
*Type*: Array of [Tag](aws-properties-networkmanager-sseconnect-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-networkmanager-sseconnect-return-values"></a>

### Ref
<a name="aws-resource-networkmanager-sseconnect-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-networkmanager-sseconnect-return-values-fn--getatt"></a>

####
<a name="aws-resource-networkmanager-sseconnect-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
Property description not available.

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The timestamp when the SSE connect was created.

`PartnerLinkStatus`  <a name="PartnerLinkStatus-fn::getatt"></a>
The status of the link between the SSE connect and your account with the SSE provider. The link status is separate from the state of the SSE connect. Link the SSE connect before you add attachments.
+ `PENDING` – Account linking is in progress.
+ `LINKED` – Account linking is complete.
+ `NOT_LINKED` – The SSE connect isn't linked to an account with the SSE provider.

`SseConnectArn`  <a name="SseConnectArn-fn::getatt"></a>
The ARN of the SSE connect.

`SseConnectId`  <a name="SseConnectId-fn::getatt"></a>
The ID of the SSE connect.

`State`  <a name="State-fn::getatt"></a>
The state of the SSE connect. Valid values:
+ `CREATING` – The SSE connect is being created.
+ `AVAILABLE` – The SSE connect is available for use.
+ `UPDATING` – An update is in progress.
+ `FAILED` – The operation didn't complete.
+ `DELETING` – The SSE connect is being deleted.
+ `DELETED` – The SSE connect was deleted.
