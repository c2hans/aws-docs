---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-inheritedauthentication.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry InheritedAuthentication

Controls how clients identify themselves when they interact with an extension.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-inheritedauthentication-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-inheritedauthentication-syntax.json"></a>

```json
{
  "[ExtensionKey](#cfn-cloudextensions-profileentry-inheritedauthentication-extensionkey)" : {{InheritedExtensionKey}},
  "[None](#cfn-cloudextensions-profileentry-inheritedauthentication-none)" : {{Boolean}},
  "[RuntimeCredentials](#cfn-cloudextensions-profileentry-inheritedauthentication-runtimecredentials)" : {{Json}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-inheritedauthentication-syntax.yaml"></a>

```yaml
  [ExtensionKey](#cfn-cloudextensions-profileentry-inheritedauthentication-extensionkey): {{
    InheritedExtensionKey}}
  [None](#cfn-cloudextensions-profileentry-inheritedauthentication-none): {{Boolean}}
  [RuntimeCredentials](#cfn-cloudextensions-profileentry-inheritedauthentication-runtimecredentials): {{Json}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-inheritedauthentication-properties"></a>

`ExtensionKey`  <a name="cfn-cloudextensions-profileentry-inheritedauthentication-extensionkey"></a>
Clients sign requests with Signature Version 4 (SigV4), using an extension key that the service issues.
*Required*: No
*Type*: [InheritedExtensionKey](aws-properties-cloudextensions-profileentry-inheritedextensionkey.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`None`  <a name="cfn-cloudextensions-profileentry-inheritedauthentication-none"></a>
Specifies whether clients can interact with the extension interface without authenticating. Without authentication, any process that can reach the local endpoint can call the extension.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RuntimeCredentials`  <a name="cfn-cloudextensions-profileentry-inheritedauthentication-runtimecredentials"></a>
Clients sign requests with AWS Signature Version 4 (SigV4), using the AWS credentials that the Cloud Extensions orchestrator gets from its environment. This is the default authentication when you don't specify one.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
