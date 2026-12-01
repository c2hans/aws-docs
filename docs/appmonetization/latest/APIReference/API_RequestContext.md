---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_RequestContext.html
---

# RequestContext

Where the inputs came from, and notes on them. None of these members changes a price, plan, verdict or confidence label; they only label and word the inputs in `summary` and `details`.

## Contents
<a name="API_RequestContext_Contents"></a>

 ** customerTypeDescriptions **   <a name="appmonetization-Type-RequestContext-customerTypeDescriptions"></a>
One line on who each customer type is, by `market.customerTypes` name. Absent for a type: only its name is shown.
Type: String to string map
Map Entries: Maximum number of 3 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Value Length Constraints: Minimum length of 1. Maximum length of 256.
Value Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: No

 ** expectedUsersBasis **   <a name="appmonetization-Type-RequestContext-expectedUsersBasis"></a>
Where `market.expectedUsers` came from. Absent: the rendered text labels it a rough guess from the app's category.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: No

 ** nonAwsCostsNote **   <a name="appmonetization-Type-RequestContext-nonAwsCostsNote"></a>
The developer's note on non-AWS costs. Absent: the rendered text says none were found (and names any `costs.unknown` items).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: No

 ** usageSources **   <a name="appmonetization-Type-RequestContext-usageSources"></a>
Whether each action's `typicalMonthlyUsage` is an estimate or was measured on a deployed app (the last 30 days' average per active user), by action name. Absent for an action: ESTIMATE.
Type: String to string map
Map Entries: Maximum number of 10 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[A-Za-z0-9_-]+`
Valid Values: `ESTIMATE | MEASURED`
Required: No

 ** valueBasis **   <a name="appmonetization-Type-RequestContext-valueBasis"></a>
How the value figures (`minutesSaved`, `moneySaved` or `valuePerUse`, and `valueShare`) were worked out, for example "drafting a reply by hand takes about 10 minutes". Shown on the Value row of `summary`, and with the value inputs in `details`. Absent: not shown.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: No

## See Also
<a name="API_RequestContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/RequestContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/RequestContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/RequestContext)
