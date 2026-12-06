---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondarySubnetIpv6CidrBlockAssociation.html
---

# SecondarySubnetIpv6CidrBlockAssociation

Describes an IPv6 CIDR block associated with a secondary subnet.

## Contents
<a name="API_SecondarySubnetIpv6CidrBlockAssociation_Contents"></a>

 ** associationId **
The association ID for the IPv6 CIDR block.
Type: String
Required: No

 ** ipv6CidrBlock **
The IPv6 CIDR block.
Type: String
Required: No

 ** state **
The state of the CIDR block association.
Type: String
Valid Values: `associating | associated | association-failed | disassociating | disassociated | disassociation-failed`
Required: No

 ** stateReason **
The reason for the current state of the CIDR block association.
Type: String
Required: No

## See Also
<a name="API_SecondarySubnetIpv6CidrBlockAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondarySubnetIpv6CidrBlockAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondarySubnetIpv6CidrBlockAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondarySubnetIpv6CidrBlockAssociation)
