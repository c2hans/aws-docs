---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DBClusterGroupAutomatedBackup.html
---

# DBClusterGroupAutomatedBackup

Contains the details of the automated backups of a DB cluster group, including the restore window, retention period, and status.

## Contents
<a name="API_DBClusterGroupAutomatedBackup_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** BackupRetentionPeriod **
The number of days for which the automated backups are retained.
Type: Integer
Required: No

 ** DBClusterGroupArn **
The Amazon Resource Name (ARN) for the DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group:clustergroup-[a-f0-9]+`
Required: No

 ** DBClusterGroupAutomatedBackupArn **
The Amazon Resource Name (ARN) for the automated backups of the DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group-auto-backup:cgab-[a-f0-9]+`
Required: No

 ** DBClusterGroupCreateTime **
The time when the DB cluster group was created, in Universal Coordinated Time (UTC).
Type: Timestamp
Required: No

 ** DBClusterGroupIdentifier **
The identifier of the DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: No

 ** DBClusterGroupResourceId **
The resource ID of the DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `clustergroup-[a-f0-9]+`
Required: No

 ** Engine **
The database engine used by the DB cluster group.
Type: String
Valid Values: `aurora-postgresql | aurora-mysql`
Required: No

 ** PreferredBackupWindow **
The daily time range during which automated backups are created, in Universal Coordinated Time (UTC).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `[0-9:\-]+`
Required: No

 ** Region **
The AWS Region of the automated backups.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)*-\d+`
Required: No

 ** RestoreWindow **
The earliest and latest times to which you can restore the DB cluster group from these automated backups.
Type: [RestoreWindow](API_RestoreWindow.md) object
Required: No

 ** Status **
The status of the automated backups.
Valid Values:
+  `creating` - Amazon RDS is creating the automated backups.
+  `active` - Amazon RDS is backing up the DB cluster group.
+  `retained` - The DB cluster group was deleted and Amazon RDS kept its automated backups.
+  `deleting` - Amazon RDS is deleting the automated backups.
The status is `retained` for the automated backups of a deleted DB cluster group.
Type: String
Valid Values: `active | retained | deleting | creating`
Required: No

 ** TagList.Tag.N **
The tags assigned to the automated backups of the DB cluster group.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_DBClusterGroupAutomatedBackup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DBClusterGroupAutomatedBackup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DBClusterGroupAutomatedBackup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DBClusterGroupAutomatedBackup)
