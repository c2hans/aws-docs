---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_TurnCountRange.html
---

# TurnCountRange

A range of turn counts. Each bound is from 1 to 100, and `min` can't be greater than `max`.

## Contents
<a name="API_TurnCountRange_Contents"></a>

 ** max **   <a name="BedrockAgentCore-Type-TurnCountRange-max"></a>
The maximum number of turns. The default is 100.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

 ** min **   <a name="BedrockAgentCore-Type-TurnCountRange-min"></a>
The minimum number of turns.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 100.
Required: No

## See Also
<a name="API_TurnCountRange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/TurnCountRange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/TurnCountRange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/TurnCountRange)
