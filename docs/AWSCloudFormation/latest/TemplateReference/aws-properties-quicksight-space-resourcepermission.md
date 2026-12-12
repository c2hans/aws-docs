---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-quicksight-space-resourcepermission.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::QuickSight::Space ResourcePermission

A permission that grants a principal access to a space.

## Syntax
<a name="aws-properties-quicksight-space-resourcepermission-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-quicksight-space-resourcepermission-syntax.json"></a>

```json
{
  "[Actions](#cfn-quicksight-space-resourcepermission-actions)" : {{[ String, ... ]}},
  "[Principal](#cfn-quicksight-space-resourcepermission-principal)" : {{String}}
}
```

### YAML
<a name="aws-properties-quicksight-space-resourcepermission-syntax.yaml"></a>

```yaml
  [Actions](#cfn-quicksight-space-resourcepermission-actions): {{
    - String}}
  [Principal](#cfn-quicksight-space-resourcepermission-principal): {{String}}
```

## Properties
<a name="aws-properties-quicksight-space-resourcepermission-properties"></a>

`Actions`  <a name="cfn-quicksight-space-resourcepermission-actions"></a>
The IAM action to grant or revoke permissions on.
A principal that you grant `quicksight:UpdateSpacePermissions` to is an owner of the space. All other principals are viewers.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `20`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Principal`  <a name="cfn-quicksight-space-resourcepermission-principal"></a>
The Amazon Resource Name (ARN) of the principal that receives the permission. This can be one of the following:
+ The ARN of an Amazon QuickSight user, in the format `arn:{{partition}}:quicksight:{{region}}:{{account-id}}:user/{{namespace}}/{{user-name}}`.
+ The ARN of an Amazon QuickSight group, in the format `arn:{{partition}}:quicksight:{{region}}:{{account-id}}:group/{{namespace}}/{{group-name}}`.
The principal must be in the same AWS account, AWS Region, and Amazon QuickSight namespace as the space.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
