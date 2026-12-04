---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectRoute.html
---

# SseConnectRoute

Describes a route of an SSE connect.

## Contents
<a name="API_SseConnectRoute_Contents"></a>

 ** DestinationCidrBlock **   <a name="networkmanager-Type-SseConnectRoute-DestinationCidrBlock"></a>
The destination CIDR block of the route.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** Destinations **   <a name="networkmanager-Type-SseConnectRoute-Destinations"></a>
The destinations of the route.
Type: Array of [SseConnectRouteDestination](API_SseConnectRouteDestination.md) objects
Required: No

 ** Source **   <a name="networkmanager-Type-SseConnectRoute-Source"></a>
The source of the traffic that this route applies to. Valid values:
+  `SSE` – Traffic that the SSE connect receives from the SSE provider.
+  `ATTACHED_NETWORK` – Traffic that the SSE connect receives from an attached transit gateway or core network.
Type: String
Valid Values: `SSE | ATTACHED_NETWORK`
Required: No

## See Also
<a name="API_SseConnectRoute_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectRoute)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectRoute)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectRoute)
