---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-authentication.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry Authentication

Controls how clients identify themselves when they interact with an extension.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-authentication-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-authentication-syntax.json"></a>

```json
{
  "[ExtensionKey](#cfn-cloudextensions-profileentry-authentication-extensionkey)" : {{ExtensionKey}},
  "[None](#cfn-cloudextensions-profileentry-authentication-none)" : {{Boolean}},
  "[RuntimeCredentials](#cfn-cloudextensions-profileentry-authentication-runtimecredentials)" : {{Json}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-authentication-syntax.yaml"></a>

```yaml
  [ExtensionKey](#cfn-cloudextensions-profileentry-authentication-extensionkey): {{
    ExtensionKey}}
  [None](#cfn-cloudextensions-profileentry-authentication-none): {{Boolean}}
  [RuntimeCredentials](#cfn-cloudextensions-profileentry-authentication-runtimecredentials): {{Json}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-authentication-properties"></a>

`ExtensionKey`  <a name="cfn-cloudextensions-profileentry-authentication-extensionkey"></a>
Clients sign requests with Signature Version 4 (SigV4), using an extension key that the service issues.
*Required*: No
*Type*: [ExtensionKey](aws-properties-cloudextensions-profileentry-extensionkey.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`None`  <a name="cfn-cloudextensions-profileentry-authentication-none"></a>
Specifies whether clients can interact with the extension interface without authenticating. Without authentication, any process that can reach the local endpoint can call the extension.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RuntimeCredentials`  <a name="cfn-cloudextensions-profileentry-authentication-runtimecredentials"></a>
Clients sign requests with AWS Signature Version 4 (SigV4), using the AWS credentials that the Cloud Extensions orchestrator gets from its environment. This is the default authentication when you don't specify one.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
