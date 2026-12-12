---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-cluster-timespec.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Cluster Timespec

Specifies a point in time as seconds and nanoseconds since 1970-01-01T00:00:00Z.

## Syntax
<a name="aws-properties-dsql-cluster-timespec-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-cluster-timespec-syntax.json"></a>

```json
{
  "[Nanoseconds](#cfn-dsql-cluster-timespec-nanoseconds)" : {{Integer}},
  "[Seconds](#cfn-dsql-cluster-timespec-seconds)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-dsql-cluster-timespec-syntax.yaml"></a>

```yaml
  [Nanoseconds](#cfn-dsql-cluster-timespec-nanoseconds): {{Integer}}
  [Seconds](#cfn-dsql-cluster-timespec-seconds): {{Integer}}
```

## Properties
<a name="aws-properties-dsql-cluster-timespec-properties"></a>

`Nanoseconds`  <a name="cfn-dsql-cluster-timespec-nanoseconds"></a>
Nanoseconds to add to `Seconds`, from 0 to 999,999,999. The default is 0.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `999999999`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Seconds`  <a name="cfn-dsql-cluster-timespec-seconds"></a>
Whole seconds since 1970-01-01T00:00:00Z.
*Required*: Yes
*Type*: Integer
*Minimum*: `0`
*Maximum*: `253402300799`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
