---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_TokenRefreshConfigType.html
---

# TokenRefreshConfigType

Configuration for access token refresh.

## Contents
<a name="API_TokenRefreshConfigType_Contents"></a>

 ** refreshBeforeExpirySeconds **   <a name="bedrockagentcorecontrol-Type-TokenRefreshConfigType-refreshBeforeExpirySeconds"></a>
The number of seconds before the access token expires at which AgentCore Identity attempts to obtain a new access token. When the remaining lifetime of a stored access token is at or below this value, AgentCore Identity no longer returns the stored access token from the token vault. Instead, AgentCore Identity attempts to obtain a new access token.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 3600.
Required: Yes

## See Also
<a name="API_TokenRefreshConfigType_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/TokenRefreshConfigType)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/TokenRefreshConfigType)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/TokenRefreshConfigType)
