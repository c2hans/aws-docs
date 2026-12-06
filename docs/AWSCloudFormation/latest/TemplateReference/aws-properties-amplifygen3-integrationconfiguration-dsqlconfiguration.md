---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration DsqlConfiguration

The configuration for an Amazon Aurora DSQL integration resource.

## Syntax
<a name="aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration-syntax.json"></a>

```json
{
  "[ClusterArn](#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-clusterarn)" : {{String}},
  "[DatabaseUser](#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-databaseuser)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration-syntax.yaml"></a>

```yaml
  [ClusterArn](#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-clusterarn): {{String}}
  [DatabaseUser](#cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-databaseuser): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration-properties"></a>

`ClusterArn`  <a name="cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-clusterarn"></a>
The Amazon Resource Name (ARN) of the Amazon Aurora DSQL cluster.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`DatabaseUser`  <a name="cfn-amplifygen3-integrationconfiguration-dsqlconfiguration-databaseuser"></a>
The database user to connect as.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `63`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
