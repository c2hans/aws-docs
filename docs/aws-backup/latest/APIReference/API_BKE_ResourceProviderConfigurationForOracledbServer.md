---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderConfigurationForOracledbServer.html
---

# ResourceProviderConfigurationForOracledbServer

The configuration for an Oracle database server.

## Contents
<a name="API_BKE_ResourceProviderConfigurationForOracledbServer_Contents"></a>

 ** Endpoint **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForOracledbServer-Endpoint"></a>
The network endpoint used to connect to the resource. This can be an IP address, a hostname, or a fully qualified domain name (FQDN). Don't enclose IPv6 addresses in brackets, and don't include a port. The maximum length is 253 characters, as defined in RFC 1035.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Pattern: `[a-zA-Z0-9._:-]+`
Required: Yes

## See Also
<a name="API_BKE_ResourceProviderConfigurationForOracledbServer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbServer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbServer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderConfigurationForOracledbServer)
