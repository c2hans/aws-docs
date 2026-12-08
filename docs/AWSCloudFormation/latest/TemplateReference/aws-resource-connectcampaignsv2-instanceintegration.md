---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-connectcampaignsv2-instanceintegration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ConnectCampaignsV2::InstanceIntegration

Puts an integration for the Connect Customer instance.

## Syntax
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax.json"></a>

```json
{
  "Type" : "AWS::ConnectCampaignsV2::InstanceIntegration",
  "Properties" : {
      "[ConnectInstanceId](#cfn-connectcampaignsv2-instanceintegration-connectinstanceid)" : {{String}},
      "[IntegrationArn](#cfn-connectcampaignsv2-instanceintegration-integrationarn)" : {{String}},
      "[IntegrationType](#cfn-connectcampaignsv2-instanceintegration-integrationtype)" : {{String}},
      "[ObjectTypeNames](#cfn-connectcampaignsv2-instanceintegration-objecttypenames)" : {{{{{Key}}: {{Value}}, ...}}}
    }
}
```

### YAML
<a name="aws-resource-connectcampaignsv2-instanceintegration-syntax.yaml"></a>

```yaml
Type: AWS::ConnectCampaignsV2::InstanceIntegration
Properties:
  [ConnectInstanceId](#cfn-connectcampaignsv2-instanceintegration-connectinstanceid): {{String}}
  [IntegrationArn](#cfn-connectcampaignsv2-instanceintegration-integrationarn): {{String}}
  [IntegrationType](#cfn-connectcampaignsv2-instanceintegration-integrationtype): {{String}}
  [ObjectTypeNames](#cfn-connectcampaignsv2-instanceintegration-objecttypenames): {{
    {{Key}}: {{Value}}}}
```

## Properties
<a name="aws-resource-connectcampaignsv2-instanceintegration-properties"></a>

`ConnectInstanceId`  <a name="cfn-connectcampaignsv2-instanceintegration-connectinstanceid"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_\-.]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`IntegrationArn`  <a name="cfn-connectcampaignsv2-instanceintegration-integrationarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:.*$`
*Minimum*: `20`
*Maximum*: `500`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`IntegrationType`  <a name="cfn-connectcampaignsv2-instanceintegration-integrationtype"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `CUSTOMER_PROFILES | Q_CONNECT | LAMBDA`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ObjectTypeNames`  <a name="cfn-connectcampaignsv2-instanceintegration-objecttypenames"></a>
Property description not available.
*Required*: No
*Type*: Object of String
*Pattern*: `^.+$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-connectcampaignsv2-instanceintegration-return-values"></a>

### Ref
<a name="aws-resource-connectcampaignsv2-instanceintegration-return-values-ref"></a>
