---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DBClusterGroupMemberSnapshot.html
---

# DBClusterGroupMemberSnapshot

Contains the details of the snapshot of a member DB cluster in a DB cluster group snapshot.

## Contents
<a name="API_DBClusterGroupMemberSnapshot_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** DBClusterIdentifier **
The identifier of the DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z][0-9A-Za-z-:._]*`
Required: No

 ** DBClusterResourceId **
The resource ID of the DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `cluster-[A-Z0-9]+`
Required: No

 ** EngineVersion **
The engine version of the DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9_.-]+`
Required: No

 ** KmsKeyId **
The AWS KMS key identifier for the encrypted DB cluster snapshot.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[a-zA-Z0-9_:\-\/]+`
Required: No

 ** StorageEncryptionType **
The type of encryption used to protect the storage of the DB cluster snapshot.
Type: String
Valid Values: `none | sse-kms | sse-rds`
Required: No

## See Also
<a name="API_DBClusterGroupMemberSnapshot_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DBClusterGroupMemberSnapshot)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DBClusterGroupMemberSnapshot)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DBClusterGroupMemberSnapshot)
