---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase AdminPasswordSourceConfiguration

The configuration of the admin password source. This is a union, so only one of the following members can be specified.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration-syntax.json"></a>

```json
{
  "[ExternalIdType](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-externalidtype)" : {{String}},
  "[IamRoleArn](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-iamrolearn)" : {{String}},
  "[SecretArn](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-secretarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration-syntax.yaml"></a>

```yaml
  [ExternalIdType](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-externalidtype): {{String}}
  [IamRoleArn](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-iamrolearn): {{String}}
  [SecretArn](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-secretarn): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration-properties"></a>

`ExternalIdType`  <a name="cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-externalidtype"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `database_ocid | compartment_ocid | tenant_ocid`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IamRoleArn`  <a name="cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-iamrolearn"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{12}:role/.+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SecretArn`  <a name="cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration-secretarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
