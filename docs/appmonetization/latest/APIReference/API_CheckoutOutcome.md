---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CheckoutOutcome.html
---

# CheckoutOutcome

The outcome of a subscription checkout. Exactly one member is set.

## Contents
<a name="API_CheckoutOutcome_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** paymentNotRequired **   <a name="appmonetization-Type-CheckoutOutcome-paymentNotRequired"></a>
The plan change needs no payment: a scheduled downgrade (effectiveAt is the next period boundary) or a change applied immediately or a no-op (effectiveAt is now).
Type: [SubscriptionChange](API_SubscriptionChange.md) object
Required: No

 ** paymentRequired **   <a name="appmonetization-Type-CheckoutOutcome-paymentRequired"></a>
The money must be collected (an upgrade with an amount due now, or a paid target that needs a card captured). Redirect the buyer to checkoutUrl.
Type: [CheckoutRedirect](API_CheckoutRedirect.md) object
Required: No

 ** planSelectionRequired **   <a name="appmonetization-Type-CheckoutOutcome-planSelectionRequired"></a>
The buyer must select a plan on the hosted pricing page at pricingUrl before checkout can proceed, because no planId was supplied.
Type: [PlanSelectionRedirect](API_PlanSelectionRedirect.md) object
Required: No

## See Also
<a name="API_CheckoutOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CheckoutOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CheckoutOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CheckoutOutcome)
