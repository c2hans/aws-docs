---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest.html
---

# VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest

Describes the BGP options for a virtual edge network route server peer.

## Contents
<a name="API_VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest_Contents"></a>

 ** PeerAsn **
The autonomous system number (ASN) of the peer. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294.
Type: Long
Required: Yes

 ** BfdConfiguration **
The BFD configuration for the peer. You can specify this only when `PeerLivenessDetection` is `bfd`.
Type: [VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest](API_VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest.md) object
Required: No

 ** PeerLivenessDetection **
The method used to detect whether the peer is available. The default is `bgp-keepalive`.
Type: String
Valid Values: `bgp-keepalive | bfd`
Required: No

## See Also
<a name="API_VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest)
