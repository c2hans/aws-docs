---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cases-layout-fielditem.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Cases::Layout FieldItem

Object for field related information. In a request, identify the field by `id` or `name`.

## Syntax
<a name="aws-properties-cases-layout-fielditem-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cases-layout-fielditem-syntax.json"></a>

```json
{
  "[Id](#cfn-cases-layout-fielditem-id)" : {{String}}
}
```

### YAML
<a name="aws-properties-cases-layout-fielditem-syntax.yaml"></a>

```yaml
  [Id](#cfn-cases-layout-fielditem-id): {{String}}
```

## Properties
<a name="aws-properties-cases-layout-fielditem-properties"></a>

`Id`  <a name="cfn-cases-layout-fielditem-id"></a>
Unique identifier of a field. In a request, provide `id` or `name`, not both.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `500`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
