---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DeleteDBClusterGroupAutomatedBackup.html
---

# DeleteDBClusterGroupAutomatedBackup

Deletes the automated backups of a DB cluster group.

## Request Parameters
<a name="API_DeleteDBClusterGroupAutomatedBackup_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DBClusterGroupResourceId **
The resource ID of the DB cluster group whose automated backups you want to delete. The resource ID identifies the backups even after the DB cluster group is deleted.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `clustergroup-[a-f0-9]+`
Required: Yes

## Response Elements
<a name="API_DeleteDBClusterGroupAutomatedBackup_ResponseElements"></a>

The following element is returned by the service.

 ** DBClusterGroupAutomatedBackup **
The automated backup of the DB cluster group.
Type: [DBClusterGroupAutomatedBackup](API_DBClusterGroupAutomatedBackup.md) object

## Errors
<a name="API_DeleteDBClusterGroupAutomatedBackup_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DBClusterGroupAutomatedBackupNotFound **
The specified automated backup of the DB cluster group wasn't found. Verify that the DB cluster group identifier or resource ID is correct.
HTTP Status Code: 404

 ** InvalidDBClusterGroupAutomatedBackupState **
The automated backup of the DB cluster group isn't in a valid state.
HTTP Status Code: 400

## See Also
<a name="API_DeleteDBClusterGroupAutomatedBackup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DeleteDBClusterGroupAutomatedBackup)
