---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_S3TablesConfigurationResult.html
---

# S3TablesConfigurationResult

The S3 Tables configuration for a data catalog export, including the table bucket that holds the exported catalog metadata.

## Contents
<a name="API_S3TablesConfigurationResult_Contents"></a>

 ** EncryptionConfiguration **   <a name="Glue-Type-S3TablesConfigurationResult-EncryptionConfiguration"></a>
The encryption configuration for the table bucket that holds the exported catalog metadata.
Type: [ExportEncryptionConfiguration](API_ExportEncryptionConfiguration.md) object
Required: No

 ** TableBucketArn **   <a name="Glue-Type-S3TablesConfigurationResult-TableBucketArn"></a>
The ARN of the S3 table bucket that holds the exported catalog metadata.
Type: String
Required: No

## See Also
<a name="API_S3TablesConfigurationResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/S3TablesConfigurationResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/S3TablesConfigurationResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/S3TablesConfigurationResult)
