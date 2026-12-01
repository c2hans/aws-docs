---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_StorageLensScope.html
---

# StorageLensScope

The table buckets and Regions that an S3 Storage Lens configuration includes or excludes.

## Contents
<a name="API_s3Buckets_StorageLensScope_Contents"></a>

 ** regions **   <a name="AmazonS3-Type-s3Buckets_StorageLensScope-regions"></a>
The Regions, such as `us-east-1`, up to 50. A configuration can report on table buckets in Regions other than its home Region.
Type: Array of strings
Length Constraints: Minimum length of 5. Maximum length of 30.
Pattern: `[a-z0-9-]+`
Required: No

 ** tableBuckets **   <a name="AmazonS3-Type-s3Buckets_StorageLensScope-tableBuckets"></a>
The Amazon Resource Names (ARNs) of the table buckets, up to 50.
Type: Array of strings
Pattern: `(arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:bucket/[a-z0-9_-]{3,63})`
Required: No

## See Also
<a name="API_s3Buckets_StorageLensScope_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3tables-2018-05-10/StorageLensScope)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3tables-2018-05-10/StorageLensScope)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3tables-2018-05-10/StorageLensScope)
