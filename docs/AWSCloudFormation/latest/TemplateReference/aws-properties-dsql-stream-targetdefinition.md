---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-stream-targetdefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Stream TargetDefinition

Specifies where a stream delivers its change records. The only supported destination is an Amazon Kinesis data stream.

## Syntax
<a name="aws-properties-dsql-stream-targetdefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-stream-targetdefinition-syntax.json"></a>

```json
{
  "[Kinesis](#cfn-dsql-stream-targetdefinition-kinesis)" : {{KinesisTargetDefinition}}
}
```

### YAML
<a name="aws-properties-dsql-stream-targetdefinition-syntax.yaml"></a>

```yaml
  [Kinesis](#cfn-dsql-stream-targetdefinition-kinesis): {{
    KinesisTargetDefinition}}
```

## Properties
<a name="aws-properties-dsql-stream-targetdefinition-properties"></a>

`Kinesis`  <a name="cfn-dsql-stream-targetdefinition-kinesis"></a>
The configuration for a stream that delivers to a Kinesis data stream.
*Required*: Yes
*Type*: [KinesisTargetDefinition](aws-properties-dsql-stream-kinesistargetdefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
