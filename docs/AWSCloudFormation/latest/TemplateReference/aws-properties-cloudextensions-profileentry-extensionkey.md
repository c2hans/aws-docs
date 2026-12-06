---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-extensionkey.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry ExtensionKey

A Signature Version 4 (SigV4) key that clients use to interact with an extension interface. An extension key has an access key ID and a secret key.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-extensionkey-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-extensionkey-syntax.json"></a>

```json
{
  "[AccessKeyId](#cfn-cloudextensions-profileentry-extensionkey-accesskeyid)" : {{String}},
  "[SecretKey](#cfn-cloudextensions-profileentry-extensionkey-secretkey)" : {{SecretKey}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-extensionkey-syntax.yaml"></a>

```yaml
  [AccessKeyId](#cfn-cloudextensions-profileentry-extensionkey-accesskeyid): {{String}}
  [SecretKey](#cfn-cloudextensions-profileentry-extensionkey-secretkey): {{
    SecretKey}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-extensionkey-properties"></a>

`AccessKeyId`  <a name="cfn-cloudextensions-profileentry-extensionkey-accesskeyid"></a>
The SigV4 access key ID, which the service generates. The ID is `CXEK` followed by 16 uppercase letters or digits. The service sets this value and ignores any value that you supply in a request. The access key ID stays the same when you update the profile.
*Required*: No
*Type*: String
*Pattern*: `^CXEK[A-Z0-9]{16}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SecretKey`  <a name="cfn-cloudextensions-profileentry-extensionkey-secretkey"></a>
The SigV4 secret key, which you supply inline or by reference to an AWS Secrets Manager secret. If you omit the secret key, the service generates a literal secret key. An update that doesn't supply a secret key rotates the key.
*Required*: No
*Type*: [SecretKey](aws-properties-cloudextensions-profileentry-secretkey.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
