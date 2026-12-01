---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PlanSelectionRedirect.html
---

# PlanSelectionRedirect

A redirect to the hosted pricing page for the buyer to select a plan.

## Contents
<a name="API_PlanSelectionRedirect_Contents"></a>

 ** pricingUrl **   <a name="appmonetization-Type-PlanSelectionRedirect-pricingUrl"></a>
A hosted pricing page URL that carries a session token or a single-use link in its fragment. The link works once, until expiresAt or the end of the session if sooner.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

 ** expiresAt **   <a name="appmonetization-Type-PlanSelectionRedirect-expiresAt"></a>
The time when the single-use link in `pricingUrl` expires, 10 minutes after it was created.
Type: Timestamp
Required: No

 ** sessionToken **   <a name="appmonetization-Type-PlanSelectionRedirect-sessionToken"></a>
The checkout session token carried in the fragment of pricingUrl. Absent when pricingUrl carries a single-use link instead.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: No

## See Also
<a name="API_PlanSelectionRedirect_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PlanSelectionRedirect)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PlanSelectionRedirect)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PlanSelectionRedirect)
