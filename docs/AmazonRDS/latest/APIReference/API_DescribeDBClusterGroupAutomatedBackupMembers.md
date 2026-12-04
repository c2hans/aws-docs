---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBClusterGroupAutomatedBackupMembers.html
---

# DescribeDBClusterGroupAutomatedBackupMembers

Returns the DB clusters that were members of a DB cluster group at a specified point in time, from the automated backups of the DB cluster group, and the time interval during which each DB cluster was a member. Use this operation to find the DB clusters that you can restore to that point in time.

You must specify `RestoreToTime`, and either `DBClusterGroupIdentifier` or `DBClusterGroupResourceId`.

## Request Parameters
<a name="API_DescribeDBClusterGroupAutomatedBackupMembers_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupIdentifier **
The identifier of the DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: No

 ** DBClusterGroupResourceId **
The resource ID of the DB cluster group. Use the resource ID for a DB cluster group that was deleted.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `clustergroup-[a-f0-9]+`
Required: No

 ** DBClusterResourceId **
The resource ID of a DB cluster. If you specify it, Amazon RDS returns only the backup members for that DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `cluster-[A-Z0-9]+`
Required: No

 ** Marker **
An optional pagination token provided by a previous `DescribeDBClusterGroupAutomatedBackupMembers` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 340.
Required: No

 ** MaxRecords **
The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.
Default: If you don't specify this parameter, the response includes up to 100 records.
Constraints: Minimum 20, maximum 100.
Type: Integer
Valid Range: Minimum value of 20. Maximum value of 100.
Required: No

 ** RestoreToTime **
The point in time for which to list the member DB clusters, in Universal Coordinated Time (UTC). Amazon RDS returns the DB clusters that were members of the DB cluster group at that time.
This parameter is required.
Constraints: Must be within the restore window of the automated backups of the DB cluster group.
Type: Timestamp
Required: No

## Response Elements
<a name="API_DescribeDBClusterGroupAutomatedBackupMembers_ResponseElements"></a>

The following elements are returned by the service.

 **DBClusterGroupAutomatedBackupMembers.DBClusterGroupAutomatedBackupMember.N**
A list of the DB clusters that are covered by the automated backups of the DB cluster group.
Type: Array of [DBClusterGroupAutomatedBackupMember](API_DBClusterGroupAutomatedBackupMember.md) objects

 ** Marker **
A pagination token that can be used in a later `DescribeDBClusterGroupAutomatedBackupMembers` request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 340.

## Errors
<a name="API_DescribeDBClusterGroupAutomatedBackupMembers_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupAutomatedBackupNotFound **
The specified automated backup of the DB cluster group wasn't found. Verify that the DB cluster group identifier or resource ID is correct.
HTTP Status Code: 404

## See Also
<a name="API_DescribeDBClusterGroupAutomatedBackupMembers_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DescribeDBClusterGroupAutomatedBackupMembers)
