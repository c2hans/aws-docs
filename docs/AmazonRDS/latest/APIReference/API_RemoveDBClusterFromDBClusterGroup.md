---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_RemoveDBClusterFromDBClusterGroup.html
---

# RemoveDBClusterFromDBClusterGroup

Removes a DB cluster from a DB cluster group. The DB cluster continues to run as a standalone DB cluster.

## Request Parameters
<a name="API_RemoveDBClusterFromDBClusterGroup_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupIdentifier **
The identifier of the DB cluster group to remove the DB cluster from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z](?:-?[a-zA-Z0-9]+)*`
Required: Yes

 ** DBClusterIdentifier **
The identifier of the DB cluster to remove from the DB cluster group.
Type: String
Required: Yes

## Errors
<a name="API_RemoveDBClusterFromDBClusterGroup_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupNotFound **
The specified DB cluster group wasn't found. Verify that the DB cluster group identifier is correct.
HTTP Status Code: 404

 ** DBClusterNotFoundFault **
 `DBClusterIdentifier` doesn't refer to an existing DB cluster.
HTTP Status Code: 404

 ** InvalidDBClusterGroupState **
The DB cluster group isn't in a valid state.
HTTP Status Code: 400

 ** InvalidDBClusterStateFault **
The requested operation can't be performed while the cluster is in this state.
HTTP Status Code: 400

## See Also
<a name="API_RemoveDBClusterFromDBClusterGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/RemoveDBClusterFromDBClusterGroup)
