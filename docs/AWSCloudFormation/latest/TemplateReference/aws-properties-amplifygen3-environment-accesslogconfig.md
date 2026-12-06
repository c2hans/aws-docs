---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-accesslogconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment AccessLogConfig

The access log delivery settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-accesslogconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-accesslogconfig-syntax.json"></a>

```json
{
  "[CloudWatchLogsConfig](#cfn-amplifygen3-environment-accesslogconfig-cloudwatchlogsconfig)" : {{AccessLogCloudWatchLogsConfig}},
  "[S3Config](#cfn-amplifygen3-environment-accesslogconfig-s3config)" : {{AccessLogS3Config}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-accesslogconfig-syntax.yaml"></a>

```yaml
  [CloudWatchLogsConfig](#cfn-amplifygen3-environment-accesslogconfig-cloudwatchlogsconfig): {{
    AccessLogCloudWatchLogsConfig}}
  [S3Config](#cfn-amplifygen3-environment-accesslogconfig-s3config): {{
    AccessLogS3Config}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-accesslogconfig-properties"></a>

`CloudWatchLogsConfig`  <a name="cfn-amplifygen3-environment-accesslogconfig-cloudwatchlogsconfig"></a>
The Amazon CloudWatch Logs delivery settings.
*Required*: No
*Type*: [AccessLogCloudWatchLogsConfig](aws-properties-amplifygen3-environment-accesslogcloudwatchlogsconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3Config`  <a name="cfn-amplifygen3-environment-accesslogconfig-s3config"></a>
The Amazon S3 delivery settings.
*Required*: No
*Type*: [AccessLogS3Config](aws-properties-amplifygen3-environment-accesslogs3config.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
