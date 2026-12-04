---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_RoutingEndpointConfiguration.html
---

# RoutingEndpointConfiguration

The settings of the routing endpoint of a DB cluster group.

## Contents
<a name="API_RoutingEndpointConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** NetworkType **
The network type of the routing endpoint.
Default: `IPV4`
Type: String
Valid Values: `IPV4 | IPV6 | DUAL`
Required: No

 ** Parameters **  Parameters.entry.N.key (key)  Parameters.entry.N.value (value)
The routing parameters to set, as name-value pairs. The valid names depend on the database engine of the DB cluster group. For any parameter that you don't specify, Amazon RDS uses the default value for the engine.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** VpcSecurityGroupIds.VpcSecurityGroupId.N **
The IDs of the VPC security groups to associate with the routing endpoint. The default is the default security group for the VPC.
Type: Array of strings
Required: No

 ** VpcSubnetIds.SubnetIdentifier.N **
The IDs of the subnets in which to create the routing endpoint. Specify subnets in at least two Availability Zones of the same VPC.
Type: Array of strings
Required: No

## See Also
<a name="API_RoutingEndpointConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/RoutingEndpointConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/RoutingEndpointConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/RoutingEndpointConfiguration)
