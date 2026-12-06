---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-gitsource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment GitSource

The Git source settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-gitsource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-gitsource-syntax.json"></a>

```json
{
  "[BranchMatchPatterns](#cfn-amplifygen3-environment-gitsource-branchmatchpatterns)" : {{[ String, ... ]}},
  "[DeploymentTriggerEvents](#cfn-amplifygen3-environment-gitsource-deploymenttriggerevents)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-gitsource-syntax.yaml"></a>

```yaml
  [BranchMatchPatterns](#cfn-amplifygen3-environment-gitsource-branchmatchpatterns): {{
    - String}}
  [DeploymentTriggerEvents](#cfn-amplifygen3-environment-gitsource-deploymenttriggerevents): {{
    - String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-gitsource-properties"></a>

`BranchMatchPatterns`  <a name="cfn-amplifygen3-environment-gitsource-branchmatchpatterns"></a>
The branch name patterns that trigger a deployment.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `256 | 50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DeploymentTriggerEvents`  <a name="cfn-amplifygen3-environment-gitsource-deploymenttriggerevents"></a>
The Git events that trigger a deployment.
*Required*: No
*Type*: Array of String
*Allowed values*: `PUSH | PULL_REQUEST | FORK_PULL_REQUEST`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
