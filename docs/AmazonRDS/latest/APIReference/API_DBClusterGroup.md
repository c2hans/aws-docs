---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DBClusterGroup.html
---

# DBClusterGroup

Describes a DB cluster group, including its settings, status, member DB clusters, and routing endpoint.

This data type is used as a response element in the `CreateDBClusterGroup`, `DeleteDBClusterGroup`, `DescribeDBClusterGroups`, `ModifyDBClusterGroup`, `RestoreDBClusterGroupFromSnapshot`, and `RestoreDBClusterGroupToPointInTime` actions.

## Contents
<a name="API_DBClusterGroup_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AdminUsername **
The name of the admin user that the routing endpoint uses to connect to the member DB clusters.
Type: String
Required: No

 ** BackupRetentionPeriod **
The number of days for which automated backups of the DB cluster group are retained.
Type: Integer
Required: No

 ** CopyTagsToSnapshot **
Specifies whether tags are copied from the DB cluster group to snapshots of the DB cluster group.
Type: Boolean
Required: No

 ** DBClusterGroupArn **
The Amazon Resource Name (ARN) for the DB cluster group.
Type: String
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

 ** DBClusterGroupMembers.DBClusterGroupMember.N **
The DB clusters that are members of the DB cluster group.
Type: Array of [DBClusterGroupMember](API_DBClusterGroupMember.md) objects
Required: No

 ** DBClusterGroupResourceId **
The AWS Region-unique, immutable identifier for the DB cluster group.
Type: String
Required: No

 ** DeletionProtection **
Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled.
Type: Boolean
Required: No

 ** EarliestRestorableTime **
The earliest time to which the DB cluster group can be restored with point-in-time restore.
Type: Timestamp
Required: No

 ** Engine **
The database engine used by the DB cluster group.
Type: String
Required: No

 ** LatestRestorableTime **
The latest time to which the DB cluster group can be restored with point-in-time restore.
Type: Timestamp
Required: No

 ** MaxEngineVersion **
The highest engine version among the member DB clusters of the DB cluster group.
Type: String
Required: No

 ** MinEngineVersion **
The lowest engine version among the member DB clusters of the DB cluster group.
Type: String
Required: No

 ** PendingModifiedValues **
Changes to the DB cluster group that are pending.
Type: [DBClusterGroupPendingModifiedValues](API_DBClusterGroupPendingModifiedValues.md) object
Required: No

 ** PreferredBackupWindow **
The daily time range during which automated backups are created, in Universal Coordinated Time (UTC).
Type: String
Required: No

 ** PreferredMaintenanceWindow **
The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).
Type: String
Required: No

 ** RoutingEnabled **
Specifies whether routing is enabled for the DB cluster group.
Type: Boolean
Required: No

 ** RoutingEndpointConfigurationInfo **
The details of the routing endpoint of the DB cluster group. This element is returned only when routing is enabled.
Type: [RoutingEndpointConfigurationInfo](API_RoutingEndpointConfigurationInfo.md) object
Required: No

 ** Status **
The status of the DB cluster group.
Valid Values:
+  `creating` - Amazon RDS is creating the DB cluster group.
+  `available` - The DB cluster group is ready to use.
+  `modifying` - Amazon RDS is applying a change to the DB cluster group.
+  `upgrading` - Amazon RDS is upgrading the DB cluster group.
+  `deleting` - Amazon RDS is deleting the DB cluster group.
+  `incompatible-restore` - Amazon RDS couldn't restore the DB cluster group.
Type: String
Valid Values: `creating | available | deleting | modifying | incompatible-restore | upgrading`
Required: No

 ** TagList.Tag.N **
The tags assigned to the DB cluster group.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_DBClusterGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DBClusterGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DBClusterGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DBClusterGroup)
