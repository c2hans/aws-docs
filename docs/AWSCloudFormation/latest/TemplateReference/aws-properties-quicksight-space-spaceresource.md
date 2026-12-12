---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-quicksight-space-spaceresource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::QuickSight::Space SpaceResource

An Amazon QuickSight resource in the space.

## Syntax
<a name="aws-properties-quicksight-space-spaceresource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-quicksight-space-spaceresource-syntax.json"></a>

```json
{
  "[ResourceArn](#cfn-quicksight-space-spaceresource-resourcearn)" : {{String}},
  "[ResourceType](#cfn-quicksight-space-spaceresource-resourcetype)" : {{String}}
}
```

### YAML
<a name="aws-properties-quicksight-space-spaceresource-syntax.yaml"></a>

```yaml
  [ResourceArn](#cfn-quicksight-space-spaceresource-resourcearn): {{String}}
  [ResourceType](#cfn-quicksight-space-spaceresource-resourcetype): {{String}}
```

## Properties
<a name="aws-properties-quicksight-space-spaceresource-properties"></a>

`ResourceArn`  <a name="cfn-quicksight-space-spaceresource-resourcearn"></a>
The Amazon Resource Name (ARN) of the Amazon QuickSight resource. The ARN must identify a resource of the type that you specify in `ResourceType`, and that resource must be in the same AWS account and AWS Region as the space.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourceType`  <a name="cfn-quicksight-space-spaceresource-resourcetype"></a>
The type of Amazon QuickSight resource. Valid values:
+ `TOPIC` — A QuickSight topic.
+ `DASHBOARD` — A QuickSight dashboard.
+ `KNOWLEDGE_BASE` — A QuickSight knowledge base.
+ `ACTION_CONNECTOR` — A QuickSight action connector.
+ `DATA_SET` — A QuickSight dataset.
*Required*: Yes
*Type*: String
*Allowed values*: `TOPIC | DASHBOARD | KNOWLEDGE_BASE | ACTION_CONNECTOR | DATA_SET`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
