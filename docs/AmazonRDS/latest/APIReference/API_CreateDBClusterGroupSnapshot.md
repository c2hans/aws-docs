---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBClusterGroupSnapshot.html
---

# CreateDBClusterGroupSnapshot

Creates a snapshot of a DB cluster group. The snapshot contains a consistent snapshot of each member DB cluster.

## Request Parameters
<a name="API_CreateDBClusterGroupSnapshot_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupIdentifier **
The identifier of the DB cluster group to create a snapshot of.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: Yes

 ** DBClusterGroupSnapshotIdentifier **
The identifier of the DB cluster group snapshot. This parameter is stored as a lowercase string.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9:][a-zA-Z0-9:\-]*`
Required: Yes

 **Tags.Tag.N**
Tags to assign to the DB cluster group snapshot.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## Response Elements
<a name="API_CreateDBClusterGroupSnapshot_ResponseElements"></a>

The following element is returned by the service.

 ** DBClusterGroupSnapshot **
The DB cluster group snapshot.
Type: [DBClusterGroupSnapshot](API_DBClusterGroupSnapshot.md) object

## Errors
<a name="API_CreateDBClusterGroupSnapshot_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupNotFound **
The specified DB cluster group wasn't found. Verify that the DB cluster group identifier is correct.
HTTP Status Code: 404

 ** DBClusterGroupSnapshotAlreadyExists **
A DB cluster group snapshot with the specified identifier already exists.
HTTP Status Code: 400

 ** DBClusterGroupSnapshotQuotaExceeded **
The request would result in you exceeding the allowed number of DB cluster group snapshots. Delete DB cluster group snapshots that you no longer need, or request a quota increase.
HTTP Status Code: 400

 ** InvalidDBClusterGroupState **
The DB cluster group isn't in a valid state.
HTTP Status Code: 400

## See Also
<a name="API_CreateDBClusterGroupSnapshot_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/CreateDBClusterGroupSnapshot)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/CreateDBClusterGroupSnapshot)
