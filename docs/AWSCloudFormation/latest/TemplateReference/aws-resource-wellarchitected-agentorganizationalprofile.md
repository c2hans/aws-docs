---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-wellarchitected-agentorganizationalprofile.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::WellArchitected::AgentOrganizationalProfile

Creates an optimization profile scoped to an AWS Organization that defines the configuration for generating recommendations. The organization is inferred from the caller's identity, so this profile doesn't carry a single-account execution role or aggregation configuration. You can only use this resource in the AWS Organizations management account or a delegated administrator account.

## Syntax
<a name="aws-resource-wellarchitected-agentorganizationalprofile-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-wellarchitected-agentorganizationalprofile-syntax.json"></a>

```json
{
  "Type" : "AWS::WellArchitected::AgentOrganizationalProfile",
  "Properties" : {
      "[BusinessOverview](#cfn-wellarchitected-agentorganizationalprofile-businessoverview)" : {{String}},
      "[DeletionProtection](#cfn-wellarchitected-agentorganizationalprofile-deletionprotection)" : {{Boolean}},
      "[Description](#cfn-wellarchitected-agentorganizationalprofile-description)" : {{String}},
      "[DisplayName](#cfn-wellarchitected-agentorganizationalprofile-displayname)" : {{String}},
      "[Name](#cfn-wellarchitected-agentorganizationalprofile-name)" : {{String}},
      "[Pillars](#cfn-wellarchitected-agentorganizationalprofile-pillars)" : {{[ String, ... ]}},
      "[Tags](#cfn-wellarchitected-agentorganizationalprofile-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-wellarchitected-agentorganizationalprofile-syntax.yaml"></a>

```yaml
Type: AWS::WellArchitected::AgentOrganizationalProfile
Properties:
  [BusinessOverview](#cfn-wellarchitected-agentorganizationalprofile-businessoverview): {{String}}
  [DeletionProtection](#cfn-wellarchitected-agentorganizationalprofile-deletionprotection): {{Boolean}}
  [Description](#cfn-wellarchitected-agentorganizationalprofile-description): {{String}}
  [DisplayName](#cfn-wellarchitected-agentorganizationalprofile-displayname): {{String}}
  [Name](#cfn-wellarchitected-agentorganizationalprofile-name): {{String}}
  [Pillars](#cfn-wellarchitected-agentorganizationalprofile-pillars): {{
    - String}}
  [Tags](#cfn-wellarchitected-agentorganizationalprofile-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-wellarchitected-agentorganizationalprofile-properties"></a>

`BusinessOverview`  <a name="cfn-wellarchitected-agentorganizationalprofile-businessoverview"></a>
The business overview for this organizational profile.
*Required*: No
*Type*: String
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DeletionProtection`  <a name="cfn-wellarchitected-agentorganizationalprofile-deletionprotection"></a>
Indicates whether deletion protection is enabled for the organizational profile.
If you don't specify this property, deletion protection is enabled (`true`) by default. When deletion protection is enabled, you can't delete the organizational profile until you disable deletion protection.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Description`  <a name="cfn-wellarchitected-agentorganizationalprofile-description"></a>
A description of the organizational profile.
*Required*: No
*Type*: String
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DisplayName`  <a name="cfn-wellarchitected-agentorganizationalprofile-displayname"></a>
The display name of the organizational profile shown to users.
*Required*: No
*Type*: String
*Minimum*: `3`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Name`  <a name="cfn-wellarchitected-agentorganizationalprofile-name"></a>
The system name of the organizational profile.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]+$`
*Minimum*: `3`
*Maximum*: `128`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Pillars`  <a name="cfn-wellarchitected-agentorganizationalprofile-pillars"></a>
The AWS Well-Architected Tool Framework pillars associated with this organizational profile.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `5`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-wellarchitected-agentorganizationalprofile-tags"></a>
The tags associated with the organizational profile.
*Required*: No
*Type*: Array of [Tag](aws-properties-wellarchitected-agentorganizationalprofile-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-wellarchitected-agentorganizationalprofile-return-values"></a>

### Ref
<a name="aws-resource-wellarchitected-agentorganizationalprofile-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the organizational profile ARN.

### Fn::GetAtt
<a name="aws-resource-wellarchitected-agentorganizationalprofile-return-values-fn--getatt"></a>

####
<a name="aws-resource-wellarchitected-agentorganizationalprofile-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the organizational profile.

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The timestamp when the organizational profile was created.

`CreatedBy`  <a name="CreatedBy-fn::getatt"></a>
The identifier of the user or system that created this organizational profile.

`LastModifiedAt`  <a name="LastModifiedAt-fn::getatt"></a>
The timestamp when the organizational profile was last modified.

`LastModifiedBy`  <a name="LastModifiedBy-fn::getatt"></a>
The identifier of the user or system that last modified this organizational profile.
