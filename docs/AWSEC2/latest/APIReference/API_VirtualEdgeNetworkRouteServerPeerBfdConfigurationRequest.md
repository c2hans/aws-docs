---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest.html
---

# VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest

Describes the Bidirectional Forwarding Detection (BFD) configuration for a virtual edge network route server peer.

## Contents
<a name="API_VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest_Contents"></a>

 ** Duration **
The minimum interval, in milliseconds, between BFD control packets. Valid values are from 100 to 30000. The default is 100.
Type: Integer
Required: No

 ** Multiplier **
The number of consecutive BFD control packets that can be missed before the peer is considered unavailable. Valid values are from 3 to 10. The default is 3.
Type: Integer
Required: No

## See Also
<a name="API_VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest)
