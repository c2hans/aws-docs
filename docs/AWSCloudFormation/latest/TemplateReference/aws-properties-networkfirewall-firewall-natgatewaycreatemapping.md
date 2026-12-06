---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-networkfirewall-firewall-natgatewaycreatemapping.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::NetworkFirewall::Firewall NatGatewayCreateMapping

A public NAT gateway that Network Firewall creates for a proxy mode firewall in one Availability Zone. Specify the subnet, the Elastic IP addresses in `AllocationIds`, and one address in `PrivateIps` for each Elastic IP address. Each Elastic IP address and private IP address can appear only once.

The NAT gateway is a resource in your account. To change its IP addresses, use Amazon EC2 NAT gateway actions.

## Syntax
<a name="aws-properties-networkfirewall-firewall-natgatewaycreatemapping-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-networkfirewall-firewall-natgatewaycreatemapping-syntax.json"></a>

```json
{
  "[AllocationIds](#cfn-networkfirewall-firewall-natgatewaycreatemapping-allocationids)" : {{[ String, ... ]}},
  "[PrivateIps](#cfn-networkfirewall-firewall-natgatewaycreatemapping-privateips)" : {{[ String, ... ]}},
  "[SubnetId](#cfn-networkfirewall-firewall-natgatewaycreatemapping-subnetid)" : {{String}}
}
```

### YAML
<a name="aws-properties-networkfirewall-firewall-natgatewaycreatemapping-syntax.yaml"></a>

```yaml
  [AllocationIds](#cfn-networkfirewall-firewall-natgatewaycreatemapping-allocationids): {{
    - String}}
  [PrivateIps](#cfn-networkfirewall-firewall-natgatewaycreatemapping-privateips): {{
    - String}}
  [SubnetId](#cfn-networkfirewall-firewall-natgatewaycreatemapping-subnetid): {{String}}
```

## Properties
<a name="aws-properties-networkfirewall-firewall-natgatewaycreatemapping-properties"></a>

`AllocationIds`  <a name="cfn-networkfirewall-firewall-natgatewaycreatemapping-allocationids"></a>
The allocation IDs of the Elastic IP addresses for the NAT gateway, from 1 to 8. For each allocation ID, specify one address in `PrivateIps`.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `32`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PrivateIps`  <a name="cfn-networkfirewall-firewall-natgatewaycreatemapping-privateips"></a>
The private IPv4 addresses of the NAT gateway, one for each Elastic IP address in `AllocationIds`. The addresses must be in the subnet that you specify and can't be the subnet's reserved addresses. The first address is the primary address.
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `32`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SubnetId`  <a name="cfn-networkfirewall-firewall-natgatewaycreatemapping-subnetid"></a>
The ID of the subnet where Network Firewall creates the NAT gateway. The subnet must be in the firewall's VPC and can't be one of the firewall endpoint subnets. Each mapping must be in a different Availability Zone.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
