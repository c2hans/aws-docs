---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-appweb.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App AppWeb

The web hosting settings for an Amplify Gen 3 app.

## Syntax
<a name="aws-properties-amplifygen3-app-appweb-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-appweb-syntax.json"></a>

```json
{
  "[BuildConfig](#cfn-amplifygen3-app-appweb-buildconfig)" : {{BuildConfig}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-appweb-syntax.yaml"></a>

```yaml
  [BuildConfig](#cfn-amplifygen3-app-appweb-buildconfig): {{
    BuildConfig}}
```

## Properties
<a name="aws-properties-amplifygen3-app-appweb-properties"></a>

`BuildConfig`  <a name="cfn-amplifygen3-app-appweb-buildconfig"></a>
The build settings.
*Required*: No
*Type*: [BuildConfig](aws-properties-amplifygen3-app-buildconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
