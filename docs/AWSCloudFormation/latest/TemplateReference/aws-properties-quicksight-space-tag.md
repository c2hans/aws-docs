---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-quicksight-space-tag.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::QuickSight::Space Tag

A key-value pair to associate with the space resource.

## Syntax
<a name="aws-properties-quicksight-space-tag-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-quicksight-space-tag-syntax.json"></a>

```json
{
  "[Key](#cfn-quicksight-space-tag-key)" : {{String}},
  "[Value](#cfn-quicksight-space-tag-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-quicksight-space-tag-syntax.yaml"></a>

```yaml
  [Key](#cfn-quicksight-space-tag-key): {{String}}
  [Value](#cfn-quicksight-space-tag-value): {{String}}
```

## Properties
<a name="aws-properties-quicksight-space-tag-properties"></a>

`Key`  <a name="cfn-quicksight-space-tag-key"></a>
The key in the key-value tag pair. Tag keys are case sensitive and must be unique for the resource.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-quicksight-space-tag-value"></a>
The value in the key-value tag pair. Tag values are case sensitive and can be empty strings.
*Required*: Yes
*Type*: String
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
