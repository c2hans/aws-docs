---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-connectcampaignsv2-instanceonboarding.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ConnectCampaignsV2::InstanceOnboarding

<a name="aws-resource-connectcampaignsv2-instanceonboarding-description"></a>The `AWS::ConnectCampaignsV2::InstanceOnboarding` resource Property description not available. for ConnectCampaignsV2.

## Syntax
<a name="aws-resource-connectcampaignsv2-instanceonboarding-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-connectcampaignsv2-instanceonboarding-syntax.json"></a>

```json
{
  "Type" : "AWS::ConnectCampaignsV2::InstanceOnboarding",
  "Properties" : {
      "[ConnectInstanceId](#cfn-connectcampaignsv2-instanceonboarding-connectinstanceid)" : {{String}},
      "[EncryptionConfig](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig)" : {{EncryptionConfig}}
    }
}
```

### YAML
<a name="aws-resource-connectcampaignsv2-instanceonboarding-syntax.yaml"></a>

```yaml
Type: AWS::ConnectCampaignsV2::InstanceOnboarding
Properties:
  [ConnectInstanceId](#cfn-connectcampaignsv2-instanceonboarding-connectinstanceid): {{String}}
  [EncryptionConfig](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig): {{
    EncryptionConfig}}
```

## Properties
<a name="aws-resource-connectcampaignsv2-instanceonboarding-properties"></a>

`ConnectInstanceId`  <a name="cfn-connectcampaignsv2-instanceonboarding-connectinstanceid"></a>
The identifier of the Connect Customer instance. You can find the `instanceId` in the ARN of the instance.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_\-.]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`EncryptionConfig`  <a name="cfn-connectcampaignsv2-instanceonboarding-encryptionconfig"></a>
Contains the encryption configuration for an Connect Customer instance.
*Required*: Yes
*Type*: [EncryptionConfig](aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values"></a>

### Ref
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-fn--getatt"></a>

####
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-fn--getatt-fn--getatt"></a>

`ServiceLinkedRoleArn`  <a name="ServiceLinkedRoleArn-fn::getatt"></a>
Property description not available.
