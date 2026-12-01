---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_StorageLensConfigurationSummary.html
---

# StorageLensConfigurationSummary

Contains details about an S3 Storage Lens configuration.

## Contents
<a name="API_s3Buckets_StorageLensConfigurationSummary_Contents"></a>

 ** homeRegion **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfigurationSummary-homeRegion"></a>
The home Region of the S3 Storage Lens configuration. S3 Storage Lens stores the configuration's metrics in this Region.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 30.
Pattern: `[a-z0-9-]+`
Required: Yes

 ** id **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfigurationSummary-id"></a>
The ID of the S3 Storage Lens configuration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9-_.]+`
Required: Yes

 ** storageLensArn **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfigurationSummary-storageLensArn"></a>
The Amazon Resource Name (ARN) of the S3 Storage Lens configuration.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 1024.
Pattern: `arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:storage-lens/.+`
Required: Yes

 ** isEnabled **   <a name="AmazonS3-Type-s3Buckets_StorageLensConfigurationSummary-isEnabled"></a>
Specifies whether the S3 Storage Lens configuration is enabled.
Type: Boolean
Required: No

## See Also
<a name="API_s3Buckets_StorageLensConfigurationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/StorageLensConfigurationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/StorageLensConfigurationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/StorageLensConfigurationSummary)
