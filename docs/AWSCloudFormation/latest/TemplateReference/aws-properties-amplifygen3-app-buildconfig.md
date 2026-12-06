---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-buildconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App BuildConfig

The build settings for an Amplify Gen 3 app.

## Syntax
<a name="aws-properties-amplifygen3-app-buildconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-buildconfig-syntax.json"></a>

```json
{
  "[BuildCommand](#cfn-amplifygen3-app-buildconfig-buildcommand)" : {{String}},
  "[InstallCommand](#cfn-amplifygen3-app-buildconfig-installcommand)" : {{String}},
  "[OutputDirectory](#cfn-amplifygen3-app-buildconfig-outputdirectory)" : {{String}},
  "[RootDirectory](#cfn-amplifygen3-app-buildconfig-rootdirectory)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-buildconfig-syntax.yaml"></a>

```yaml
  [BuildCommand](#cfn-amplifygen3-app-buildconfig-buildcommand): {{String}}
  [InstallCommand](#cfn-amplifygen3-app-buildconfig-installcommand): {{String}}
  [OutputDirectory](#cfn-amplifygen3-app-buildconfig-outputdirectory): {{String}}
  [RootDirectory](#cfn-amplifygen3-app-buildconfig-rootdirectory): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-app-buildconfig-properties"></a>

`BuildCommand`  <a name="cfn-amplifygen3-app-buildconfig-buildcommand"></a>
The command that builds the application.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`InstallCommand`  <a name="cfn-amplifygen3-app-buildconfig-installcommand"></a>
The command that installs dependencies during the build.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OutputDirectory`  <a name="cfn-amplifygen3-app-buildconfig-outputdirectory"></a>
The directory that contains the build output to deploy.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RootDirectory`  <a name="cfn-amplifygen3-app-buildconfig-rootdirectory"></a>
The directory in the repository that contains the application source.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
