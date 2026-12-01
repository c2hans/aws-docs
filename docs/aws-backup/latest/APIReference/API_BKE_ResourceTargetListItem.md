---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetListItem.html
---

# ResourceTargetListItem

Contains summary information about a resource target.

## Contents
<a name="API_BKE_ResourceTargetListItem_Contents"></a>

 ** Arn **   <a name="Backup-Type-BKE_ResourceTargetListItem-Arn"></a>
The Amazon Resource Name (ARN) of the resource target.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

 ** CreatedAt **   <a name="Backup-Type-BKE_ResourceTargetListItem-CreatedAt"></a>
The date and time that the resource target was created.
Type: Timestamp
Required: Yes

 ** ProviderArn **   <a name="Backup-Type-BKE_ResourceTargetListItem-ProviderArn"></a>
The Amazon Resource Name (ARN) of the resource target's provider.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

 ** ProviderType **   <a name="Backup-Type-BKE_ResourceTargetListItem-ProviderType"></a>
The type of resource provider.
Type: String
Valid Values: `MSSQL_SERVER | NAS_SHARE | ORACLEDB_SERVER | ORACLEDB_CLUSTER | SERVER_HOST | VMWARE_ESXI | VMWARE_VCENTER`
Required: Yes

 ** Status **   <a name="Backup-Type-BKE_ResourceTargetListItem-Status"></a>
The status of the resource target.
Type: String
Valid Values: `AVAILABLE | UNAVAILABLE | NOT_FOUND | DELETING | MIGRATING`
Required: Yes

 ** TargetType **   <a name="Backup-Type-BKE_ResourceTargetListItem-TargetType"></a>
The type of resource target.
Type: String
Valid Values: `MSSQL_DATABASE | NAS_FILESYSTEM | ORACLEDB_DATABASE | SERVER_FILESYSTEM | VMWARE_VM`
Required: Yes

 ** ExternalIdentifier **   <a name="Backup-Type-BKE_ResourceTargetListItem-ExternalIdentifier"></a>
The identifier of the resource target in the external system.
Type: String
Required: No

 ** ExternalName **   <a name="Backup-Type-BKE_ResourceTargetListItem-ExternalName"></a>
The name of the resource target in the external system.
Type: String
Required: No

 ** LastSyncedAt **   <a name="Backup-Type-BKE_ResourceTargetListItem-LastSyncedAt"></a>
The date and time that the resource target was last synchronized with its resource provider.
Type: Timestamp
Required: No

 ** Name **   <a name="Backup-Type-BKE_ResourceTargetListItem-Name"></a>
The name of the resource target.
Type: String
Required: No

 ** StatusMessage **   <a name="Backup-Type-BKE_ResourceTargetListItem-StatusMessage"></a>
The message describing the status of the resource target.
Type: String
Required: No

 ** UpdatedAt **   <a name="Backup-Type-BKE_ResourceTargetListItem-UpdatedAt"></a>
The date and time that the resource target was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_BKE_ResourceTargetListItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetListItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetListItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetListItem)
