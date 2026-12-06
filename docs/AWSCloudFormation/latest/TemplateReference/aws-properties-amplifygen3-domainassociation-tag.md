---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-domainassociation-tag.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::DomainAssociation Tag

A key-value pair to associate with a resource.

## Syntax
<a name="aws-properties-amplifygen3-domainassociation-tag-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-domainassociation-tag-syntax.json"></a>

```json
{
  "[Key](#cfn-amplifygen3-domainassociation-tag-key)" : {{String}},
  "[Value](#cfn-amplifygen3-domainassociation-tag-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-domainassociation-tag-syntax.yaml"></a>

```yaml
  [Key](#cfn-amplifygen3-domainassociation-tag-key): {{String}}
  [Value](#cfn-amplifygen3-domainassociation-tag-value): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-domainassociation-tag-properties"></a>

`Key`  <a name="cfn-amplifygen3-domainassociation-tag-key"></a>
The key name of the tag. You can specify a value that is 1 to 128 Unicode characters in length and can't be prefixed with `aws:`.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9 _\.:\/=+\-@]+$`
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-amplifygen3-domainassociation-tag-value"></a>
The value for the tag. You can specify a value that is 0 to 256 Unicode characters in length.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9 _\.:\/=+\-@]*$`
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
