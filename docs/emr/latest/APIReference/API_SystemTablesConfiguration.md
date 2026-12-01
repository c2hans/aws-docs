---
source_url: https://docs.aws.amazon.com/emr/latest/APIReference/API_SystemTablesConfiguration.html
---

# SystemTablesConfiguration

The system tables configuration to apply to one Amazon EMR platform.

## Contents
<a name="API_SystemTablesConfiguration_Contents"></a>

 ** Platform **   <a name="EMR-Type-SystemTablesConfiguration-Platform"></a>
The platform that the configuration applies to.
Type: String
Valid Values: `EMR_EC2 | EMR_SERVERLESS | EMR_EKS`
Required: Yes

 ** SystemTables **   <a name="EMR-Type-SystemTablesConfiguration-SystemTables"></a>
The system tables to enable for the platform.
Type: [SystemTablesSelection](API_SystemTablesSelection.md) object
Required: Yes

 ** EncryptionConfiguration **   <a name="EMR-Type-SystemTablesConfiguration-EncryptionConfiguration"></a>
The encryption of the system tables. Valid only when `Mode` is `ALL`. System tables are shared across platforms, so a `KmsKeyArn` that you specify for any platform applies to every platform that the request enables, and all platforms that specify a key must use the same `KmsKeyArn`.
Type: [SystemTablesEncryptionConfiguration](API_SystemTablesEncryptionConfiguration.md) object
Required: No

## See Also
<a name="API_SystemTablesConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticmapreduce-2009-03-31/SystemTablesConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticmapreduce-2009-03-31/SystemTablesConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticmapreduce-2009-03-31/SystemTablesConfiguration)
