---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TargetDefinition.html
---

# TargetDefinition

The kind of target, with its identity.

## Contents
<a name="API_TargetDefinition_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** agentCoreRuntime **   <a name="cloudwatchomni-Type-TargetDefinition-agentCoreRuntime"></a>
An AgentCore Runtime, identified by its ARN.
Type: [AgentCoreRuntimeDefinition](API_AgentCoreRuntimeDefinition.md) object
Required: No

 ** custom **   <a name="cloudwatchomni-Type-TargetDefinition-custom"></a>
Any other target, such as a prompt, a model, or a script. Reported runs only.
Type: Structure
Required: No

 ** httpsEndpoint **   <a name="cloudwatchomni-Type-TargetDefinition-httpsEndpoint"></a>
A service reached over HTTPS, identified by its base URL.
Type: [HttpsEndpointDefinition](API_HttpsEndpointDefinition.md) object
Required: No

## See Also
<a name="API_TargetDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TargetDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TargetDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TargetDefinition)
