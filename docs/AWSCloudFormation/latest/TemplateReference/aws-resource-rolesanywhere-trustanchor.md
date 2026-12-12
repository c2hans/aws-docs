---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-rolesanywhere-trustanchor.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RolesAnywhere::TrustAnchor

 Creates a TrustAnchor.

## Syntax
<a name="aws-resource-rolesanywhere-trustanchor-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-rolesanywhere-trustanchor-syntax.json"></a>

```json
{
  "Type" : "AWS::RolesAnywhere::TrustAnchor",
  "Properties" : {
      "[AliasName](#cfn-rolesanywhere-trustanchor-aliasname)" : {{String}},
      "[CrlDpRevocationEnabled](#cfn-rolesanywhere-trustanchor-crldprevocationenabled)" : {{Boolean}},
      "[Enabled](#cfn-rolesanywhere-trustanchor-enabled)" : {{Boolean}},
      "[Name](#cfn-rolesanywhere-trustanchor-name)" : {{String}},
      "[NotificationSettings](#cfn-rolesanywhere-trustanchor-notificationsettings)" : {{[ NotificationSetting, ... ]}},
      "[Source](#cfn-rolesanywhere-trustanchor-source)" : {{Source}},
      "[Tags](#cfn-rolesanywhere-trustanchor-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-rolesanywhere-trustanchor-syntax.yaml"></a>

```yaml
Type: AWS::RolesAnywhere::TrustAnchor
Properties:
  [AliasName](#cfn-rolesanywhere-trustanchor-aliasname): {{String}}
  [CrlDpRevocationEnabled](#cfn-rolesanywhere-trustanchor-crldprevocationenabled): {{Boolean}}
  [Enabled](#cfn-rolesanywhere-trustanchor-enabled): {{Boolean}}
  [Name](#cfn-rolesanywhere-trustanchor-name): {{String}}
  [NotificationSettings](#cfn-rolesanywhere-trustanchor-notificationsettings): {{
    - NotificationSetting}}
  [Source](#cfn-rolesanywhere-trustanchor-source): {{
    Source}}
  [Tags](#cfn-rolesanywhere-trustanchor-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-rolesanywhere-trustanchor-properties"></a>

`AliasName`  <a name="cfn-rolesanywhere-trustanchor-aliasname"></a>
The alias of the trust anchor. Present only if the trust anchor has an alias.
*Required*: No
*Type*: String
*Pattern*: `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CrlDpRevocationEnabled`  <a name="cfn-rolesanywhere-trustanchor-crldprevocationenabled"></a>
Specifies whether the trust anchor checks certificate revocation status against CRL distribution points.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Enabled`  <a name="cfn-rolesanywhere-trustanchor-enabled"></a>
Indicates whether the trust anchor is enabled.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Name`  <a name="cfn-rolesanywhere-trustanchor-name"></a>
The name of the trust anchor.
*Required*: Yes
*Type*: String
*Pattern*: `[ a-zA-Z0-9-_]*`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`NotificationSettings`  <a name="cfn-rolesanywhere-trustanchor-notificationsettings"></a>
A list of notification settings to be associated to the trust anchor.
*Required*: No
*Type*: Array of [NotificationSetting](aws-properties-rolesanywhere-trustanchor-notificationsetting.md)
*Minimum*: `0`
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Source`  <a name="cfn-rolesanywhere-trustanchor-source"></a>
The trust anchor type and its related certificate data.
*Required*: Yes
*Type*: [Source](aws-properties-rolesanywhere-trustanchor-source.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-rolesanywhere-trustanchor-tags"></a>
The tags to attach to the trust anchor.
*Required*: No
*Type*: Array of [Tag](aws-properties-rolesanywhere-trustanchor-tag.md)
*Minimum*: `0`
*Maximum*: `200`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-rolesanywhere-trustanchor-return-values"></a>

### Ref
<a name="aws-resource-rolesanywhere-trustanchor-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns`TrustAnchorId`.

### Fn::GetAtt
<a name="aws-resource-rolesanywhere-trustanchor-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-rolesanywhere-trustanchor-return-values-fn--getatt-fn--getatt"></a>

`AliasArn`  <a name="AliasArn-fn::getatt"></a>
The alias ARN of the trust anchor, in the form `arn:partition:rolesanywhere:region:account:alias/trust-anchor/alias-name`. Present only if the trust anchor has an alias.
You can use the alias ARN in place of the resource ID or ARN in the request parameters whose descriptions say that they accept an alias ARN. Don't use the alias ARN in AWS Identity and Access Management (IAM) policies. A policy statement that names an alias ARN doesn't apply to the resource that holds the alias. Write policies with the ARN that contains the resource ID instead.

`TrustAnchorArn`  <a name="TrustAnchorArn-fn::getatt"></a>
The ARN of the trust anchor.

`TrustAnchorId`  <a name="TrustAnchorId-fn::getatt"></a>
The unique identifier of the trust anchor.
