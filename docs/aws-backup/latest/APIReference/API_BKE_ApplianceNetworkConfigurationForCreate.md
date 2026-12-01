---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ApplianceNetworkConfigurationForCreate.html
---

# ApplianceNetworkConfigurationForCreate

The network configuration for creating an appliance.

## Contents
<a name="API_BKE_ApplianceNetworkConfigurationForCreate_Contents"></a>

 ** DnsServers **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-DnsServers"></a>
The Domain Name System (DNS) servers for the appliance.
Type: Array of strings
Required: Yes

 ** NtpServers **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-NtpServers"></a>
The Network Time Protocol (NTP) servers for the appliance.
Type: Array of strings
Required: Yes

 ** SubnetGateway **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-SubnetGateway"></a>
The subnet gateway for the appliance.
Type: String
Required: Yes

 ** SubnetMask **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-SubnetMask"></a>
The subnet mask for the appliance.
Type: String
Required: Yes

 ** DomainName **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-DomainName"></a>
The domain name for the appliance.
Type: String
Required: No

 ** SearchDomains **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForCreate-SearchDomains"></a>
The domain search list for the appliance.
Type: Array of strings
Required: No

## See Also
<a name="API_BKE_ApplianceNetworkConfigurationForCreate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ApplianceNetworkConfigurationForCreate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ApplianceNetworkConfigurationForCreate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ApplianceNetworkConfigurationForCreate)
