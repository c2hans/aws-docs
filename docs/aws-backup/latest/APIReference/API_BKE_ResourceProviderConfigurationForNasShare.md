---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderConfigurationForNasShare.html
---

# ResourceProviderConfigurationForNasShare

The configuration for a network-attached storage (NAS) share.

## Contents
<a name="API_BKE_ResourceProviderConfigurationForNasShare_Contents"></a>

 ** Protocol **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForNasShare-Protocol"></a>
The network protocol used to access the network-attached storage (NAS) share.
Type: String
Valid Values: `NFS_3 | NFS_4_1 | SMB`
Required: Yes

 ** SharePath **   <a name="Backup-Type-BKE_ResourceProviderConfigurationForNasShare-SharePath"></a>
The path of the NAS share. For example, `10.0.0.1:/nfs_share` or `//10.0.0.1/smb_share`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

## See Also
<a name="API_BKE_ResourceProviderConfigurationForNasShare_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderConfigurationForNasShare)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderConfigurationForNasShare)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderConfigurationForNasShare)
