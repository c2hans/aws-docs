---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ApplianceNodeListMember.html
---

# ApplianceNodeListMember

Contains summary information about an appliance node.

## Contents
<a name="API_BKE_ApplianceNodeListMember_Contents"></a>

 ** ApplianceArn **   <a name="Backup-Type-BKE_ApplianceNodeListMember-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** CreatedAt **   <a name="Backup-Type-BKE_ApplianceNodeListMember-CreatedAt"></a>
The date and time that the appliance node was created.
Type: Timestamp
Required: Yes

 ** EnvironmentType **   <a name="Backup-Type-BKE_ApplianceNodeListMember-EnvironmentType"></a>
The environment in which the appliance runs.
Type: String
Valid Values: `EC2 | VMWARE`
Required: Yes

 ** IpAddress **   <a name="Backup-Type-BKE_ApplianceNodeListMember-IpAddress"></a>
The IP address of the appliance node.
Type: String
Required: Yes

 ** NodeArn **   <a name="Backup-Type-BKE_ApplianceNodeListMember-NodeArn"></a>
The Amazon Resource Name (ARN) of the appliance node.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}`
Required: Yes

 ** NodeManagementStatus **   <a name="Backup-Type-BKE_ApplianceNodeListMember-NodeManagementStatus"></a>
The management status of the appliance node.
Type: String
Valid Values: `PENDING_VERIFICATION | PENDING_NODE_ADDITION | AVAILABLE | FAILED | UPDATING | DELETING | DELETED`
Required: Yes

 ** DeletedAt **   <a name="Backup-Type-BKE_ApplianceNodeListMember-DeletedAt"></a>
The date and time that the appliance node was deleted.
Type: Timestamp
Required: No

 ** HealthStatus **   <a name="Backup-Type-BKE_ApplianceNodeListMember-HealthStatus"></a>
The health status of the appliance node.
Type: String
Valid Values: `UNKNOWN | HEALTHY | WARNING | CRITICAL`
Required: No

 ** Notifications **   <a name="Backup-Type-BKE_ApplianceNodeListMember-Notifications"></a>
The notifications for the appliance node.
Type: Array of [Notification](API_BKE_Notification.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** SoftwareVersion **   <a name="Backup-Type-BKE_ApplianceNodeListMember-SoftwareVersion"></a>
The software version of the appliance node.
Type: String
Required: No

## See Also
<a name="API_BKE_ApplianceNodeListMember_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ApplianceNodeListMember)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ApplianceNodeListMember)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ApplianceNodeListMember)
