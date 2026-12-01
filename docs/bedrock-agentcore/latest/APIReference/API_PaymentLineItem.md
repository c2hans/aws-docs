---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_PaymentLineItem.html
---

# PaymentLineItem

A line item in a payment intent.

## Contents
<a name="API_PaymentLineItem_Contents"></a>

 ** amount **   <a name="BedrockAgentCore-Type-PaymentLineItem-amount"></a>
The unit price of one item. The line total is `amount` × `quantity`.
Type: [PaymentIntentAmount](API_PaymentIntentAmount.md) object
Required: Yes

 ** quantity **   <a name="BedrockAgentCore-Type-PaymentLineItem-quantity"></a>
The quantity of this line item. Must be at least 1.
Type: Integer
Valid Range: Minimum value of 1.
Required: Yes

 ** sku **   <a name="BedrockAgentCore-Type-PaymentLineItem-sku"></a>
The SKU of this line item.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## See Also
<a name="API_PaymentLineItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/PaymentLineItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/PaymentLineItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/PaymentLineItem)
