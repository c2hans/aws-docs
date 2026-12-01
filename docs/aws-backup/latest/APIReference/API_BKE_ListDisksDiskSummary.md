---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ListDisksDiskSummary.html
---

# ListDisksDiskSummary

Contains information about a disk attached to an appliance node.

## Contents
<a name="API_BKE_ListDisksDiskSummary_Contents"></a>

 ** DevicePath **   <a name="Backup-Type-BKE_ListDisksDiskSummary-DevicePath"></a>
The device path of the disk on the appliance node.
Type: String
Required: Yes

 ** DiskIdentifier **   <a name="Backup-Type-BKE_ListDisksDiskSummary-DiskIdentifier"></a>
The identifier of the disk attached to the appliance node.
Type: String
Required: Yes

 ** SizeInBytes **   <a name="Backup-Type-BKE_ListDisksDiskSummary-SizeInBytes"></a>
The size of the disk, in bytes.
Type: Long
Required: Yes

 ** Status **   <a name="Backup-Type-BKE_ListDisksDiskSummary-Status"></a>
The association status of the disk.
Type: String
Valid Values: `AVAILABLE | ASSOCIATED`
Required: Yes

 ** AssociatedAt **   <a name="Backup-Type-BKE_ListDisksDiskSummary-AssociatedAt"></a>
The date and time that the disk was associated with the appliance node.
Type: Timestamp
Required: No

 ** DiskType **   <a name="Backup-Type-BKE_ListDisksDiskSummary-DiskType"></a>
The type of storage provided by the disk.
Type: String
Valid Values: `DATA | METADATA`
Required: No

## See Also
<a name="API_BKE_ListDisksDiskSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ListDisksDiskSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ListDisksDiskSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ListDisksDiskSummary)
