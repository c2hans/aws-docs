---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderConfigurationForOracledbCluster.html
---

# ResourceProviderConfigurationForOracledbCluster

The configuration for an Oracle database cluster.

## Contents
<a name="API_BKE_ResourceProviderConfigurationForOracledbCluster_Contents"></a>

 ** Endpoint **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForOracledbCluster-Endpoint"></a>
SCAN endpoint used to connect to the cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Pattern: `[a-zA-Z0-9._:-]+`
Required: Yes

 ** AlternativeEndpoint **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForOracledbCluster-AlternativeEndpoint"></a>
Alternative endpoint used if the SCAN endpoint is not directly reachable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Pattern: `[a-zA-Z0-9._:-]+`
Required: No

## See Also
<a name="API_BKE_ResourceProviderConfigurationForOracledbCluster_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbCluster)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbCluster)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbCluster)
