---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase EncryptionKeyConfiguration

The configuration of the encryption key used for an Autonomous Database. This is a union, so only one of the following members can be specified.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration-syntax.json"></a>

```json
{
  "[AwsEncryptionKey](#cfn-odb-autonomousdatabase-encryptionkeyconfiguration-awsencryptionkey)" : {{AwsEncryptionKeyConfiguration}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration-syntax.yaml"></a>

```yaml
  [AwsEncryptionKey](#cfn-odb-autonomousdatabase-encryptionkeyconfiguration-awsencryptionkey): {{
    AwsEncryptionKeyConfiguration}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration-properties"></a>

`AwsEncryptionKey`  <a name="cfn-odb-autonomousdatabase-encryptionkeyconfiguration-awsencryptionkey"></a>
The configuration of the AWS Key Management Service (KMS) encryption key.
*Required*: No
*Type*: [AwsEncryptionKeyConfiguration](aws-properties-odb-autonomousdatabase-awsencryptionkeyconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
