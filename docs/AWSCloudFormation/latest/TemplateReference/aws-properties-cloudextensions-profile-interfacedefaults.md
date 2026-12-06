---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profile-interfacedefaults.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::Profile InterfaceDefaults

The default interface options, with one member for each interface type. Each member applies to every interface of that type, unless the profile entry sets the same option in the options for that interface.

## Syntax
<a name="aws-properties-cloudextensions-profile-interfacedefaults-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profile-interfacedefaults-syntax.json"></a>

```json
{
  "[Http](#cfn-cloudextensions-profile-interfacedefaults-http)" : {{Http}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profile-interfacedefaults-syntax.yaml"></a>

```yaml
  [Http](#cfn-cloudextensions-profile-interfacedefaults-http): {{
    Http}}
```

## Properties
<a name="aws-properties-cloudextensions-profile-interfacedefaults-properties"></a>

`Http`  <a name="cfn-cloudextensions-profile-interfacedefaults-http"></a>
The default options for HTTP interfaces.
*Required*: No
*Type*: [Http](aws-properties-cloudextensions-profile-http.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
