---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase AwsEncryptionKeyConfiguration

The configuration of the AWS Key Management Service (KMS) encryption key used for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration-syntax.json"></a>

```json
{
  "[ExternalIdType](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-externalidtype)" : {{String}},
  "[IamRoleArn](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-iamrolearn)" : {{String}},
  "[KmsKeyId](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-kmskeyid)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration-syntax.yaml"></a>

```yaml
  [ExternalIdType](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-externalidtype): {{String}}
  [IamRoleArn](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-iamrolearn): {{String}}
  [KmsKeyId](#cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-kmskeyid): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration-properties"></a>

`ExternalIdType`  <a name="cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-externalidtype"></a>
The type of external identifier associated with the encryption key.
*Required*: No
*Type*: String
*Allowed values*: `database_ocid | compartment_ocid | tenant_ocid`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IamRoleArn`  <a name="cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-iamrolearn"></a>
The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants access to the KMS key.
*Required*: No
*Type*: String
*Pattern*: `^arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`KmsKeyId`  <a name="cfn-odb-autonomousdatabase-awsencryptionkeyconfiguration-kmskeyid"></a>
The identifier or ARN of the AWS KMS key used for encryption.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_:./-]+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
