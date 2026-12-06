---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-domainassociation-redirectrouting.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::DomainAssociation RedirectRouting

The redirect settings for a domain.

## Syntax
<a name="aws-properties-amplifygen3-domainassociation-redirectrouting-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-domainassociation-redirectrouting-syntax.json"></a>

```json
{
  "[StatusCode](#cfn-amplifygen3-domainassociation-redirectrouting-statuscode)" : {{String}},
  "[TargetUrl](#cfn-amplifygen3-domainassociation-redirectrouting-targeturl)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-domainassociation-redirectrouting-syntax.yaml"></a>

```yaml
  [StatusCode](#cfn-amplifygen3-domainassociation-redirectrouting-statuscode): {{String}}
  [TargetUrl](#cfn-amplifygen3-domainassociation-redirectrouting-targeturl): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-domainassociation-redirectrouting-properties"></a>

`StatusCode`  <a name="cfn-amplifygen3-domainassociation-redirectrouting-statuscode"></a>
The HTTP status code to return for the redirect.
*Required*: Yes
*Type*: String
*Allowed values*: `HTTP_301 | HTTP_302 | HTTP_307 | HTTP_308`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TargetUrl`  <a name="cfn-amplifygen3-domainassociation-redirectrouting-targeturl"></a>
The URL to redirect requests to.
*Required*: Yes
*Type*: String
*Pattern*: `^https://.*$`
*Minimum*: `8`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
