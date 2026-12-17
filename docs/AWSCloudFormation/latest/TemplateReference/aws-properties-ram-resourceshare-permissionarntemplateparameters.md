---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ram-resourceshare-permissionarntemplateparameters.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RAM::ResourceShare PermissionArnTemplateParameters

<a name="aws-properties-ram-resourceshare-permissionarntemplateparameters-description"></a>The `PermissionArnTemplateParameters` property type specifies Property description not available. for an [AWS::RAM::ResourceShare](aws-resource-ram-resourceshare.md).

## Syntax
<a name="aws-properties-ram-resourceshare-permissionarntemplateparameters-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ram-resourceshare-permissionarntemplateparameters-syntax.json"></a>

```json
{
  "[PermissionArn](#cfn-ram-resourceshare-permissionarntemplateparameters-permissionarn)" : {{String}},
  "[PermissionTemplateParameters](#cfn-ram-resourceshare-permissionarntemplateparameters-permissiontemplateparameters)" : {{[ PermissionTemplateParameter, ... ]}}
}
```

### YAML
<a name="aws-properties-ram-resourceshare-permissionarntemplateparameters-syntax.yaml"></a>

```yaml
  [PermissionArn](#cfn-ram-resourceshare-permissionarntemplateparameters-permissionarn): {{String}}
  [PermissionTemplateParameters](#cfn-ram-resourceshare-permissionarntemplateparameters-permissiontemplateparameters): {{
    - PermissionTemplateParameter}}
```

## Properties
<a name="aws-properties-ram-resourceshare-permissionarntemplateparameters-properties"></a>

`PermissionArn`  <a name="cfn-ram-resourceshare-permissionarntemplateparameters-permissionarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PermissionTemplateParameters`  <a name="cfn-ram-resourceshare-permissionarntemplateparameters-permissiontemplateparameters"></a>
Property description not available.
*Required*: No
*Type*: Array of [PermissionTemplateParameter](aws-properties-ram-resourceshare-permissiontemplateparameter.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
