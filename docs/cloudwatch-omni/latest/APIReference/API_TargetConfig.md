---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TargetConfig.html
---

# TargetConfig

The version of the experiment's target that a run tests. The member must match the experiment's target definition.

## Contents
<a name="API_TargetConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** agentCoreRuntime **   <a name="cloudwatchomni-Type-TargetConfig-agentCoreRuntime"></a>
An endpoint of the experiment's AgentCore Runtime.
Type: [AgentCoreRuntimeTarget](API_AgentCoreRuntimeTarget.md) object
Required: No

 ** custom **   <a name="cloudwatchomni-Type-TargetConfig-custom"></a>
A label for what was tried, for a custom target.
Type: [CustomTarget](API_CustomTarget.md) object
Required: No

 ** httpsEndpoint **   <a name="cloudwatchomni-Type-TargetConfig-httpsEndpoint"></a>
A URL of the experiment's HTTPS service.
Type: [HttpsEndpointTarget](API_HttpsEndpointTarget.md) object
Required: No

## See Also
<a name="API_TargetConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TargetConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TargetConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TargetConfig)
