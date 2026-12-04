---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_MemberClusterProvisioningConfiguration.html
---

# MemberClusterProvisioningConfiguration

Settings for the DB clusters that are created when you restore a DB cluster group.

A setting in `MemberClusterOverride` takes precedence over the same setting in `MemberClusterProvisioningConfiguration`. A setting that you specify in neither has the default that Amazon RDS uses when it restores a single DB cluster from the source.

## Contents
<a name="API_MemberClusterProvisioningConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CopyTagsToSnapshot **
Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster.
Default: `false`
Type: Boolean
Required: No

 ** DBSubnetGroupName **
The name of the DB subnet group to use for the DB cluster.
Constraints: If supplied, must match the name of an existing DB subnet group.
Example: `mydbsubnetgroup`
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z][0-9A-Za-z-:._ ]*`
Required: No

 ** DeletionProtection **
Specifies whether the DB cluster has deletion protection enabled. The DB cluster can't be deleted when deletion protection is enabled.
Default: `false`
Type: Boolean
Required: No

 ** EngineLifecycleSupport **
The life cycle type for the DB cluster.
Valid Values:
+  `open-source-rds-extended-support` - The DB cluster is enrolled in Amazon RDS Extended Support.
+  `open-source-rds-extended-support-disabled` - The DB cluster isn't enrolled in Amazon RDS Extended Support.
Default: `open-source-rds-extended-support`
Type: String
Required: No

 ** KmsKeyId **
The AWS KMS key identifier to use to encrypt the DB cluster.
Default: The KMS key that encrypts the source. For `RestoreDBClusterGroupFromSnapshot`, that's the key of the member DB cluster snapshot. For `RestoreDBClusterGroupToPointInTime`, it's the key of the source DB cluster.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[a-zA-Z0-9_:\-\/]+`
Required: No

 ** Tags.Tag.N **
Tags to assign to the DB cluster.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** TagSpecifications.item.N **
Tags to assign to resources associated with the DB cluster.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## See Also
<a name="API_MemberClusterProvisioningConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/MemberClusterProvisioningConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/MemberClusterProvisioningConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/MemberClusterProvisioningConfiguration)
