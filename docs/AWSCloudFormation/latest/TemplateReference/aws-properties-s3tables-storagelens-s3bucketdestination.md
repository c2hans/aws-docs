---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3tables-storagelens-s3bucketdestination.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Tables::StorageLens S3BucketDestination

A general purpose bucket that S3 Storage Lens exports daily metrics files to. The bucket policy must allow S3 Storage Lens for Tables to write the export files to the bucket.

## Syntax
<a name="aws-properties-s3tables-storagelens-s3bucketdestination-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3tables-storagelens-s3bucketdestination-syntax.json"></a>

```json
{
  "[AccountId](#cfn-s3tables-storagelens-s3bucketdestination-accountid)" : {{String}},
  "[Arn](#cfn-s3tables-storagelens-s3bucketdestination-arn)" : {{String}},
  "[Encryption](#cfn-s3tables-storagelens-s3bucketdestination-encryption)" : {{EncryptionConfiguration}},
  "[Format](#cfn-s3tables-storagelens-s3bucketdestination-format)" : {{String}},
  "[OutputSchemaVersion](#cfn-s3tables-storagelens-s3bucketdestination-outputschemaversion)" : {{String}},
  "[Prefix](#cfn-s3tables-storagelens-s3bucketdestination-prefix)" : {{String}}
}
```

### YAML
<a name="aws-properties-s3tables-storagelens-s3bucketdestination-syntax.yaml"></a>

```yaml
  [AccountId](#cfn-s3tables-storagelens-s3bucketdestination-accountid): {{String}}
  [Arn](#cfn-s3tables-storagelens-s3bucketdestination-arn): {{String}}
  [Encryption](#cfn-s3tables-storagelens-s3bucketdestination-encryption): {{
    EncryptionConfiguration}}
  [Format](#cfn-s3tables-storagelens-s3bucketdestination-format): {{String}}
  [OutputSchemaVersion](#cfn-s3tables-storagelens-s3bucketdestination-outputschemaversion): {{String}}
  [Prefix](#cfn-s3tables-storagelens-s3bucketdestination-prefix): {{String}}
```

## Properties
<a name="aws-properties-s3tables-storagelens-s3bucketdestination-properties"></a>

`AccountId`  <a name="cfn-s3tables-storagelens-s3bucketdestination-accountid"></a>
The ID of the account that owns the bucket.
*Required*: Yes
*Type*: String
*Pattern*: `^[0-9]{12}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Arn`  <a name="cfn-s3tables-storagelens-s3bucketdestination-arn"></a>
The Amazon Resource Name (ARN) of the bucket, such as `arn:aws:s3:::amzn-s3-demo-bucket`.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[-a-z0-9]*:s3[a-z]*:[-a-z0-9]*:([0-9]{12})?:.+$`
*Minimum*: `12`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Encryption`  <a name="cfn-s3tables-storagelens-s3bucketdestination-encryption"></a>
The server-side encryption for the export files. To use SSE-KMS, set `sseAlgorithm` to `aws:kms` and specify `kmsKeyArn`. The KMS key must be in the same Region as the configuration.
*Required*: No
*Type*: [EncryptionConfiguration](aws-properties-s3tables-storagelens-encryptionconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Format`  <a name="cfn-s3tables-storagelens-s3bucketdestination-format"></a>
The format of the export files.
*Required*: Yes
*Type*: String
*Allowed values*: `CSV | Parquet`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OutputSchemaVersion`  <a name="cfn-s3tables-storagelens-s3bucketdestination-outputschemaversion"></a>
The schema version of the export files.
*Required*: Yes
*Type*: String
*Allowed values*: `V_1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Prefix`  <a name="cfn-s3tables-storagelens-s3bucketdestination-prefix"></a>
The prefix in the bucket where S3 Storage Lens delivers the export files.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
