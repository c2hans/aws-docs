---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondaryNetworkAclEntryRequest.html
---

# SecondaryNetworkAclEntryRequest

Describes an entry to add to a secondary network ACL.

## Contents
<a name="API_SecondaryNetworkAclEntryRequest_Contents"></a>

 ** Action **
The action to take on traffic that matches the entry.
Type: String
Valid Values: `allow | deny`
Required: No

 ** Direction **
The direction of traffic that the entry applies to.
Type: String
Valid Values: `ingress | egress`
Required: No

 ** IcmpTypeCode **
The ICMP type and code that the entry applies to. An ICMP type and code is required for ICMP (protocol 1) and ICMPv6 (protocol 58), and isn't accepted for any other protocol.
Type: [SecondaryNetworkAclEntryIcmpTypeCodeRequest](API_SecondaryNetworkAclEntryIcmpTypeCodeRequest.md) object
Required: No

 ** Ipv4CidrBlock **
The IPv4 CIDR block that the entry matches. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both, and it must match the address family of the secondary network ACL.
Type: String
Required: No

 ** Ipv6CidrBlock **
The IPv6 CIDR block that the entry matches. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both, and it must match the address family of the secondary network ACL.
Type: String
Required: No

 ** PortRange **
The range of ports that the entry applies to. A port range is required for TCP (protocol 6) and UDP (protocol 17), and isn't accepted for any other protocol.
Type: [SecondaryNetworkAclEntryPortRangeRequest](API_SecondaryNetworkAclEntryPortRangeRequest.md) object
Required: No

 ** Protocol **
The protocol number that the entry applies to. Specify `-1` for all protocols, or a protocol number from 0 to 255.
Type: Integer
Required: No

 ** RuleNumber **
The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number.
Constraints: Positive integer from 1 to 32766.
Type: Integer
Required: No

## See Also
<a name="API_SecondaryNetworkAclEntryRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondaryNetworkAclEntryRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondaryNetworkAclEntryRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondaryNetworkAclEntryRequest)
