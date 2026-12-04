---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DBClusterSnapshotDataGroup.html
---

# DBClusterSnapshotDataGroup

Describes a data group in a DB cluster snapshot.

This data type is used as a response element in the `DescribeDBClusterSnapshotDataGroups` action.

## Contents
<a name="API_DBClusterSnapshotDataGroup_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AdditionalEncryptionContext **  AdditionalEncryptionContext.entry.N.key (key)  AdditionalEncryptionContext.entry.N.value (value)
The encryption context for the data group.
Type: String to string map
Required: No

 ** DataGroupIdentifier **
The identifier of the data group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: No

 ** DataGroupName **
The name of the data group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z][a-zA-Z0-9]*([-][a-zA-Z0-9]+)*`
Required: No

 ** DBClusterIdentifier **
The identifier of the DB cluster that the snapshot was created from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z][0-9A-Za-z-:._]*`
Required: No

 ** DBClusterSnapshotCreateTime **
The time when the DB cluster snapshot was created, in Universal Coordinated Time (UTC).
Type: Timestamp
Required: No

 ** DBClusterSnapshotIdentifier **
The identifier of the DB cluster snapshot.
Type: String
Required: No

 ** KmsKeyId **
The AWS KMS key ARN for the key used to encrypt the data group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:kms:[a-z0-9-]*:[0-9]*:key/.*`
Required: No

 ** StorageEncryptionType **
The type of encryption used to protect data at rest in the data group. Possible values:
+  `none` – The data group isn't encrypted.
+  `sse-rds` – The data group is encrypted using an AWS owned KMS key.
+  `sse-kms` – The data group is encrypted using a customer managed KMS key or AWS managed KMS key.
Type: String
Valid Values: `none | sse-kms | sse-rds`
Required: No

## See Also
<a name="API_DBClusterSnapshotDataGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DBClusterSnapshotDataGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DBClusterSnapshotDataGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DBClusterSnapshotDataGroup)
