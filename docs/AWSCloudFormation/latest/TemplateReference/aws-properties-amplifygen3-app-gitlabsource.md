---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-gitlabsource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App GitLabSource

The GitLab source repository settings for an Amplify Gen 3 app.

## Syntax
<a name="aws-properties-amplifygen3-app-gitlabsource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-gitlabsource-syntax.json"></a>

```json
{
  "[Owner](#cfn-amplifygen3-app-gitlabsource-owner)" : {{String}},
  "[ProductionBranch](#cfn-amplifygen3-app-gitlabsource-productionbranch)" : {{String}},
  "[RepositoryUrl](#cfn-amplifygen3-app-gitlabsource-repositoryurl)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-gitlabsource-syntax.yaml"></a>

```yaml
  [Owner](#cfn-amplifygen3-app-gitlabsource-owner): {{String}}
  [ProductionBranch](#cfn-amplifygen3-app-gitlabsource-productionbranch): {{String}}
  [RepositoryUrl](#cfn-amplifygen3-app-gitlabsource-repositoryurl): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-app-gitlabsource-properties"></a>

`Owner`  <a name="cfn-amplifygen3-app-gitlabsource-owner"></a>
The owner of the repository in the Git provider.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9._-]+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ProductionBranch`  <a name="cfn-amplifygen3-app-gitlabsource-productionbranch"></a>
The name of the production branch. AWS Amplify Gen 3 uses it only when it creates the app, to set the branches that the production and preview environments deploy. To change the branches that an environment deploys later, update the environment's `SourceConfig`.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RepositoryUrl`  <a name="cfn-amplifygen3-app-gitlabsource-repositoryurl"></a>
The URL of the source repository.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
