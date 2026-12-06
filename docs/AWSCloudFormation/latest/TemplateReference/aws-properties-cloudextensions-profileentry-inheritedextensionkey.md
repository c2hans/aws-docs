---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-inheritedextensionkey.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry InheritedExtensionKey

A Signature Version 4 (SigV4) key that clients use to interact with an extension interface. An extension key has an access key ID and a secret key.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-inheritedextensionkey-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-inheritedextensionkey-syntax.json"></a>

```json
{
  "[AccessKeyId](#cfn-cloudextensions-profileentry-inheritedextensionkey-accesskeyid)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-inheritedextensionkey-syntax.yaml"></a>

```yaml
  [AccessKeyId](#cfn-cloudextensions-profileentry-inheritedextensionkey-accesskeyid): {{String}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-inheritedextensionkey-properties"></a>

`AccessKeyId`  <a name="cfn-cloudextensions-profileentry-inheritedextensionkey-accesskeyid"></a>
The service-generated access key id.
*Required*: No
*Type*: String
*Pattern*: `^CXEK[A-Z0-9]{16}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
