---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment WafCloudWatchLogsConfig

The Amazon CloudWatch Logs delivery settings for AWS WAF logs.

## Syntax
<a name="aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig-syntax.json"></a>

```json
{
  "[LogGroupArn](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-loggrouparn)" : {{String}},
  "[SamplingRate](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-samplingrate)" : {{Integer}},
  "[Scope](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-scope)" : {{String}},
  "[Status](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig-syntax.yaml"></a>

```yaml
  [LogGroupArn](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-loggrouparn): {{String}}
  [SamplingRate](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-samplingrate): {{Integer}}
  [Scope](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-scope): {{String}}
  [Status](#cfn-amplifygen3-environment-wafcloudwatchlogsconfig-status): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-wafcloudwatchlogsconfig-properties"></a>

`LogGroupArn`  <a name="cfn-amplifygen3-environment-wafcloudwatchlogsconfig-loggrouparn"></a>
The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-cn|aws-us-gov):logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SamplingRate`  <a name="cfn-amplifygen3-environment-wafcloudwatchlogsconfig-samplingrate"></a>
The percentage of requests to log.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Scope`  <a name="cfn-amplifygen3-environment-wafcloudwatchlogsconfig-scope"></a>
The requests to log. Valid values:
+ ALL\_REQUESTS: Logs every request that AWS WAF evaluates.
+ BLOCKED\_ONLY: Logs only the requests that AWS WAF blocks.
*Required*: No
*Type*: String
*Allowed values*: `ALL_REQUESTS | BLOCKED_ONLY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-amplifygen3-environment-wafcloudwatchlogsconfig-status"></a>
Specifies whether AWS WAF logs are delivered to CloudWatch Logs.
*Required*: Yes
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
