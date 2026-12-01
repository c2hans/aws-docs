---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ApplianceNetworkConfigurationForGetAppliance.html
---

# ApplianceNetworkConfigurationForGetAppliance

The network configuration of an appliance.

## Contents
<a name="API_BKE_ApplianceNetworkConfigurationForGetAppliance_Contents"></a>

 ** SubnetGateway **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-SubnetGateway"></a>
The subnet gateway for the appliance.
Type: String
Required: Yes

 ** SubnetMask **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-SubnetMask"></a>
The subnet mask for the appliance.
Type: String
Required: Yes

 ** DnsServers **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-DnsServers"></a>
The Domain Name System (DNS) servers for the appliance.
Type: Array of strings
Required: No

 ** DomainName **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-DomainName"></a>
The domain name for the appliance.
Type: String
Required: No

 ** NtpServers **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-NtpServers"></a>
The Network Time Protocol (NTP) servers for the appliance.
Type: Array of strings
Required: No

 ** SearchDomains **   <a name="Backup-Type-BKE_ApplianceNetworkConfigurationForGetAppliance-SearchDomains"></a>
The domain search list for the appliance.
Type: Array of strings
Required: No

## See Also
<a name="API_BKE_ApplianceNetworkConfigurationForGetAppliance_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ApplianceNetworkConfigurationForGetAppliance)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ApplianceNetworkConfigurationForGetAppliance)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ApplianceNetworkConfigurationForGetAppliance)
