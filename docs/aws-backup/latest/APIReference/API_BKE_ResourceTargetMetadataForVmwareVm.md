---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetMetadataForVmwareVm.html
---

# ResourceTargetMetadataForVmwareVm

Contains metadata about a VMware virtual machine.

## Contents
<a name="API_BKE_ResourceTargetMetadataForVmwareVm_Contents"></a>

 ** GuestOsType **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-GuestOsType"></a>
The type of guest operating system on the virtual machine.
Type: String
Required: No

 ** IpAddress **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-IpAddress"></a>
The IP address of the virtual machine.
Type: String
Required: No

 ** LogicalSizeInBytes **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-LogicalSizeInBytes"></a>
The logical size of the virtual machine, in bytes.
Type: Long
Required: No

 ** ResourcePoolPath **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-ResourcePoolPath"></a>
The path of the resource pool that contains the virtual machine.
Type: String
Required: No

 ** VirtualHardwareVersion **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-VirtualHardwareVersion"></a>
The virtual hardware version of the virtual machine.
Type: String
Required: No

 ** VmFolderPath **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-VmFolderPath"></a>
The path of the folder that contains the virtual machine.
Type: String
Required: No

 ** VmMoId **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-VmMoId"></a>
The VMware managed object ID, such as `host-1` or `vm-1`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `[a-zA-Z0-9-]+`
Required: No

 ** VmName **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-VmName"></a>
The name of the virtual machine.
Type: String
Required: No

 ** VmwareToolsStatus **   <a name="Backup-Type-BKE_ResourceTargetMetadataForVmwareVm-VmwareToolsStatus"></a>
The status of VMware Tools on the virtual machine.
Type: String
Required: No

## See Also
<a name="API_BKE_ResourceTargetMetadataForVmwareVm_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetMetadataForVmwareVm)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetMetadataForVmwareVm)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetMetadataForVmwareVm)
