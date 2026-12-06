---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3tables-storagelens-storagelenstabledestination.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Tables::StorageLens StorageLensTableDestination

Configures S3 Storage Lens to export metrics to read-only Apache Iceberg tables in the AWS managed table bucket `aws-s3` in your account. This stores your metrics in a structured, queryable table format.

## Syntax
<a name="aws-properties-s3tables-storagelens-storagelenstabledestination-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3tables-storagelens-storagelenstabledestination-syntax.json"></a>

```json
{
  "[Encryption](#cfn-s3tables-storagelens-storagelenstabledestination-encryption)" : {{EncryptionConfiguration}},
  "[IsEnabled](#cfn-s3tables-storagelens-storagelenstabledestination-isenabled)" : {{Boolean}}
}
```

### YAML
<a name="aws-properties-s3tables-storagelens-storagelenstabledestination-syntax.yaml"></a>

```yaml
  [Encryption](#cfn-s3tables-storagelens-storagelenstabledestination-encryption): {{
    EncryptionConfiguration}}
  [IsEnabled](#cfn-s3tables-storagelens-storagelenstabledestination-isenabled): {{Boolean}}
```

## Properties
<a name="aws-properties-s3tables-storagelens-storagelenstabledestination-properties"></a>

`Encryption`  <a name="cfn-s3tables-storagelens-storagelenstabledestination-encryption"></a>
The server-side encryption for the tables that S3 Storage Lens exports metrics to. To use SSE-KMS, set `sseAlgorithm` to `aws:kms` and specify `kmsKeyArn`. The KMS key must be in the same Region as the configuration. After S3 Storage Lens creates the tables, you can't change their encryption.
*Required*: No
*Type*: [EncryptionConfiguration](aws-properties-s3tables-storagelens-encryptionconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsEnabled`  <a name="cfn-s3tables-storagelens-storagelenstabledestination-isenabled"></a>
Specifies whether the export to tables is enabled. When set to `true`, S3 Storage Lens exports metrics to tables in addition to any other destinations that you configure.
*Required*: Yes
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
