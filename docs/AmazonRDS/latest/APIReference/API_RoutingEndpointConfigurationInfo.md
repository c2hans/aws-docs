---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_RoutingEndpointConfigurationInfo.html
---

# RoutingEndpointConfigurationInfo

Contains the details of the routing endpoint of a DB cluster group.

## Contents
<a name="API_RoutingEndpointConfigurationInfo_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Endpoint **
The DNS address of the router endpoint.
Type: String
Required: No

 ** NetworkType **
The network type of the routing endpoint.
Type: String
Valid Values: `IPV4 | IPV6 | DUAL`
Required: No

 ** Parameters **  Parameters.entry.N.key (key)  Parameters.entry.N.value (value)
The routing parameters of the routing endpoint, as name-value pairs. Includes parameters set to their default values.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** Port **
The port on which the routing endpoint accepts connections.
Type: Integer
Required: No

 ** ReaderEndpoint **
The DNS address of the reader router endpoint.
Type: String
Required: No

 ** Status **
The status of the routing endpoint.
Valid Values:
+  `creating` - Amazon RDS is creating the routing endpoint.
+  `available` - The routing endpoint is ready to use.
+  `modifying` - Amazon RDS is applying a change to the routing endpoint.
+  `deleting` - Amazon RDS is deleting the routing endpoint.
+  `incompatible-network` - Amazon RDS can't use the network settings of the routing endpoint, for example because a subnet or security group no longer exists.
+  `insufficient-resource-limits` - Amazon RDS can't create or update the routing endpoint because an AWS account quota was reached.
Type: String
Valid Values: `available | modifying | incompatible-network | insufficient-resource-limits | creating | deleting`
Required: No

 ** VpcId **
The ID of the VPC of the routing endpoint.
Type: String
Required: No

 ** VpcSecurityGroupIds.VpcSecurityGroupId.N **
The IDs of the VPC security groups that are associated with the routing endpoint.
Type: Array of strings
Required: No

 ** VpcSubnetIds.SubnetIdentifier.N **
The IDs of the subnets in which the routing endpoint is created.
Type: Array of strings
Required: No

## See Also
<a name="API_RoutingEndpointConfigurationInfo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/RoutingEndpointConfigurationInfo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/RoutingEndpointConfigurationInfo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/RoutingEndpointConfigurationInfo)
