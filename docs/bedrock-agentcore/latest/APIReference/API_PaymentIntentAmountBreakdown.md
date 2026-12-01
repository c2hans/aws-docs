---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_PaymentIntentAmountBreakdown.html
---

# PaymentIntentAmountBreakdown

The parts of a payment intent's total that aren't line items. Each amount is optional, must be zero or more, and must be in the same currency as `totalAmount`.

## Contents
<a name="API_PaymentIntentAmountBreakdown_Contents"></a>

 ** discount **   <a name="BedrockAgentCore-Type-PaymentIntentAmountBreakdown-discount"></a>
The discount applied to the order, as a positive amount that is subtracted from the total.
Type: [PaymentIntentAmount](API_PaymentIntentAmount.md) object
Required: No

 ** shipping **   <a name="BedrockAgentCore-Type-PaymentIntentAmountBreakdown-shipping"></a>
The shipping charge for the order.
Type: [PaymentIntentAmount](API_PaymentIntentAmount.md) object
Required: No

 ** tax **   <a name="BedrockAgentCore-Type-PaymentIntentAmountBreakdown-tax"></a>
The tax charged on the order.
Type: [PaymentIntentAmount](API_PaymentIntentAmount.md) object
Required: No

## See Also
<a name="API_PaymentIntentAmountBreakdown_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/PaymentIntentAmountBreakdown)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/PaymentIntentAmountBreakdown)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/PaymentIntentAmountBreakdown)
