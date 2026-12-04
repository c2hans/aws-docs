---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBClusterGroupSnapshots.html
---

# DescribeDBClusterGroupSnapshots

Returns information about DB cluster group snapshots.

## Request Parameters
<a name="API_DescribeDBClusterGroupSnapshots_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupIdentifier **
The identifier of a DB cluster group. If you specify it, Amazon RDS returns only snapshots of that DB cluster group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: No

 ** DBClusterGroupSnapshotIdentifier **
The identifier of a DB cluster group snapshot. If you specify it, Amazon RDS returns only information about that snapshot.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9:][a-zA-Z0-9:\-]*`
Required: No

 **Filters.Filter.N**
A filter that specifies one or more DB cluster group snapshots to describe.
Type: Array of [Filter](API_Filter.md) objects
Required: No

 ** Marker **
An optional pagination token provided by a previous `DescribeDBClusterGroupSnapshots` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`.
Type: String
Required: No

 ** MaxRecords **
The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.
Default: If you don't specify this parameter, the response includes up to 100 records.
Constraints: Minimum 20, maximum 100.
Type: Integer
Required: No

 ** SnapshotType **
The type of DB cluster group snapshots to return.
Valid Values:
+  `manual` - Snapshots that you created.
+  `automated` - Snapshots that Amazon RDS created as automated backups.
+  `awsbackup` - Snapshots that Amazon Web Services Backup created.
Type: String
Valid Values: `manual | automated | awsbackup`
Required: No

## Response Elements
<a name="API_DescribeDBClusterGroupSnapshots_ResponseElements"></a>

The following elements are returned by the service.

 **DBClusterGroupSnapshots.DBClusterGroupSnapshot.N**
A list of DB cluster group snapshots.
Type: Array of [DBClusterGroupSnapshot](API_DBClusterGroupSnapshot.md) objects

 ** Marker **
A pagination token that can be used in a later `DescribeDBClusterGroupSnapshots` request.
Type: String

## Errors
<a name="API_DescribeDBClusterGroupSnapshots_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupSnapshotNotFound **
The specified DB cluster group snapshot wasn't found. Verify that the DB cluster group snapshot identifier is correct.
HTTP Status Code: 404

## See Also
<a name="API_DescribeDBClusterGroupSnapshots_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DescribeDBClusterGroupSnapshots)
