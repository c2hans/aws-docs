---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-domainassociation-routing.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::DomainAssociation Routing

The routing configuration for a domain.

## Syntax
<a name="aws-properties-amplifygen3-domainassociation-routing-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-domainassociation-routing-syntax.json"></a>

```json
{
  "[Alias](#cfn-amplifygen3-domainassociation-routing-alias)" : {{AliasRouting}},
  "[Redirect](#cfn-amplifygen3-domainassociation-routing-redirect)" : {{RedirectRouting}}
}
```

### YAML
<a name="aws-properties-amplifygen3-domainassociation-routing-syntax.yaml"></a>

```yaml
  [Alias](#cfn-amplifygen3-domainassociation-routing-alias): {{
    AliasRouting}}
  [Redirect](#cfn-amplifygen3-domainassociation-routing-redirect): {{
    RedirectRouting}}
```

## Properties
<a name="aws-properties-amplifygen3-domainassociation-routing-properties"></a>

`Alias`  <a name="cfn-amplifygen3-domainassociation-routing-alias"></a>
Routes traffic for the domain to an alias.
*Required*: No
*Type*: [AliasRouting](aws-properties-amplifygen3-domainassociation-aliasrouting.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Redirect`  <a name="cfn-amplifygen3-domainassociation-routing-redirect"></a>
Redirects traffic for the domain to another URL.
*Required*: No
*Type*: [RedirectRouting](aws-properties-amplifygen3-domainassociation-redirectrouting.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
