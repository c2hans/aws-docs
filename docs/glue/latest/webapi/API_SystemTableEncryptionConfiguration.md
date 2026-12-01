---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_SystemTableEncryptionConfiguration.html
---

# SystemTableEncryptionConfiguration

Specifies the encryption configuration for an AWS Glue system table.

## Contents
<a name="API_SystemTableEncryptionConfiguration_Contents"></a>

 ** EncryptionType **   <a name="Glue-Type-SystemTableEncryptionConfiguration-EncryptionType"></a>
The type of encryption to use for the system table. Valid values are `SSE_S3` and `SSE_KMS`.
Type: String
Required: Yes

 ** KmsKeyArn **   <a name="Glue-Type-SystemTableEncryptionConfiguration-KmsKeyArn"></a>
The Amazon Resource Name (ARN) of the AWS KMS key used to encrypt the system table. This field is required when `EncryptionType` is `SSE_KMS`, and must not be specified when `EncryptionType` is `SSE_S3`.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: No

## See Also
<a name="API_SystemTableEncryptionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/SystemTableEncryptionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/SystemTableEncryptionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/SystemTableEncryptionConfiguration)
