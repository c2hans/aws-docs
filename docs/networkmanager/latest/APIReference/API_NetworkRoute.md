---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_NetworkRoute.html
---

# NetworkRoute

Describes a network route.

## Contents
<a name="API_NetworkRoute_Contents"></a>

 ** DestinationCidrBlock **   <a name="networkmanager-Type-NetworkRoute-DestinationCidrBlock"></a>
A unique identifier for the route, such as a CIDR block.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** Destinations **   <a name="networkmanager-Type-NetworkRoute-Destinations"></a>
The destinations.
Type: Array of [NetworkRouteDestination](API_NetworkRouteDestination.md) objects
Required: No

 ** DryRunChangeState **   <a name="networkmanager-Type-NetworkRoute-DryRunChangeState"></a>
How the route changes when the policy version is applied, compared to the current routes of the core network. Only `ListCoreNetworkDryRunRoutes` returns this value.
Possible values:
 `ADDED` - The policy version adds the route.
 `REMOVED` - The policy version removes the route.
 `UPDATED` - The policy version changes the route.
 `NO_CHANGES` - The policy version doesn't change the route.
Type: String
Valid Values: `ADDED | REMOVED | UPDATED | NO_CHANGES`
Required: No

 ** IsOverlappingRoute **   <a name="networkmanager-Type-NetworkRoute-IsOverlappingRoute"></a>
Indicates whether the route overlaps with another route, so that the route used to forward traffic can't be determined. Only `ListCoreNetworkDryRunRoutes` returns this value.
Type: Boolean
Required: No

 ** PrefixListId **   <a name="networkmanager-Type-NetworkRoute-PrefixListId"></a>
The ID of the prefix list.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** State **   <a name="networkmanager-Type-NetworkRoute-State"></a>
The route state. The possible values are `ACTIVE`, `BLACKHOLE`, and `PENDING_DEPLOYMENT`.
 `PENDING_DEPLOYMENT` - The route might not be installed, because routing policies or service insertion act on an overlapping CIDR block. The route is resolved only after the policy version is deployed. Only `ListCoreNetworkDryRunRoutes` returns this value.
Type: String
Valid Values: `ACTIVE | BLACKHOLE | PENDING_DEPLOYMENT`
Required: No

 ** Type **   <a name="networkmanager-Type-NetworkRoute-Type"></a>
The route type. The possible values are `PROPAGATED`, `STATIC`, and `SYSTEM`. A `SYSTEM` route is installed by the core network for the NAT CIDR block of an attachment's NAT rule.
Type: String
Valid Values: `PROPAGATED | STATIC | SYSTEM`
Required: No

## See Also
<a name="API_NetworkRoute_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/NetworkRoute)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/NetworkRoute)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/NetworkRoute)
