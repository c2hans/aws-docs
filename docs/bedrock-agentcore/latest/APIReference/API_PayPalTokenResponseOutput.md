---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_PayPalTokenResponseOutput.html
---

# PayPalTokenResponseOutput

PayPal token response, containing a short-lived OAuth 2.0 access token and the PayPal environment that the token is valid in.

## Contents
<a name="API_PayPalTokenResponseOutput_Contents"></a>

 ** bearerToken **   <a name="BedrockAgentCore-Type-PayPalTokenResponseOutput-bearerToken"></a>
A short-lived PayPal OAuth 2.0 access token, created from the client ID and client secret that the payment credential provider stores. Send it in the `Authorization` header of PayPal API requests as a bearer token.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

 ** environment **   <a name="BedrockAgentCore-Type-PayPalTokenResponseOutput-environment"></a>
The PayPal environment that the access token is valid in. Use the token only with that environment's API. Valid values:
+  `LIVE` - The PayPal live environment (`https://api-m.paypal.com`).
+  `SANDBOX` - The PayPal sandbox environment (`https://api-m.sandbox.paypal.com`).
Type: String
Valid Values: `LIVE | SANDBOX`
Required: No

 ** scope **   <a name="BedrockAgentCore-Type-PayPalTokenResponseOutput-scope"></a>
The OAuth 2.0 scopes granted to the access token, separated by spaces. Returned when PayPal provides them.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

 ** tokenExpiry **   <a name="BedrockAgentCore-Type-PayPalTokenResponseOutput-tokenExpiry"></a>
The time when the access token expires, as a Unix timestamp in seconds.
Type: Long
Required: No

## See Also
<a name="API_PayPalTokenResponseOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/PayPalTokenResponseOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/PayPalTokenResponseOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/PayPalTokenResponseOutput)
