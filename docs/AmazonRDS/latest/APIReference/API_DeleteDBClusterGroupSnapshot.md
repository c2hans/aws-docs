---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DeleteDBClusterGroupSnapshot.html
---

# DeleteDBClusterGroupSnapshot

Deletes a DB cluster group snapshot.

## Request Parameters
<a name="API_DeleteDBClusterGroupSnapshot_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupSnapshotIdentifier **
The identifier of the DB cluster group snapshot to delete.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9:][a-zA-Z0-9:\-]*`
Required: Yes

## Response Elements
<a name="API_DeleteDBClusterGroupSnapshot_ResponseElements"></a>

The following element is returned by the service.

 ** DBClusterGroupSnapshot **
The DB cluster group snapshot.
Type: [DBClusterGroupSnapshot](API_DBClusterGroupSnapshot.md) object

## Errors
<a name="API_DeleteDBClusterGroupSnapshot_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupSnapshotNotFound **
The specified DB cluster group snapshot wasn't found. Verify that the DB cluster group snapshot identifier is correct.
HTTP Status Code: 404

 ** InvalidDBClusterGroupSnapshotState **
The DB cluster group snapshot isn't in a valid state.
HTTP Status Code: 400

## See Also
<a name="API_DeleteDBClusterGroupSnapshot_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DeleteDBClusterGroupSnapshot)
