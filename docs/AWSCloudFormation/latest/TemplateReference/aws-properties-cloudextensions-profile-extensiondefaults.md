---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profile-extensiondefaults.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::Profile ExtensionDefaults

The default settings for the profile entries in a profile.

## Syntax
<a name="aws-properties-cloudextensions-profile-extensiondefaults-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profile-extensiondefaults-syntax.json"></a>

```json
{
  "[ExecutionRole](#cfn-cloudextensions-profile-extensiondefaults-executionrole)" : {{String}},
  "[InterfaceDefaults](#cfn-cloudextensions-profile-extensiondefaults-interfacedefaults)" : {{InterfaceDefaults}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profile-extensiondefaults-syntax.yaml"></a>

```yaml
  [ExecutionRole](#cfn-cloudextensions-profile-extensiondefaults-executionrole): {{String}}
  [InterfaceDefaults](#cfn-cloudextensions-profile-extensiondefaults-interfacedefaults): {{
    InterfaceDefaults}}
```

## Properties
<a name="aws-properties-cloudextensions-profile-extensiondefaults-properties"></a>

`ExecutionRole`  <a name="cfn-cloudextensions-profile-extensiondefaults-executionrole"></a>
The ARN of the IAM role that an extension assumes when it calls AWS services. The principal of the Cloud Extensions orchestrator must be able to assume the role. In an update, an empty string removes the default role.
*Required*: No
*Type*: String
*Pattern*: `^arn:[a-z0-9-]+:iam:[a-z0-9-]*:[0-9]{0,12}:role/[a-zA-Z0-9/_+=,.@-]+$`
*Minimum*: `20`
*Maximum*: `1011`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`InterfaceDefaults`  <a name="cfn-cloudextensions-profile-extensiondefaults-interfacedefaults"></a>
The default options for the interfaces of the extensions in this profile, by interface type.
*Required*: No
*Type*: [InterfaceDefaults](aws-properties-cloudextensions-profile-interfacedefaults.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
