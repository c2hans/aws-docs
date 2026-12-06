---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialproviderpool-tag.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProviderPool Tag

A key-value pair to associate with a resource.

For more information, see [Tag](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-resource-tags.html).

## Syntax
<a name="aws-properties-credentialbroker-credentialproviderpool-tag-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialproviderpool-tag-syntax.json"></a>

```json
{
  "[Key](#cfn-credentialbroker-credentialproviderpool-tag-key)" : {{String}},
  "[Value](#cfn-credentialbroker-credentialproviderpool-tag-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialproviderpool-tag-syntax.yaml"></a>

```yaml
  [Key](#cfn-credentialbroker-credentialproviderpool-tag-key): {{String}}
  [Value](#cfn-credentialbroker-credentialproviderpool-tag-value): {{String}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialproviderpool-tag-properties"></a>

`Key`  <a name="cfn-credentialbroker-credentialproviderpool-tag-key"></a>
The key name of the tag. You can specify a value that is 1 to 128 Unicode characters in length and cannot be prefixed with `aws:`.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-credentialbroker-credentialproviderpool-tag-value"></a>
The value for the tag. You can specify a value that is 0 to 256 Unicode characters in length.
*Required*: Yes
*Type*: String
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
