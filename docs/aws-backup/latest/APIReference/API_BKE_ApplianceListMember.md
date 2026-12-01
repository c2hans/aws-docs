---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ApplianceListMember.html
---

# ApplianceListMember

Contains summary information about an appliance.

## Contents
<a name="API_BKE_ApplianceListMember_Contents"></a>

 ** ApplianceArn **   <a name="Backup-Type-BKE_ApplianceListMember-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** ApplianceManagementStatus **   <a name="Backup-Type-BKE_ApplianceListMember-ApplianceManagementStatus"></a>
The management status of the appliance.
Type: String
Valid Values: `PENDING | AVAILABLE | DELETING | DELETED | UPDATING | DELETE_FAILED | DISCONNECTED | SUSPENDED`
Required: Yes

 ** ApplianceName **   <a name="Backup-Type-BKE_ApplianceListMember-ApplianceName"></a>
The name of the appliance.
Type: String
Required: Yes

 ** ApplianceOperationMode **   <a name="Backup-Type-BKE_ApplianceListMember-ApplianceOperationMode"></a>
The operation mode of the appliance.
Type: String
Valid Values: `PENDING | RUNNING | PAUSED`
Required: Yes

 ** CreatedAt **   <a name="Backup-Type-BKE_ApplianceListMember-CreatedAt"></a>
The date and time that the appliance was created.
Type: Timestamp
Required: Yes

 ** EnvironmentType **   <a name="Backup-Type-BKE_ApplianceListMember-EnvironmentType"></a>
The environment in which the appliance runs.
Type: String
Valid Values: `EC2 | VMWARE`
Required: Yes

 ** DeletedAt **   <a name="Backup-Type-BKE_ApplianceListMember-DeletedAt"></a>
The date and time that the appliance was deleted.
Type: Timestamp
Required: No

 ** HealthStatus **   <a name="Backup-Type-BKE_ApplianceListMember-HealthStatus"></a>
The health status of the appliance.
Type: String
Valid Values: `UNKNOWN | HEALTHY | WARNING | CRITICAL`
Required: No

 ** Notifications **   <a name="Backup-Type-BKE_ApplianceListMember-Notifications"></a>
The notifications for the appliance.
Type: Array of [Notification](API_BKE_Notification.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** PatchedAt **   <a name="Backup-Type-BKE_ApplianceListMember-PatchedAt"></a>
The date and time that the appliance was last patched.
Type: Timestamp
Required: No

## See Also
<a name="API_BKE_ApplianceListMember_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ApplianceListMember)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ApplianceListMember)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ApplianceListMember)
