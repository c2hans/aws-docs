---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ConnectCampaignsV2::InstanceOnboarding EncryptionConfig

Contains the encryption configuration for a Connect Customer instance.

## Syntax
<a name="aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig-syntax.json"></a>

```json
{
  "[Enabled](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-enabled)" : {{Boolean}},
  "[EncryptionType](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-encryptiontype)" : {{String}},
  "[KeyArn](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-keyarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig-syntax.yaml"></a>

```yaml
  [Enabled](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-enabled): {{Boolean}}
  [EncryptionType](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-encryptiontype): {{String}}
  [KeyArn](#cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-keyarn): {{String}}
```

## Properties
<a name="aws-properties-connectcampaignsv2-instanceonboarding-encryptionconfig-properties"></a>

`Enabled`  <a name="cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-enabled"></a>
Whether to encrypt data with a customer managed key. Set to `true` to use the key that you specify in `KeyArn`, or `false` to use an AWS owned key.
*Required*: Yes
*Type*: Boolean
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`EncryptionType`  <a name="cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-encryptiontype"></a>
The type of encryption. Required when `Enabled` is `true`. The only valid value is `KMS`.
*Required*: No
*Type*: String
*Allowed values*: `KMS`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`KeyArn`  <a name="cfn-connectcampaignsv2-instanceonboarding-encryptionconfig-keyarn"></a>
The Amazon Resource Name (ARN) of the customer managed key. Required when `Enabled` is `true`. The key must be a symmetric encryption key.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `500`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
