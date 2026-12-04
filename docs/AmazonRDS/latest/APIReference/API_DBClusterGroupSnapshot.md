---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DBClusterGroupSnapshot.html
---

# DBClusterGroupSnapshot

Contains the details of a DB cluster group snapshot, including its type, status, and the snapshots of its member DB clusters.

## Contents
<a name="API_DBClusterGroupSnapshot_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AdminUsername **
The name of the admin user of the DB cluster group when the snapshot was taken.
Type: String
Required: No

 ** BackupRetentionPeriod **
The backup retention period of the DB cluster group when the snapshot was taken.
Type: Integer
Required: No

 ** DBClusterGroupIdentifier **
The identifier of the DB cluster group that the snapshot was created from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: No

 ** DBClusterGroupMemberSnapshots.DBClusterGroupMemberSnapshot.N **
The snapshots of the member DB clusters.
Type: Array of [DBClusterGroupMemberSnapshot](API_DBClusterGroupMemberSnapshot.md) objects
Required: No

 ** DBClusterGroupResourceId **
The resource ID of the DB cluster group that the snapshot was created from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `clustergroup-[a-f0-9]+`
Required: No

 ** DBClusterGroupSnapshotArn **
The Amazon Resource Name (ARN) for the DB cluster group snapshot.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:aws[a-z\-]*:rds:[a-z0-9\-]*:[0-9]*:cluster-group-snapshot:[a-zA-Z0-9:\-]+`
Required: No

 ** DBClusterGroupSnapshotIdentifier **
The identifier of the DB cluster group snapshot.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9:][a-zA-Z0-9:\-]*`
Required: No

 ** Engine **
The database engine of the DB cluster group that the snapshot was created from.
Type: String
Valid Values: `aurora-postgresql | aurora-mysql`
Required: No

 ** PreferredBackupWindow **
The preferred backup window of the DB cluster group when the snapshot was taken.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `[0-9:\-]+`
Required: No

 ** SnapshotCreateTime **
The time when the snapshot was taken, in Universal Coordinated Time (UTC).
Type: Timestamp
Required: No

 ** SnapshotDatabaseTime **
The point in time that the data in the snapshot reflects, in Universal Coordinated Time (UTC).
Type: Timestamp
Required: No

 ** SnapshotType **
The type of the DB cluster group snapshot.
Valid Values:
+  `manual` - You created the snapshot.
+  `automated` - Amazon RDS created the snapshot as an automated backup.
+  `awsbackup` - Amazon Web Services Backup created the snapshot.
Type: String
Valid Values: `manual | automated | awsbackup`
Required: No

 ** Status **
The status of the DB cluster group snapshot.
Valid Values:
+  `creating` - Amazon RDS is creating the snapshot.
+  `available` - The snapshot is ready to use.
+  `deleting` - Amazon RDS is deleting the snapshot.
+  `failed` - Amazon RDS couldn't create the snapshot.
Type: String
Valid Values: `available | creating | deleting | failed`
Required: No

 ** TagList.Tag.N **
The tags assigned to the DB cluster group snapshot.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_DBClusterGroupSnapshot_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DBClusterGroupSnapshot)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DBClusterGroupSnapshot)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DBClusterGroupSnapshot)
