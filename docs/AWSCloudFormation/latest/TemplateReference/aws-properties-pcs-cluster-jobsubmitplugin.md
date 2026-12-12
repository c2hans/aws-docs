---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-pcs-cluster-jobsubmitplugin.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::PCS::Cluster JobSubmitPlugin

A job submit plugin configuration, including its name, runtime language, and script source.

## Syntax
<a name="aws-properties-pcs-cluster-jobsubmitplugin-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-pcs-cluster-jobsubmitplugin-syntax.json"></a>

```json
{
  "[Name](#cfn-pcs-cluster-jobsubmitplugin-name)" : {{String}},
  "[ScriptSource](#cfn-pcs-cluster-jobsubmitplugin-scriptsource)" : {{JobSubmitScriptSource}},
  "[Type](#cfn-pcs-cluster-jobsubmitplugin-type)" : {{String}}
}
```

### YAML
<a name="aws-properties-pcs-cluster-jobsubmitplugin-syntax.yaml"></a>

```yaml
  [Name](#cfn-pcs-cluster-jobsubmitplugin-name): {{String}}
  [ScriptSource](#cfn-pcs-cluster-jobsubmitplugin-scriptsource): {{
    JobSubmitScriptSource}}
  [Type](#cfn-pcs-cluster-jobsubmitplugin-type): {{String}}
```

## Properties
<a name="aws-properties-pcs-cluster-jobsubmitplugin-properties"></a>

`Name`  <a name="cfn-pcs-cluster-jobsubmitplugin-name"></a>
A unique name for the plugin. The name can be up to 64 characters long. Valid characters are letters, numbers, underscores (`_`), and hyphens (`-`). The first character must be a letter or a number.
*Required*: Yes
*Type*: String
*Pattern*: `^[A-Za-z0-9][A-Za-z0-9_-]*$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ScriptSource`  <a name="cfn-pcs-cluster-jobsubmitplugin-scriptsource"></a>
The source location and integrity information for the script.
*Required*: Yes
*Type*: [JobSubmitScriptSource](aws-properties-pcs-cluster-jobsubmitscriptsource.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Type`  <a name="cfn-pcs-cluster-jobsubmitplugin-type"></a>
The runtime language used to execute the custom script. Valid values:
+ `STARLARK` – The script uses Starlark syntax.
*Required*: Yes
*Type*: String
*Allowed values*: `STARLARK`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
