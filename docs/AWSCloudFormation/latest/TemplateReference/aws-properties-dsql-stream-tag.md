---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-stream-tag.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Stream Tag

A key-value pair to apply to the stream.

## Syntax
<a name="aws-properties-dsql-stream-tag-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-stream-tag-syntax.json"></a>

```json
{
  "[Key](#cfn-dsql-stream-tag-key)" : {{String}},
  "[Value](#cfn-dsql-stream-tag-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-dsql-stream-tag-syntax.yaml"></a>

```yaml
  [Key](#cfn-dsql-stream-tag-key): {{String}}
  [Value](#cfn-dsql-stream-tag-value): {{String}}
```

## Properties
<a name="aws-properties-dsql-stream-tag-properties"></a>

`Key`  <a name="cfn-dsql-stream-tag-key"></a>
The tag key. Can be 1 to 128 characters, and can't start with `aws:`. Allowed characters are letters (A–Z, a–z), digits, spaces, and `_ . : / = + - @`.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_.:/=+\-@ ]*$`
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-dsql-stream-tag-value"></a>
The tag value. Can be 0 to 256 characters. Allowed characters are letters (A–Z, a–z), digits, spaces, and `_ . : / = + - @`.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_.:/=+\-@ ]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
