---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment AccessLogCloudWatchLogsConfig

The Amazon CloudWatch Logs delivery settings for access logs.

## Syntax
<a name="aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig-syntax.json"></a>

```json
{
  "[LogGroupArn](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-loggrouparn)" : {{String}},
  "[SamplingRate](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-samplingrate)" : {{Integer}},
  "[Status](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig-syntax.yaml"></a>

```yaml
  [LogGroupArn](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-loggrouparn): {{String}}
  [SamplingRate](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-samplingrate): {{Integer}}
  [Status](#cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-status): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig-properties"></a>

`LogGroupArn`  <a name="cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-loggrouparn"></a>
The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-cn|aws-us-gov):logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SamplingRate`  <a name="cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-samplingrate"></a>
The percentage of requests to log.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-amplifygen3-environment-accesslogcloudwatchlogsconfig-status"></a>
Specifies whether access logs are delivered to CloudWatch Logs.
*Required*: Yes
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
