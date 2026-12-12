---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-stream-kinesistargetdefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Stream KinesisTargetDefinition

Specifies a Kinesis data stream target for a stream.

## Syntax
<a name="aws-properties-dsql-stream-kinesistargetdefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-stream-kinesistargetdefinition-syntax.json"></a>

```json
{
  "[RoleArn](#cfn-dsql-stream-kinesistargetdefinition-rolearn)" : {{String}},
  "[StreamArn](#cfn-dsql-stream-kinesistargetdefinition-streamarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-dsql-stream-kinesistargetdefinition-syntax.yaml"></a>

```yaml
  [RoleArn](#cfn-dsql-stream-kinesistargetdefinition-rolearn): {{String}}
  [StreamArn](#cfn-dsql-stream-kinesistargetdefinition-streamarn): {{String}}
```

## Properties
<a name="aws-properties-dsql-stream-kinesistargetdefinition-properties"></a>

`RoleArn`  <a name="cfn-dsql-stream-kinesistargetdefinition-rolearn"></a>
The Amazon Resource Name (ARN) of the IAM role that Aurora DSQL assumes to write to the Kinesis data stream. The role's trust policy must allow the `dsql.amazonaws.com` service principal to assume it. Its permissions policy must allow Aurora DSQL to write to the Kinesis data stream. For example trust and permissions policies, see [Configuring IAM](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-iam.html) in the *Amazon Aurora DSQL User Guide*.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role(/[a-zA-Z0-9+=,.@_-]+)+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`StreamArn`  <a name="cfn-dsql-stream-kinesistargetdefinition-streamarn"></a>
The ARN of the Kinesis data stream. The Kinesis data stream must be in the same AWS account and Region as the cluster. For the recommended Kinesis data stream settings, see [Getting started with CDC streams](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-setup.html) in the *Amazon Aurora DSQL User Guide*.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[a-zA-Z-]*:kinesis:[a-z0-9-]*:[0-9]{12}:stream/[a-zA-Z0-9+=,.@_/\-]+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
