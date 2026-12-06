---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-databaselogconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App DatabaseLogConfig

The delivery settings for an environment's database logs. Database logs contain the error, warning, and migration messages from the databases of every branch of the environment. Each destination has its own status and sampling rate.

## Syntax
<a name="aws-properties-amplifygen3-app-databaselogconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-databaselogconfig-syntax.json"></a>

```json
{
  "[CloudWatchLogsConfig](#cfn-amplifygen3-app-databaselogconfig-cloudwatchlogsconfig)" : {{DatabaseCloudWatchLogsConfig}},
  "[S3Config](#cfn-amplifygen3-app-databaselogconfig-s3config)" : {{DatabaseS3Config}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-databaselogconfig-syntax.yaml"></a>

```yaml
  [CloudWatchLogsConfig](#cfn-amplifygen3-app-databaselogconfig-cloudwatchlogsconfig): {{
    DatabaseCloudWatchLogsConfig}}
  [S3Config](#cfn-amplifygen3-app-databaselogconfig-s3config): {{
    DatabaseS3Config}}
```

## Properties
<a name="aws-properties-amplifygen3-app-databaselogconfig-properties"></a>

`CloudWatchLogsConfig`  <a name="cfn-amplifygen3-app-databaselogconfig-cloudwatchlogsconfig"></a>
The Amazon CloudWatch Logs delivery settings.
*Required*: No
*Type*: [DatabaseCloudWatchLogsConfig](aws-properties-amplifygen3-app-databasecloudwatchlogsconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3Config`  <a name="cfn-amplifygen3-app-databaselogconfig-s3config"></a>
The Amazon S3 delivery settings.
*Required*: No
*Type*: [DatabaseS3Config](aws-properties-amplifygen3-app-databases3config.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
