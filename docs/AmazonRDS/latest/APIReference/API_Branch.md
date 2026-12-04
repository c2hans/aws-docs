---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_Branch.html
---

# Branch

Contains the details of a branch of an Aurora PostgreSQL DB cluster.

This data type is used as a response element in the `CreateBranch`, `DeleteBranch`, and `DescribeBranches` actions.

## Contents
<a name="API_Branch_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** BranchArn **
The Amazon Resource Name (ARN) of the branch.
Type: String
Required: No

 ** BranchCreateTime **
The time when the branch was created, in Universal Coordinated Time (UTC).
Type: Timestamp
Required: No

 ** BranchExpiryTime **
The time when the branch expires, in Universal Coordinated Time (UTC). Amazon RDS deletes the branch at this time.
Type: Timestamp
Required: No

 ** BranchName **
The name of the branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Required: No

 ** BranchResourceId **
The AWS Region-unique, immutable identifier of the branch.
Type: String
Required: No

 ** DBClusterParameterGroup **
The name of the DB cluster parameter group of the branch.
Type: String
Required: No

 ** DBSubnetGroup **
The name of the DB subnet group of the branch.
Type: String
Required: No

 ** Endpoint **
The DNS address of the branch. Connect to the branch at this address.
Type: String
Required: No

 ** Engine **
The database engine of the branch.
Type: String
Required: No

 ** EngineVersion **
The version of the database engine of the branch.
Type: String
Required: No

 ** HttpEndpointEnabled **
Indicates whether you can use the RDS Data API through the HTTP endpoint of the branch.
Type: Boolean
Required: No

 ** IAMDatabaseAuthenticationEnabled **
Indicates whether mapping of AWS Identity and Access Management (IAM) accounts to database accounts is enabled for the branch.
Type: Boolean
Required: No

 ** InternetAccessGatewayEnabled **
Indicates whether the branch has internet-based connectivity enabled through an internet access gateway. With an internet access gateway, you connect to the branch over the internet without a VPC.
Type: Boolean
Required: No

 ** Port **
The port that the branch listens on.
Type: Integer
Required: No

 ** RootArn **
The Amazon Resource Name (ARN) of the root DB cluster of the branch.
Type: String
Required: No

 ** ScalingConfiguration **
The capacity settings of the branch.
Type: [BranchScalingConfiguration](API_BranchScalingConfiguration.md) object
Required: No

 ** SourceArn **
The Amazon Resource Name (ARN) of the source of the branch: the root DB cluster, or the branch that the branch was created from.
Type: String
Required: No

 ** Status **
The status of the branch.
The branch status can be one of the following values:
creating
The branch is being created.
available
The branch is ready for use.
deleting
The branch is being deleted.
failed
The branch couldn't be created.
insufficient-capacity
The branch couldn't be created because there wasn't enough capacity. Delete the branch and try again later.
incompatible-network
The branch couldn't be created because of the network configuration of the source DB cluster.
Type: String
Valid Values: `creating | available | deleting | failed | insufficient-capacity | incompatible-network`
Required: No

 ** TagList.Tag.N **
The tags assigned to the branch.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** TtlSeconds **
The time to live (TTL) of the branch, in seconds after the branch was created.
Type: Long
Required: No

 ** VpcSecurityGroups.VpcSecurityGroupMembership.N **
The VPC security groups of the branch.
Type: Array of [VpcSecurityGroupMembership](API_VpcSecurityGroupMembership.md) objects
Required: No

## See Also
<a name="API_Branch_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/Branch)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/Branch)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/Branch)
