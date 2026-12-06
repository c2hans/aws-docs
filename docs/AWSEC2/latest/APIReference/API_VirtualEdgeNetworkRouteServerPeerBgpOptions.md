---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkRouteServerPeerBgpOptions.html
---

# VirtualEdgeNetworkRouteServerPeerBgpOptions

Describes the BGP options for a virtual edge network route server peer.

## Contents
<a name="API_VirtualEdgeNetworkRouteServerPeerBgpOptions_Contents"></a>

 ** bfdConfiguration **
The BFD configuration for the peer.
Type: [VirtualEdgeNetworkRouteServerPeerBfdConfiguration](API_VirtualEdgeNetworkRouteServerPeerBfdConfiguration.md) object
Required: No

 ** peerAsn **
The autonomous system number (ASN) of the peer.
Type: Long
Required: No

 ** peerLivenessDetection **
The method used to detect whether the peer is available.
Type: String
Valid Values: `bgp-keepalive | bfd`
Required: No

## See Also
<a name="API_VirtualEdgeNetworkRouteServerPeerBgpOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBgpOptions)
