---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_DefaultStorageClassConfiguration.html
---

# DefaultStorageClassConfiguration

The configuration that specifies the default storage class of the general purpose bucket. Amazon S3 applies the default storage class to new objects that you write to the bucket without the `x-amz-storage-class` request header. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html) in the *Amazon S3 User Guide*.

## Contents
<a name="API_DefaultStorageClassConfiguration_Contents"></a>

 ** DefaultStorageClass **   <a name="AmazonS3-Type-DefaultStorageClassConfiguration-DefaultStorageClass"></a>
The default storage class of the general purpose bucket. Valid values are `STANDARD` and `INTELLIGENT_TIERING`.
Type: String
Valid Values: `STANDARD | INTELLIGENT_TIERING`
Required: Yes

## See Also
<a name="API_DefaultStorageClassConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3-2006-03-01/DefaultStorageClassConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3-2006-03-01/DefaultStorageClassConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3-2006-03-01/DefaultStorageClassConfiguration)
