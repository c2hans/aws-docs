---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment DatabaseCloudWatchLogsConfig

The Amazon CloudWatch Logs delivery settings for database logs. Amplify delivers the logs to a log group that it creates in your account, named /aws/amplifygen3/app-name/environment-name/database-logs.

## Syntax
<a name="aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig-syntax.json"></a>

```json
{
  "[LogGroupArn](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-loggrouparn)" : {{String}},
  "[SamplingRate](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-samplingrate)" : {{Integer}},
  "[Status](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig-syntax.yaml"></a>

```yaml
  [LogGroupArn](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-loggrouparn): {{String}}
  [SamplingRate](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-samplingrate): {{Integer}}
  [Status](#cfn-amplifygen3-environment-databasecloudwatchlogsconfig-status): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-databasecloudwatchlogsconfig-properties"></a>

`LogGroupArn`  <a name="cfn-amplifygen3-environment-databasecloudwatchlogsconfig-loggrouparn"></a>
The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that receives the database logs. Present while delivery is ENABLED.
*Required*: No
*Type*: String
*Pattern*: `^arn:aws:logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$`
*Minimum*: `1`
*Maximum*: `1011`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SamplingRate`  <a name="cfn-amplifygen3-environment-databasecloudwatchlogsconfig-samplingrate"></a>
The percentage of database log lines that are delivered to CloudWatch Logs, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-amplifygen3-environment-databasecloudwatchlogsconfig-status"></a>
Specifies whether database logs are delivered to CloudWatch Logs.
*Required*: Yes
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
