---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-prescribedenvironment.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App PrescribedEnvironment

The configuration of one of the two environments that every AWS Amplify Gen 3 app has. Use it for the `ProductionEnvironment` and `PreviewEnvironment` properties of `AWS::AmplifyGen3::App`.

## Syntax
<a name="aws-properties-amplifygen3-app-prescribedenvironment-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-prescribedenvironment-syntax.json"></a>

```json
{
  "[Backend](#cfn-amplifygen3-app-prescribedenvironment-backend)" : {{EnvironmentBackend}},
  "[CreatedAt](#cfn-amplifygen3-app-prescribedenvironment-createdat)" : {{String}},
  "[EnvironmentArn](#cfn-amplifygen3-app-prescribedenvironment-environmentarn)" : {{String}},
  "[EnvironmentName](#cfn-amplifygen3-app-prescribedenvironment-environmentname)" : {{String}},
  "[EnvironmentRoleArn](#cfn-amplifygen3-app-prescribedenvironment-environmentrolearn)" : {{String}},
  "[EnvironmentRolePermissionMode](#cfn-amplifygen3-app-prescribedenvironment-environmentrolepermissionmode)" : {{String}},
  "[EnvironmentVariables](#cfn-amplifygen3-app-prescribedenvironment-environmentvariables)" : {{[ EnvironmentVariable, ... ]}},
  "[GradualRolloutConfig](#cfn-amplifygen3-app-prescribedenvironment-gradualrolloutconfig)" : {{GradualRolloutConfig}},
  "[NetworkConfig](#cfn-amplifygen3-app-prescribedenvironment-networkconfig)" : {{NetworkConfig}},
  "[SourceConfig](#cfn-amplifygen3-app-prescribedenvironment-sourceconfig)" : {{EnvironmentSourceConfig}},
  "[WafLogConfigs](#cfn-amplifygen3-app-prescribedenvironment-waflogconfigs)" : {{[ WafLogConfig, ... ]}},
  "[Web](#cfn-amplifygen3-app-prescribedenvironment-web)" : {{EnvironmentWeb}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-prescribedenvironment-syntax.yaml"></a>

```yaml
  [Backend](#cfn-amplifygen3-app-prescribedenvironment-backend): {{
    EnvironmentBackend}}
  [CreatedAt](#cfn-amplifygen3-app-prescribedenvironment-createdat): {{String}}
  [EnvironmentArn](#cfn-amplifygen3-app-prescribedenvironment-environmentarn): {{String}}
  [EnvironmentName](#cfn-amplifygen3-app-prescribedenvironment-environmentname): {{String}}
  [EnvironmentRoleArn](#cfn-amplifygen3-app-prescribedenvironment-environmentrolearn): {{String}}
  [EnvironmentRolePermissionMode](#cfn-amplifygen3-app-prescribedenvironment-environmentrolepermissionmode): {{String}}
  [EnvironmentVariables](#cfn-amplifygen3-app-prescribedenvironment-environmentvariables): {{
    - EnvironmentVariable}}
  [GradualRolloutConfig](#cfn-amplifygen3-app-prescribedenvironment-gradualrolloutconfig): {{
    GradualRolloutConfig}}
  [NetworkConfig](#cfn-amplifygen3-app-prescribedenvironment-networkconfig): {{
    NetworkConfig}}
  [SourceConfig](#cfn-amplifygen3-app-prescribedenvironment-sourceconfig): {{
    EnvironmentSourceConfig}}
  [WafLogConfigs](#cfn-amplifygen3-app-prescribedenvironment-waflogconfigs): {{
    - WafLogConfig}}
  [Web](#cfn-amplifygen3-app-prescribedenvironment-web): {{
    EnvironmentWeb}}
```

## Properties
<a name="aws-properties-amplifygen3-app-prescribedenvironment-properties"></a>

`Backend`  <a name="cfn-amplifygen3-app-prescribedenvironment-backend"></a>
The backend settings for the environment. Database is present only when the app has a backend. Auth is present whenever it is stored.
*Required*: No
*Type*: [EnvironmentBackend](aws-properties-amplifygen3-app-environmentbackend.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CreatedAt`  <a name="cfn-amplifygen3-app-prescribedenvironment-createdat"></a>
The time at which the environment was created. The value is in ISO-8601 format.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentArn`  <a name="cfn-amplifygen3-app-prescribedenvironment-environmentarn"></a>
The Amazon Resource Name (ARN) of the environment.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentName`  <a name="cfn-amplifygen3-app-prescribedenvironment-environmentname"></a>
The name of the environment.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `40`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentRoleArn`  <a name="cfn-amplifygen3-app-prescribedenvironment-environmentrolearn"></a>
The Amazon Resource Name (ARN) of the IAM role for the environment.
*Required*: Yes
*Type*: String
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentRolePermissionMode`  <a name="cfn-amplifygen3-app-prescribedenvironment-environmentrolepermissionmode"></a>
The permission mode for the environment's IAM role.
*Required*: No
*Type*: String
*Allowed values*: `SCOPED | FULL`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentVariables`  <a name="cfn-amplifygen3-app-prescribedenvironment-environmentvariables"></a>
The environment variables for the environment. Changes take effect at the next deployment.
*Required*: No
*Type*: Array of [EnvironmentVariable](aws-properties-amplifygen3-app-environmentvariable.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GradualRolloutConfig`  <a name="cfn-amplifygen3-app-prescribedenvironment-gradualrolloutconfig"></a>
The gradual rollout settings.
*Required*: No
*Type*: [GradualRolloutConfig](aws-properties-amplifygen3-app-gradualrolloutconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`NetworkConfig`  <a name="cfn-amplifygen3-app-prescribedenvironment-networkconfig"></a>
The VPC network configuration for the environment.
*Required*: No
*Type*: [NetworkConfig](aws-properties-amplifygen3-app-networkconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceConfig`  <a name="cfn-amplifygen3-app-prescribedenvironment-sourceconfig"></a>
The source configuration for the environment.
*Required*: No
*Type*: [EnvironmentSourceConfig](aws-properties-amplifygen3-app-environmentsourceconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WafLogConfigs`  <a name="cfn-amplifygen3-app-prescribedenvironment-waflogconfigs"></a>
A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration.
*Required*: No
*Type*: Array of [WafLogConfig](aws-properties-amplifygen3-app-waflogconfig.md)
*Minimum*: `1`
*Maximum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Web`  <a name="cfn-amplifygen3-app-prescribedenvironment-web"></a>
The web hosting settings for the environment.
*Required*: No
*Type*: [EnvironmentWeb](aws-properties-amplifygen3-app-environmentweb.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
