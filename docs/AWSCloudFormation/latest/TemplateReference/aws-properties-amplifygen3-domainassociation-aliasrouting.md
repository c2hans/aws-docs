---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-domainassociation-aliasrouting.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::DomainAssociation AliasRouting

The routing settings for an alias.

## Syntax
<a name="aws-properties-amplifygen3-domainassociation-aliasrouting-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-domainassociation-aliasrouting-syntax.json"></a>

```json
{
  "[AliasArn](#cfn-amplifygen3-domainassociation-aliasrouting-aliasarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-domainassociation-aliasrouting-syntax.yaml"></a>

```yaml
  [AliasArn](#cfn-amplifygen3-domainassociation-aliasrouting-aliasarn): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-domainassociation-aliasrouting-properties"></a>

`AliasArn`  <a name="cfn-amplifygen3-domainassociation-aliasrouting-aliasarn"></a>
The Amazon Resource Name (ARN) of the alias.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
