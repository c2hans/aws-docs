---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectSseRegion.html
---

# SseConnectSseRegion

Describes a Region where an SSE connect peers with the SSE provider.

## Contents
<a name="API_SseConnectSseRegion_Contents"></a>

 ** PeerHealthStatus **   <a name="networkmanager-Type-SseConnectSseRegion-PeerHealthStatus"></a>
The health of the connection between the SSE connect and the SSE provider in the Region.
Type: String
Valid Values: `HEALTHY | UNHEALTHY`
Required: No

 ** RegionName **   <a name="networkmanager-Type-SseConnectSseRegion-RegionName"></a>
The name of the Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`
Required: No

## See Also
<a name="API_SseConnectSseRegion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectSseRegion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectSseRegion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectSseRegion)
