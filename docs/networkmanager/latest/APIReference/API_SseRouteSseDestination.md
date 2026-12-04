---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseRouteSseDestination.html
---

# SseRouteSseDestination

Describes an SSE provider route destination.

## Contents
<a name="API_SseRouteSseDestination_Contents"></a>

 ** SseRegion **   <a name="networkmanager-Type-SseRouteSseDestination-SseRegion"></a>
The Region of the SSE provider destination.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[\s\S]*`
Required: No

 ** SseRouteType **   <a name="networkmanager-Type-SseRouteSseDestination-SseRouteType"></a>
The type of SSE provider route. Valid values:
+  `DEFAULT` – A default route that sends traffic from your network to the SSE provider.
+  `SNAT` – A route for the source NAT (SNAT) prefixes that the SSE provider assigned to your account.
Type: String
Valid Values: `SNAT | DEFAULT`
Required: No

 ** SseVendor **   <a name="networkmanager-Type-SseRouteSseDestination-SseVendor"></a>
The SSE provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

## See Also
<a name="API_SseRouteSseDestination_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseRouteSseDestination)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseRouteSseDestination)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseRouteSseDestination)
