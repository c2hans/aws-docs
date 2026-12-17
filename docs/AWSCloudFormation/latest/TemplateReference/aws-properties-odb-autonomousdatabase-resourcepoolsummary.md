---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-resourcepoolsummary.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase ResourcePoolSummary

The configuration of a resource pool for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-resourcepoolsummary-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-resourcepoolsummary-syntax.json"></a>

```json
{
  "[IsDisabled](#cfn-odb-autonomousdatabase-resourcepoolsummary-isdisabled)" : {{Boolean}},
  "[PoolSize](#cfn-odb-autonomousdatabase-resourcepoolsummary-poolsize)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-resourcepoolsummary-syntax.yaml"></a>

```yaml
  [IsDisabled](#cfn-odb-autonomousdatabase-resourcepoolsummary-isdisabled): {{Boolean}}
  [PoolSize](#cfn-odb-autonomousdatabase-resourcepoolsummary-poolsize): {{Integer}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-resourcepoolsummary-properties"></a>

`IsDisabled`  <a name="cfn-odb-autonomousdatabase-resourcepoolsummary-isdisabled"></a>
Indicates whether the resource pool is disabled.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PoolSize`  <a name="cfn-odb-autonomousdatabase-resourcepoolsummary-poolsize"></a>
The number of Autonomous Databases that the resource pool can contain.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
