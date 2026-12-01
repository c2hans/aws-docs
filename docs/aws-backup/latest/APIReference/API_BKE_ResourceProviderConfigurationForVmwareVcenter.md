---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderConfigurationForVmwareVcenter.html
---

# ResourceProviderConfigurationForVmwareVcenter

The configuration for a VMware vCenter Server.

## Contents
<a name="API_BKE_ResourceProviderConfigurationForVmwareVcenter_Contents"></a>

 ** Endpoint **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForVmwareVcenter-Endpoint"></a>
The network endpoint used to connect to the resource. This can be an IP address, a hostname, or a fully qualified domain name (FQDN). Don't enclose IPv6 addresses in brackets, and don't include a port. The maximum length is 253 characters, as defined in RFC 1035.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Pattern: `[a-zA-Z0-9._:-]+`
Required: Yes

 ** MaxConcurrentStreamsPerDatastore **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForVmwareVcenter-MaxConcurrentStreamsPerDatastore"></a>
Maximum number of concurrent backup streams per datastore.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** MaxConcurrentVmBackups **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForVmwareVcenter-MaxConcurrentVmBackups"></a>
Maximum number of VMs that can be backed up concurrently from a vCenter.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** MinFreeDatastoreSpaceForBackupGB **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForVmwareVcenter-MinFreeDatastoreSpaceForBackupGB"></a>
Minimum GB of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed.
Type: Double
Valid Range: Minimum value of 0.
Required: No

 ** MinFreeDatastoreSpaceForBackupPercentage **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForVmwareVcenter-MinFreeDatastoreSpaceForBackupPercentage"></a>
Minimum percentage of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_BKE_ResourceProviderConfigurationForVmwareVcenter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderConfigurationForVmwareVcenter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderConfigurationForVmwareVcenter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderConfigurationForVmwareVcenter)
