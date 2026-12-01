---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_BillableAction.html
---

# BillableAction

One billable action: something a user does that costs money to serve and can be charged for.

## Contents
<a name="API_BillableAction_Contents"></a>

 ** typicalMonthlyUsage **   <a name="appmonetization-Type-BillableAction-typicalMonthlyUsage"></a>
Typical number of units one user consumes per month.
Type: Double
Valid Range: Minimum value of 0.0001. Maximum value of 1000000000.
Required: Yes

 ** minutesSaved **   <a name="appmonetization-Type-BillableAction-minutesSaved"></a>
Minutes one unit saves a customer compared with doing the task by hand. Sets the value of one use, together with `hourlyRate` (required with it): `minutesSaved` / 60 x `hourlyRate` x the value share that `valueShare` describes. Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. Rejected with `valueKind` EXPERIENTIAL, as are `moneySaved` and `valuePerUse`. Absent: this action's value, if any, is `moneySaved` or `valuePerUse` (see `valuePerUse` for no value).
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000000000.
Required: No

 ** moneySaved **   <a name="appmonetization-Type-BillableAction-moneySaved"></a>
Money one use saves the buyer, in USD: what they would otherwise spend on it (a service, a contractor, compute or paid staff time). The server values one use at a share of it; the share is set server-side, not an input (`valueShare` does not apply). Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. Use `valuePerUse` when you have already worked out the dollar value of one use. Rejected with `valueKind` EXPERIENTIAL. Absent: this action's value, if any, is `minutesSaved` or `valuePerUse` (see `valuePerUse` for no value).
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000000.
Required: No

 ** name **   <a name="appmonetization-Type-BillableAction-name"></a>
Action name, used as the metric key in `plans`, `unitPrices` and `creditPacks`. Unique within the request. Required when there is more than one action. Absent with exactly one action: `usage`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: No

 ** unit **   <a name="appmonetization-Type-BillableAction-unit"></a>
Unit the action is counted in, for example `lesson` or `report`. Defaults to `name`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: No

 ** unitCost **   <a name="appmonetization-Type-BillableAction-unitCost"></a>
Cost to serve one unit, in USD. Give it on every action or on none: required when another action has `unitCost`, and when `costs.source` is ACTUALS, LIVE or ESTIMATE. Absent on every action: cost to serve is not checked (`costs.source` NONE). When any action's `unitCost` is 0, `costs.source` is required.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000000.
Required: No

 ** valuePerUse **   <a name="appmonetization-Type-BillableAction-valuePerUse"></a>
Value of one unit to a typical customer, in USD: the final dollar value of one use (`valueShare` does not apply), for an action that saves no time or money but has a dollar value (for example a lead worth 2 USD). Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. One of them is required when another action has a value basis (0 is allowed). When no action has a value basis and there is no experiential estimate (see `valueKind`), the price is based on cost (and comparables, if opted in, or `planOptions.publishedPrice`) and the confidence is LOW. For an action whose value is the time it saves, give `minutesSaved` instead; say how the figures were worked out in `context.valueBasis`. Rejected with `valueKind` EXPERIENTIAL.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000000.
Required: No

## See Also
<a name="API_BillableAction_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/BillableAction)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/BillableAction)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/BillableAction)
