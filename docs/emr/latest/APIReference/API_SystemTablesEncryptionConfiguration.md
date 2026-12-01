---
source_url: https://docs.aws.amazon.com/emr/latest/APIReference/API_SystemTablesEncryptionConfiguration.html
---

# SystemTablesEncryptionConfiguration

The encryption configuration of the system tables. If you specify a `KmsKeyArn`, the tables are encrypted with that customer managed AWS KMS key. Otherwise, service-managed encryption is used. You can't change the encryption of tables that already exist.

## Contents
<a name="API_SystemTablesEncryptionConfiguration_Contents"></a>

 ** KmsKeyArn **   <a name="EMR-Type-SystemTablesEncryptionConfiguration-KmsKeyArn"></a>
The Amazon Resource Name (ARN) of the customer managed AWS KMS key that encrypts the system tables. Specify the full key ARN; key aliases and key IDs are not accepted.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_SystemTablesEncryptionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticmapreduce-2009-03-31/SystemTablesEncryptionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticmapreduce-2009-03-31/SystemTablesEncryptionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticmapreduce-2009-03-31/SystemTablesEncryptionConfiguration)
