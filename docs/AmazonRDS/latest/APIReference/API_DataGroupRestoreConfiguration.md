---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DataGroupRestoreConfiguration.html
---

# DataGroupRestoreConfiguration

Specifies a data group to restore with a DB cluster, and its encryption settings.

This data type is used as a request parameter in the `RestoreDBClusterFromSnapshot` and `RestoreDBClusterToPointInTime` actions.

## Contents
<a name="API_DataGroupRestoreConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** DataGroupIdentifier **
The identifier of the data group in the source DB cluster snapshot or automated backup.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`
Required: Yes

 ** AdditionalEncryptionContext **  AdditionalEncryptionContext.entry.N.key (key)  AdditionalEncryptionContext.entry.N.value (value)
An optional set of non-secret key-value pairs that contains additional contextual information about the data. For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the * AWS Key Management Service Developer Guide*.
Type: String to string map
Required: No

 ** KmsKeyId **
The AWS KMS key identifier for the key to use to encrypt the restored data group. The AWS KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.
If you don't specify a KMS key, a data group that has its own KMS key keeps that key, and a data group that uses the KMS key of the DB cluster uses the KMS key of the restored DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[a-zA-Z0-9_:\-\/]+`
Required: No

## See Also
<a name="API_DataGroupRestoreConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DataGroupRestoreConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DataGroupRestoreConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DataGroupRestoreConfiguration)
