---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_StorageLensConfiguration.html
---

# StorageLensConfiguration

An Amazon S3 Storage Lens for Tables configuration.

## Contents
<a name="API_s3Buckets_StorageLensConfiguration_Contents"></a>

 ** advancedMetricsCategories **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-advancedMetricsCategories"></a>
The metrics categories that S3 Storage Lens collects advanced metrics for. Every configuration includes the basic storage metrics. Advanced metrics are optional and incur charges. To collect only the basic storage metrics, specify an empty list. Each category can appear in the list only once. Valid values:
+  `StorageMetrics` - How much data your tables store, such as meterable bytes and file counts by Apache Iceberg file type (data files, delete files, metadata files, and manifest files), and each table's maintenance settings. Specify this category to collect the advanced storage metrics in addition to the basic storage metrics.
+  `ActivityMetrics` - How your tables are accessed, such as request counts by request type, bytes uploaded and downloaded, error counts by status code, and request latency.
+  `MaintenanceMetrics` - What managed table maintenance did, such as the outcomes of compaction, unreferenced file removal, and snapshot expiration, including the files that each operation removed and any errors that occurred.
Type: Array of strings
Valid Values: `ActivityMetrics | MaintenanceMetrics | StorageMetrics`
Required: Yes

 ** id **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-id"></a>
The ID of the S3 Storage Lens configuration. In a `PutStorageLensConfiguration` request, it must match `storageLensId`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9-_.]+`
Required: Yes

 ** isEnabled **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-isEnabled"></a>
Specifies whether the S3 Storage Lens configuration is enabled.
Type: Boolean
Required: Yes

 ** awsOrg **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-awsOrg"></a>
The AWS organization for an organization-level configuration. To create an organization-level configuration, you must send the request from the organization's management account or from a delegated administrator account for S3 Storage Lens, and trusted access for S3 Storage Lens must be enabled in AWS Organizations. An organization-level configuration can't include or exclude specific table buckets.
Type: [StorageLensAwsOrg](API_s3Buckets_StorageLensAwsOrg.md) object
Required: No

 ** dataExport **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-dataExport"></a>
The properties of your S3 Storage Lens metrics export, including the destinations, schema, and format. If you specify `dataExport`, you must specify at least one destination.
Type: [StorageLensDataExport](API_s3Buckets_StorageLensDataExport.md) object
Required: No

 ** exclude **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-exclude"></a>
The table buckets and Regions to exclude from the configuration. You can specify `include` or `exclude`, but not both. If you specify `exclude`, it must contain at least one table bucket or Region.
Type: [StorageLensScope](API_s3Buckets_StorageLensScope.md) object
Required: No

 ** include **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-include"></a>
The table buckets and Regions to include in the configuration. You can specify `include` or `exclude`, but not both. If you specify `include`, it must contain at least one table bucket or Region.
Type: [StorageLensScope](API_s3Buckets_StorageLensScope.md) object
Required: No

 ** storageLensArn **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfiguration-storageLensArn"></a>
The Amazon Resource Name (ARN) of the S3 Storage Lens configuration, such as `arn:aws:s3tables:us-east-1:111122223333:storage-lens/example-configuration`. This property is read-only. S3 Storage Lens ignores it in a `PutStorageLensConfiguration` request.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 1024.
Pattern: `arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+`
Required: No

## See Also
<a name="API_s3Buckets_StorageLensConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/StorageLensConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/StorageLensConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/StorageLensConfiguration)
