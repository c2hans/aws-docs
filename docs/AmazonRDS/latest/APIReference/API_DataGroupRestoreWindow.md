---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DataGroupRestoreWindow.html
---

# DataGroupRestoreWindow

Describes a time range to which you can restore a data group from an automated backup of a DB cluster.

This data type is used as a response element in the `DescribeDataGroupRestoreWindows` action.

## Contents
<a name="API_DataGroupRestoreWindow_Contents"></a>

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

 ** DBClusterAutomatedBackupsArn **
The Amazon Resource Name (ARN) of the automated backup that contains the data group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:rds(-[a-z]+)?:[a-z0-9-]*:[0-9]*:cluster-auto-backup:.*`
Required: No

 ** KmsKeyId **
The AWS KMS key ARN for the key used to encrypt the data group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:kms:[a-z0-9-]*:[0-9]*:key/.*`
Required: No

 ** RestoreWindow **
The earliest and latest times to which you can restore the data group from the automated backup.
Type: [RestoreWindow](API_RestoreWindow.md) object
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
<a name="API_DataGroupRestoreWindow_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/DataGroupRestoreWindow)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/DataGroupRestoreWindow)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/DataGroupRestoreWindow)
