---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudextensions-profileentry-capabilitydefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudExtensions::ProfileEntry CapabilityDefinition

The definition of a requested capability. Exactly one member is set, which indicates the capability type.

## Syntax
<a name="aws-properties-cloudextensions-profileentry-capabilitydefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudextensions-profileentry-capabilitydefinition-syntax.json"></a>

```json
{
  "[Aws](#cfn-cloudextensions-profileentry-capabilitydefinition-aws)" : {{Aws}},
  "[Exec](#cfn-cloudextensions-profileentry-capabilitydefinition-exec)" : {{Exec}},
  "[Filesystem](#cfn-cloudextensions-profileentry-capabilitydefinition-filesystem)" : {{Filesystem}}
}
```

### YAML
<a name="aws-properties-cloudextensions-profileentry-capabilitydefinition-syntax.yaml"></a>

```yaml
  [Aws](#cfn-cloudextensions-profileentry-capabilitydefinition-aws): {{
    Aws}}
  [Exec](#cfn-cloudextensions-profileentry-capabilitydefinition-exec): {{
    Exec}}
  [Filesystem](#cfn-cloudextensions-profileentry-capabilitydefinition-filesystem): {{
    Filesystem}}
```

## Properties
<a name="aws-properties-cloudextensions-profileentry-capabilitydefinition-properties"></a>

`Aws`  <a name="cfn-cloudextensions-profileentry-capabilitydefinition-aws"></a>
Permission to call AWS service APIs.
*Required*: No
*Type*: [Aws](aws-properties-cloudextensions-profileentry-aws.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Exec`  <a name="cfn-cloudextensions-profileentry-capabilitydefinition-exec"></a>
Permission to run a host command.
*Required*: No
*Type*: [Exec](aws-properties-cloudextensions-profileentry-exec.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Filesystem`  <a name="cfn-cloudextensions-profileentry-capabilitydefinition-filesystem"></a>
Access to the host file system.
*Required*: No
*Type*: [Filesystem](aws-properties-cloudextensions-profileentry-filesystem.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
