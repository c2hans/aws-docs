---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_AgentCoreRuntimeTarget.html
---

# AgentCoreRuntimeTarget

An endpoint of the experiment's AgentCore Runtime.

## Contents
<a name="API_AgentCoreRuntimeTarget_Contents"></a>

 ** endpointArn **   <a name="cloudwatchomni-Type-AgentCoreRuntimeTarget-endpointArn"></a>
The ARN of the runtime endpoint. Must belong to the experiment's runtimeArn.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** requestTemplate **   <a name="cloudwatchomni-Type-AgentCoreRuntimeTarget-requestTemplate"></a>
The request sent to the agent for each turn, in the AgentCore datasetExecutionConfig format: a JSON object containing exactly one {{turn.input}} as a complete string value. The AgentCore default is {"prompt":"{{turn.input}}"}. An invalid template fails with a ValidationException.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10240.
Required: No

 ** version **   <a name="cloudwatchomni-Type-AgentCoreRuntimeTarget-version"></a>
The runtime version the endpoint pointed to. For hosted runs, output only and resolved when the run starts. Optional for reported runs.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_AgentCoreRuntimeTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/AgentCoreRuntimeTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/AgentCoreRuntimeTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/AgentCoreRuntimeTarget)
