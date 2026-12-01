---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_PaymentIntentAmount.html
---

# PaymentIntentAmount

A monetary amount and its currency, for a payment intent or a capture.

## Contents
<a name="API_PaymentIntentAmount_Contents"></a>

 ** currency **   <a name="BedrockAgentCore-Type-PaymentIntentAmount-currency"></a>
The currency of the amount. Valid values:
+  `USD` - US dollar.
+  `EUR` - Euro.
Type: String
Valid Values: `USD | EUR`
Required: Yes

 ** value **   <a name="BedrockAgentCore-Type-PaymentIntentAmount-value"></a>
The numeric value of the amount.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Pattern: `-?(0|[1-9][0-9]{0,17})(\.[0-9]{1,18})?`
Required: Yes

## See Also
<a name="API_PaymentIntentAmount_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/PaymentIntentAmount)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/PaymentIntentAmount)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/PaymentIntentAmount)
