---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_SvidCredentialProvider.html
---

# SvidCredentialProvider

A JSON Web Token SVID (JWT-SVID) credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using a JWT-SVID that represents the gateway's workload identity, scoped to the audience that you specify.

## Contents
<a name="API_SvidCredentialProvider_Contents"></a>

 ** audiences **   <a name="bedrockagentcorecontrol-Type-SvidCredentialProvider-audiences"></a>
The intended recipient of the web identity token. This value populates the `aud` claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use. Currently, you can specify only one audience.
Type: Array of strings
Array Members: Fixed number of 1 item.
Length Constraints: Minimum length of 1. Maximum length of 1000.
Required: No

 ** signingAlgorithm **   <a name="bedrockagentcorecontrol-Type-SvidCredentialProvider-signingAlgorithm"></a>
The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values:
+  `RS256` - RSA with SHA-256
+  `ES384` - ECDSA using the P-384 curve with SHA-384
Type: String
Valid Values: `RS256 | ES384`
Required: No

## See Also
<a name="API_SvidCredentialProvider_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/SvidCredentialProvider)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/SvidCredentialProvider)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/SvidCredentialProvider)
