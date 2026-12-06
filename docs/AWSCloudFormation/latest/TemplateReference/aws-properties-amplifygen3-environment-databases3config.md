---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-databases3config.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment DatabaseS3Config

The Amazon S3 delivery settings for database logs. Amplify delivers the logs to an S3 bucket in your account.

## Syntax
<a name="aws-properties-amplifygen3-environment-databases3config-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-databases3config-syntax.json"></a>

```json
{
  "[BucketArn](#cfn-amplifygen3-environment-databases3config-bucketarn)" : {{String}},
  "[SamplingRate](#cfn-amplifygen3-environment-databases3config-samplingrate)" : {{Integer}},
  "[Status](#cfn-amplifygen3-environment-databases3config-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-databases3config-syntax.yaml"></a>

```yaml
  [BucketArn](#cfn-amplifygen3-environment-databases3config-bucketarn): {{String}}
  [SamplingRate](#cfn-amplifygen3-environment-databases3config-samplingrate): {{Integer}}
  [Status](#cfn-amplifygen3-environment-databases3config-status): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-databases3config-properties"></a>

`BucketArn`  <a name="cfn-amplifygen3-environment-databases3config-bucketarn"></a>
The Amazon Resource Name (ARN) of the S3 bucket that receives the database logs. The bucket is kept while delivery is DISABLED.
The bucket must have a bucket policy that allows the `delivery.logs.amazonaws.com` service principal to write to it. Amplify Gen 3 doesn't add this policy. For more information about the policy, see [Logs sent to Amazon S3](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-infrastructure-V2-S3.html) in the *Amazon CloudWatch Logs User Guide*.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-cn|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SamplingRate`  <a name="cfn-amplifygen3-environment-databases3config-samplingrate"></a>
The percentage of database log lines that are delivered to Amazon S3, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-amplifygen3-environment-databases3config-status"></a>
Specifies whether database logs are delivered to Amazon S3.
*Required*: Yes
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
