---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-waflogconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App WafLogConfig

The AWS WAF log delivery settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-app-waflogconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-waflogconfig-syntax.json"></a>

```json
{
  "[CloudWatchLogsConfig](#cfn-amplifygen3-app-waflogconfig-cloudwatchlogsconfig)" : {{WafCloudWatchLogsConfig}},
  "[S3Config](#cfn-amplifygen3-app-waflogconfig-s3config)" : {{WafS3Config}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-waflogconfig-syntax.yaml"></a>

```yaml
  [CloudWatchLogsConfig](#cfn-amplifygen3-app-waflogconfig-cloudwatchlogsconfig): {{
    WafCloudWatchLogsConfig}}
  [S3Config](#cfn-amplifygen3-app-waflogconfig-s3config): {{
    WafS3Config}}
```

## Properties
<a name="aws-properties-amplifygen3-app-waflogconfig-properties"></a>

`CloudWatchLogsConfig`  <a name="cfn-amplifygen3-app-waflogconfig-cloudwatchlogsconfig"></a>
The Amazon CloudWatch Logs delivery settings.
*Required*: No
*Type*: [WafCloudWatchLogsConfig](aws-properties-amplifygen3-app-wafcloudwatchlogsconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3Config`  <a name="cfn-amplifygen3-app-waflogconfig-s3config"></a>
The Amazon S3 delivery settings.
*Required*: No
*Type*: [WafS3Config](aws-properties-amplifygen3-app-wafs3config.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
