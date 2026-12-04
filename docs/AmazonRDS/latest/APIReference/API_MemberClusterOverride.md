---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_MemberClusterOverride.html
---

# MemberClusterOverride

Settings for a specific DB cluster that is created when you restore a DB cluster group.

## Contents
<a name="API_MemberClusterOverride_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** SourceDBClusterResourceId **
The resource ID of the source DB cluster that these settings apply to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `cluster-[A-Z0-9]+`
Required: Yes

 ** DBClusterIdentifier **
The identifier of the DB cluster that is created from the source DB cluster.
Default: The identifier of the source DB cluster, followed by a hyphen and the last five characters of the identifier of the restored DB cluster group, in lowercase. If that identifier is already in use, Amazon RDS appends `-1`, `-2`, and so on.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[A-Za-z][0-9A-Za-z-:._]*`
Required: No

 ** ProvisioningConfiguration **
The settings to use for this DB cluster instead of `MemberClusterProvisioningConfiguration`.
Type: [MemberClusterProvisioningConfiguration](API_MemberClusterProvisioningConfiguration.md) object
Required: No

## See Also
<a name="API_MemberClusterOverride_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/MemberClusterOverride)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/MemberClusterOverride)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/MemberClusterOverride)
