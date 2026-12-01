---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ResponseStreamingConfiguration.html
---

# ResponseStreamingConfiguration

Specifies the settings that the gateway uses to send a streamed target response to the interceptor in batches.

## Contents
<a name="API_ResponseStreamingConfiguration_Contents"></a>

 ** maxEventsPerInvocation **   <a name="bedrockagentcorecontrol-Type-ResponseStreamingConfiguration-maxEventsPerInvocation"></a>
Specifies the maximum number of response events that the gateway sends to the interceptor in one invocation. The interceptor's output for the first batch determines the status code and headers of the response. The gateway ignores the status code and headers that the interceptor returns for later batches.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 8192.
Required: No

## See Also
<a name="API_ResponseStreamingConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/ResponseStreamingConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/ResponseStreamingConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/ResponseStreamingConfiguration)
