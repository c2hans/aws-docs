---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-interface.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry Interface

Declares an HTTP interface that an extension serves to clients.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-interface-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-interface-syntax.json"></a>

```json
{
  "[Http](#cfn-cloudextensions-profileentry-interface-http)" : {{Http}},
  "[InterfaceId](#cfn-cloudextensions-profileentry-interface-interfaceid)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-interface-syntax.yaml"></a>

```yaml
  [Http](#cfn-cloudextensions-profileentry-interface-http): {{
    Http}}
  [InterfaceId](#cfn-cloudextensions-profileentry-interface-interfaceid): {{String}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-interface-properties"></a>

`Http`  <a name="cfn-cloudextensions-profileentry-interface-http"></a>
The options for an HTTP interface.
*Required*: Yes
*Type*: [Http](aws-properties-cloudextensions-profileentry-http.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`InterfaceId`  <a name="cfn-cloudextensions-profileentry-interface-interfaceid"></a>
The id of an interface the extension declares.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z]([a-zA-Z0-9]{2,31})$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
