---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondaryNetworkAclEntry.html
---

# SecondaryNetworkAclEntry

Describes an entry in a secondary network ACL.

## Contents
<a name="API_SecondaryNetworkAclEntry_Contents"></a>

 ** action **
The action to take on traffic that matches the entry.
Type: String
Valid Values: `allow | deny`
Required: No

 ** direction **
The direction of traffic that the entry applies to.
Type: String
Valid Values: `ingress | egress`
Required: No

 ** icmpTypeCode **
The ICMP type and code that the entry applies to. Returned only for entries that specify the ICMP (protocol 1) or ICMPv6 (protocol 58) protocol.
Type: [SecondaryNetworkAclEntryIcmpTypeCode](API_SecondaryNetworkAclEntryIcmpTypeCode.md) object
Required: No

 ** ipv4CidrBlock **
The IPv4 CIDR block that the entry matches.
Type: String
Required: No

 ** ipv6CidrBlock **
The IPv6 CIDR block that the entry matches.
Type: String
Required: No

 ** ownerId **
The ID of the AWS account that owns the secondary network ACL.
Type: String
Required: No

 ** portRange **
The range of ports that the entry applies to. For a protocol other than TCP (protocol 6) or UDP (protocol 17), `from` and `to` are both `-1`.
Type: [SecondaryNetworkAclEntryPortRange](API_SecondaryNetworkAclEntryPortRange.md) object
Required: No

 ** protocol **
The protocol number that the entry applies to.
Type: Integer
Required: No

 ** ruleNumber **
The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number.
Type: Integer
Required: No

 ** secondaryNetworkAclId **
The ID of the secondary network ACL.
Type: String
Required: No

## See Also
<a name="API_SecondaryNetworkAclEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondaryNetworkAclEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondaryNetworkAclEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondaryNetworkAclEntry)
