---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-connectcampaignsv2-instanceonboarding.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ConnectCampaignsV2::InstanceOnboarding

Onboards a Connect Customer instance to outbound campaigns so that the instance can host campaigns. When you create this resource, CloudFormation starts the onboarding workflow and waits until the workflow completes. Onboarding creates a service-linked role for outbound campaigns on the instance.

**Note**
The create fails if the instance is already onboarded to outbound campaigns, or if an onboarding workflow is already in progress for the instance. If the onboarding workflow fails, the create fails and returns the onboarding failure code.
Deleting this resource removes the outbound campaigns configuration from the instance. The delete fails while the instance still has campaigns, so delete the campaigns first. If the campaigns are in the same template, set the `ConnectInstanceId` property of each `AWS::ConnectCampaignsV2::Campaign` resource with `Ref` to this resource, so that CloudFormation deletes the campaigns before it offboards the instance.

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
The encryption configuration for the Connect Customer instance. Outbound campaigns always encrypts sensitive data. To encrypt it with your own AWS KMS key, set `Enabled` to `true` and specify `EncryptionType` and `KeyArn`. AWS KMS charges apply. To encrypt it with an AWS owned key, set `Enabled` to `false`.
*Required*: Yes
*Type*: [EncryptionConfig](aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values"></a>

### Ref
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the identifier of the Connect Customer instance.

For example, `{ "Ref": "MyInstanceOnboarding" }` could return the value `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-connectcampaignsv2-instanceonboarding-return-values-fn--getatt-fn--getatt"></a>

`ServiceLinkedRoleArn`  <a name="ServiceLinkedRoleArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the service-linked role that outbound campaigns created for the Connect Customer instance.

## Examples
<a name="aws-resource-connectcampaignsv2-instanceonboarding--examples"></a>

### Onboard an instance with a customer managed key
<a name="aws-resource-connectcampaignsv2-instanceonboarding--examples--Onboard_an_instance_with_a_customer_managed_key"></a>

The following example onboards a Connect Customer instance to outbound campaigns and encrypts its data with a customer managed key.

#### YAML
<a name="aws-resource-connectcampaignsv2-instanceonboarding--examples--Onboard_an_instance_with_a_customer_managed_key--yaml"></a>

```yaml
AWSTemplateFormatVersion: 2010-09-09
Description: Onboards an instance to outbound campaigns
Parameters:
  ConnectInstanceId:
    Type: String
  KmsKeyArn:
    Type: String
Resources:
  InstanceOnboarding:
    Type: 'AWS::ConnectCampaignsV2::InstanceOnboarding'
    Properties:
      ConnectInstanceId: !Ref ConnectInstanceId
      EncryptionConfig:
        Enabled: true
        EncryptionType: KMS
        KeyArn: !Ref KmsKeyArn
Outputs:
  ServiceLinkedRoleArn:
    Value: !GetAtt InstanceOnboarding.ServiceLinkedRoleArn
```
