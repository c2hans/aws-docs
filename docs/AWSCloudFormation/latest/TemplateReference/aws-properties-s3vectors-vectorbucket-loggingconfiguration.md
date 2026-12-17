---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3vectors-vectorbucket-loggingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Vectors::VectorBucket LoggingConfiguration

Describes where logs are stored and the prefix that Amazon S3 assigns to all log object keys for a vector bucket.

## Syntax
<a name="aws-properties-s3vectors-vectorbucket-loggingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3vectors-vectorbucket-loggingconfiguration-syntax.json"></a>

```json
{
  "[TargetBucket](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetbucket)" : {{String}},
  "[TargetObjectKeyFormat](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetobjectkeyformat)" : {{TargetObjectKeyFormat}},
  "[TargetPrefix](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetprefix)" : {{String}}
}
```

### YAML
<a name="aws-properties-s3vectors-vectorbucket-loggingconfiguration-syntax.yaml"></a>

```yaml
  [TargetBucket](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetbucket): {{String}}
  [TargetObjectKeyFormat](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetobjectkeyformat): {{
    TargetObjectKeyFormat}}
  [TargetPrefix](#cfn-s3vectors-vectorbucket-loggingconfiguration-targetprefix): {{String}}
```

## Properties
<a name="aws-properties-s3vectors-vectorbucket-loggingconfiguration-properties"></a>

`TargetBucket`  <a name="cfn-s3vectors-vectorbucket-loggingconfiguration-targetbucket"></a>
The name of the general purpose bucket that logs are delivered to. The bucket must be in the same AWS Region and owned by the same AWS account as the vector bucket. The bucket can't use SSE-KMS or DSSE-KMS default encryption, can't have S3 Object Lock enabled, and can't have Requester Pays enabled. S3 Vectors doesn't check for Requester Pays when you enable or update logging. If the target bucket has Requester Pays enabled, log records can't be delivered and are lost. You can deliver logs from multiple vector buckets to the same target bucket. In this case, choose a different `TargetPrefix` for each vector bucket so that you can tell their log objects apart.
*Required*: Yes
*Type*: String
*Minimum*: `3`
*Maximum*: `63`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TargetObjectKeyFormat`  <a name="cfn-s3vectors-vectorbucket-loggingconfiguration-targetobjectkeyformat"></a>
The key format of the log objects. Log object keys are always partitioned by date.
*Required*: Yes
*Type*: [TargetObjectKeyFormat](aws-properties-s3vectors-vectorbucket-targetobjectkeyformat.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TargetPrefix`  <a name="cfn-s3vectors-vectorbucket-loggingconfiguration-targetprefix"></a>
The prefix for the keys of the log objects that are delivered to the target bucket. Specify an empty string if you don't want to add a prefix. The prefix can be up to 800 bytes in UTF-8 encoding.
*Required*: Yes
*Type*: String
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
