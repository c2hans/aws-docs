---
source_url: https://docs.aws.amazon.com/emr/latest/APIReference/API_SystemTablesConfigurationSummary.html
---

# SystemTablesConfigurationSummary

The current system tables configuration of one Amazon EMR platform, with the status of each system table.

## Contents
<a name="API_SystemTablesConfigurationSummary_Contents"></a>

 ** Platform **   <a name="EMR-Type-SystemTablesConfigurationSummary-Platform"></a>
The platform that the configuration applies to.
Type: String
Valid Values: `EMR_EC2 | EMR_SERVERLESS | EMR_EKS`
Required: Yes

 ** SystemTables **   <a name="EMR-Type-SystemTablesConfigurationSummary-SystemTables"></a>
The system tables that are enabled for the platform. `Mode` is `ALL` when the platform's tables are enabled and `NONE` otherwise.
Type: [SystemTablesSelection](API_SystemTablesSelection.md) object
Required: Yes

 ** Tables **   <a name="EMR-Type-SystemTablesConfigurationSummary-Tables"></a>
The status of each system table type for the platform, including table types that the platform doesn't enable.
Type: Array of [SystemTable](API_SystemTable.md) objects
Array Members: Maximum number of 10 items.
Required: Yes

 ** EncryptionConfiguration **   <a name="EMR-Type-SystemTablesConfigurationSummary-EncryptionConfiguration"></a>
The encryption of the system tables. Present only when the tables are encrypted with a customer managed AWS KMS key.
Type: [SystemTablesEncryptionConfiguration](API_SystemTablesEncryptionConfiguration.md) object
Required: No

## See Also
<a name="API_SystemTablesConfigurationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticmapreduce-2009-03-31/SystemTablesConfigurationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticmapreduce-2009-03-31/SystemTablesConfigurationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticmapreduce-2009-03-31/SystemTablesConfigurationSummary)
