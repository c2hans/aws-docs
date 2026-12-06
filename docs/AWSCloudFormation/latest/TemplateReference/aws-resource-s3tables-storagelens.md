---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-s3tables-storagelens.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Tables::StorageLens

Creates a new Amazon S3 Storage Lens for Tables configuration, or replaces an existing configuration that has the same ID. A configuration reports daily metrics about how the data in your table buckets is stored, accessed, and maintained. For more information, see [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html) in the *Amazon Simple Storage Service User Guide*. For a complete list of S3 Storage Lens for Tables metrics, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html) in the *Amazon Simple Storage Service User Guide*.

The AWS Region that you send the request to becomes the configuration's home Region, and you can't change it later. You can create a configuration only in a supported home Region.

Permissions
To use this operation, you must have the following permissions:
+  `s3tables:PutStorageLensConfiguration`
+ `s3tables:TagResource` – Required if you specify `tags`.
+ `s3tables:UntagResource` – Required if the request removes tags from an existing configuration.
+ `s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` – Required if you enable `storageLensTableDestination`. S3 Storage Lens uses them to create the AWS managed table bucket `aws-s3` in your account.
+ `organizations:DescribeOrganization` and `organizations:ListAWSServiceAccessForOrganization` – Required if you specify `awsOrg`.
+ `organizations:ListDelegatedAdministrators` – Required if you specify `awsOrg` in a delegated administrator account.
+ `iam:CreateServiceLinkedRole` – Required if you specify `awsOrg` and the service-linked role `AWSServiceRoleForS3StorageLens` doesn't exist in your account.
For more information, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html) in the *Amazon Simple Storage Service User Guide*.

## Syntax
<a name="aws-resource-s3tables-storagelens-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-s3tables-storagelens-syntax.json"></a>

```json
{
  "Type" : "AWS::S3Tables::StorageLens",
  "Properties" : {
      "[AdvancedMetricsCategories](#cfn-s3tables-storagelens-advancedmetricscategories)" : {{[ String, ... ]}},
      "[AwsOrg](#cfn-s3tables-storagelens-awsorg)" : {{AwsOrg}},
      "[DataExport](#cfn-s3tables-storagelens-dataexport)" : {{DataExport}},
      "[Exclude](#cfn-s3tables-storagelens-exclude)" : {{StorageLensScope}},
      "[Include](#cfn-s3tables-storagelens-include)" : {{StorageLensScope}},
      "[IsEnabled](#cfn-s3tables-storagelens-isenabled)" : {{Boolean}},
      "[StorageLensConfigurationId](#cfn-s3tables-storagelens-storagelensconfigurationid)" : {{String}},
      "[Tags](#cfn-s3tables-storagelens-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-s3tables-storagelens-syntax.yaml"></a>

```yaml
Type: AWS::S3Tables::StorageLens
Properties:
  [AdvancedMetricsCategories](#cfn-s3tables-storagelens-advancedmetricscategories): {{
    - String}}
  [AwsOrg](#cfn-s3tables-storagelens-awsorg): {{
    AwsOrg}}
  [DataExport](#cfn-s3tables-storagelens-dataexport): {{
    DataExport}}
  [Exclude](#cfn-s3tables-storagelens-exclude): {{
    StorageLensScope}}
  [Include](#cfn-s3tables-storagelens-include): {{
    StorageLensScope}}
  [IsEnabled](#cfn-s3tables-storagelens-isenabled): {{Boolean}}
  [StorageLensConfigurationId](#cfn-s3tables-storagelens-storagelensconfigurationid): {{String}}
  [Tags](#cfn-s3tables-storagelens-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-s3tables-storagelens-properties"></a>

`AdvancedMetricsCategories`  <a name="cfn-s3tables-storagelens-advancedmetricscategories"></a>
The metrics categories that S3 Storage Lens collects advanced metrics for. Every configuration includes the basic storage metrics. Advanced metrics are optional and incur charges. To collect only the basic storage metrics, specify an empty list. Each category can appear in the list only once. Valid values:
+ `StorageMetrics` - How much data your tables store, such as meterable bytes and file counts by Apache Iceberg file type (data files, delete files, metadata files, and manifest files), and each table's maintenance settings. Specify this category to collect the advanced storage metrics in addition to the basic storage metrics.
+ `ActivityMetrics` - How your tables are accessed, such as request counts by request type, bytes uploaded and downloaded, error counts by status code, and request latency.
+ `MaintenanceMetrics` - What managed table maintenance did, such as the outcomes of compaction, unreferenced file removal, and snapshot expiration, including the files that each operation removed and any errors that occurred.
*Required*: Yes
*Type*: Array of String
*Allowed values*: `ActivityMetrics | MaintenanceMetrics | StorageMetrics`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AwsOrg`  <a name="cfn-s3tables-storagelens-awsorg"></a>
The AWS organization for an organization-level configuration. To create an organization-level configuration, you must send the request from the organization's management account or from a delegated administrator account for S3 Storage Lens, and trusted access for S3 Storage Lens must be enabled in AWS Organizations. An organization-level configuration can't include or exclude specific table buckets.
*Required*: No
*Type*: [AwsOrg](aws-properties-s3tables-storagelens-awsorg.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DataExport`  <a name="cfn-s3tables-storagelens-dataexport"></a>
The properties of your S3 Storage Lens metrics export, including the destinations, schema, and format. If you specify `dataExport`, you must specify at least one destination.
*Required*: No
*Type*: [DataExport](aws-properties-s3tables-storagelens-dataexport.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Exclude`  <a name="cfn-s3tables-storagelens-exclude"></a>
The table buckets and Regions to exclude from the configuration. You can specify `include` or `exclude`, but not both. If you specify `exclude`, it must contain at least one table bucket or Region.
*Required*: No
*Type*: [StorageLensScope](aws-properties-s3tables-storagelens-storagelensscope.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Include`  <a name="cfn-s3tables-storagelens-include"></a>
The table buckets and Regions to include in the configuration. You can specify `include` or `exclude`, but not both. If you specify `include`, it must contain at least one table bucket or Region.
*Required*: No
*Type*: [StorageLensScope](aws-properties-s3tables-storagelens-storagelensscope.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsEnabled`  <a name="cfn-s3tables-storagelens-isenabled"></a>
Specifies whether the S3 Storage Lens configuration is enabled.
*Required*: Yes
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StorageLensConfigurationId`  <a name="cfn-s3tables-storagelens-storagelensconfigurationid"></a>
The ID of the S3 Storage Lens configuration. In a `PutStorageLensConfiguration` request, it must match `storageLensId`.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9-_.]+$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-s3tables-storagelens-tags"></a>
Property description not available.
*Required*: No
*Type*: Array of [Tag](aws-properties-s3tables-storagelens-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-s3tables-storagelens-return-values"></a>

### Ref
<a name="aws-resource-s3tables-storagelens-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-s3tables-storagelens-return-values-fn--getatt"></a>

####
<a name="aws-resource-s3tables-storagelens-return-values-fn--getatt-fn--getatt"></a>

`StorageLensArn`  <a name="StorageLensArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the S3 Storage Lens configuration, such as `arn:aws:s3tables:us-east-1:111122223333:storage-lens/example-configuration`. This property is read-only. S3 Storage Lens ignores it in a `PutStorageLensConfiguration` request.
