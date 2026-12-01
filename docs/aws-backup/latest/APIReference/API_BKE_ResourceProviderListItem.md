---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderListItem.html
---

# ResourceProviderListItem

Contains summary information about a resource provider.

## Contents
<a name="API_BKE_ResourceProviderListItem_Contents"></a>

 ** ApplianceArn **   <a name="Backup-Type-BKE_ResourceProviderListItem-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** Arn **   <a name="Backup-Type-BKE_ResourceProviderListItem-Arn"></a>
The Amazon Resource Name (ARN) of the resource provider.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

 ** CreatedAt **   <a name="Backup-Type-BKE_ResourceProviderListItem-CreatedAt"></a>
The date and time that the resource provider was created.
Type: Timestamp
Required: Yes

 ** ProviderType **   <a name="Backup-Type-BKE_ResourceProviderListItem-ProviderType"></a>
The type of resource provider.
Type: String
Valid Values: `MSSQL_SERVER | NAS_SHARE | ORACLEDB_SERVER | ORACLEDB_CLUSTER | SERVER_HOST | VMWARE_ESXI | VMWARE_VCENTER`
Required: Yes

 ** Status **   <a name="Backup-Type-BKE_ResourceProviderListItem-Status"></a>
The status of the resource provider.
Type: String
Valid Values: `DELETING | DELETION_FAILED | MIGRATING | MIGRATION_FAILED | SYNCING | SYNC_COMPLETED | SYNC_FAILED`
Required: Yes

 ** AgentComplianceStatus **   <a name="Backup-Type-BKE_ResourceProviderListItem-AgentComplianceStatus"></a>
The compliance status of the resource provider's agent version.
Type: String
Valid Values: `NON_COMPLIANT | UP_TO_DATE | UPGRADE_AVAILABLE`
Required: No

 ** AgentUpgradeStatus **   <a name="Backup-Type-BKE_ResourceProviderListItem-AgentUpgradeStatus"></a>
The status of the resource provider's agent upgrade.
Type: String
Valid Values: `PENDING | RUNNING | COMPLETED | FAILED`
Required: No

 ** AgentUpgradeStatusMessage **   <a name="Backup-Type-BKE_ResourceProviderListItem-AgentUpgradeStatusMessage"></a>
The message describing the status of the resource provider's agent upgrade.
Type: String
Required: No

 ** AgentVersionCurrent **   <a name="Backup-Type-BKE_ResourceProviderListItem-AgentVersionCurrent"></a>
The current version of the resource provider's agent.
Type: String
Required: No

 ** AgentVersionLatest **   <a name="Backup-Type-BKE_ResourceProviderListItem-AgentVersionLatest"></a>
The latest version of the agent available for the resource provider.
Type: String
Required: No

 ** LastSyncCompletedAt **   <a name="Backup-Type-BKE_ResourceProviderListItem-LastSyncCompletedAt"></a>
The date and time that the resource provider's most recent synchronization completed.
Type: Timestamp
Required: No

 ** LastSyncStartedAt **   <a name="Backup-Type-BKE_ResourceProviderListItem-LastSyncStartedAt"></a>
The date and time that the resource provider's most recent synchronization started.
Type: Timestamp
Required: No

 ** Name **   <a name="Backup-Type-BKE_ResourceProviderListItem-Name"></a>
The name of the resource provider.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 64.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

 ** SecretConfigurationArn **   <a name="Backup-Type-BKE_ResourceProviderListItem-SecretConfigurationArn"></a>
The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}`
Required: No

 ** StatusMessage **   <a name="Backup-Type-BKE_ResourceProviderListItem-StatusMessage"></a>
The message describing the status of the resource provider.
Type: String
Required: No

 ** UpdatedAt **   <a name="Backup-Type-BKE_ResourceProviderListItem-UpdatedAt"></a>
The date and time that the resource provider was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_BKE_ResourceProviderListItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderListItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderListItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderListItem)
