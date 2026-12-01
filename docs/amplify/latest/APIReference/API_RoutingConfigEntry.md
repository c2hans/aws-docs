---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RoutingConfigEntry.html
---

# RoutingConfigEntry

An entry that maps a portion of traffic to a deployment.

## Contents
<a name="API_RoutingConfigEntry_Contents"></a>

 ** DeploymentId **   <a name="amplifygen3-Type-RoutingConfigEntry-DeploymentId"></a>
The ID of the deployment that receives the traffic.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`
Required: Yes

 ** Weight **   <a name="amplifygen3-Type-RoutingConfigEntry-Weight"></a>
The percentage of traffic to route to the deployment.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: Yes

## See Also
<a name="API_RoutingConfigEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RoutingConfigEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RoutingConfigEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RoutingConfigEntry)
