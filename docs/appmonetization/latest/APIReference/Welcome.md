---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/Welcome.html
---

# Welcome

AWS App Monetization is a billing and entitlement service for applications that you build on AWS. You define pricing plans and usage metrics for an app, record usage as it occurs, and check whether a user is entitled to a feature. Your users subscribe, pay, and manage their billing through hosted pages that AWS App Monetization provides. The service also reports subscription, usage, revenue, and AWS infrastructure cost analytics for each app.

The API includes the following operations, grouped by the resource they act on and listed in the order in which you typically use them.

  **Apps**
An app holds the billing configuration for one application that you monetize: its plans, metrics, and prices. Changes are made to a draft and go live when you publish the draft.
+  [CreateApp](API_CreateApp.md) creates an app.
+  [GetApp](API_GetApp.md) returns the details of an app.
+  [ListApps](API_ListApps.md) returns the apps owned by the caller.
+  [UpdateApp](API_UpdateApp.md) updates an existing app.
+  [DeleteApp](API_DeleteApp.md) deletes an app.
+  [PublishDraft](API_PublishDraft.md) publishes the app's current draft configuration to live.

  **Metrics and usage events**
A metric defines a unit of usage that you meter for an app, such as requests or tokens. Usage events record that usage for a user.
+  [CreateMetric](API_CreateMetric.md) creates a usage metric definition for an app.
+  [GetMetric](API_GetMetric.md) returns the details of a metric.
+  [ListMetrics](API_ListMetrics.md) returns the metrics for an app.
+  [UpdateMetric](API_UpdateMetric.md) updates an existing metric.
+  [ArchiveMetric](API_ArchiveMetric.md) archives a metric, removing its definition from the app's draft configuration.
+  [PutEvent](API_PutEvent.md) records a usage event for a user of an app.
+  [PutAwsServiceEvent](API_PutAwsServiceEvent.md) records an AWS service usage event for cost attribution.
+  [PutCustomCharges](API_PutCustomCharges.md) adds developer-computed charges to the end user's next subscription invoice.

  **Plans**
A plan bundles a subscription price and billing cycle with the usage that the price includes. Users subscribe to published plans.
+  [CreatePlan](API_CreatePlan.md) creates a pricing plan for an app.
+  [GetPlan](API_GetPlan.md) returns the details of a plan.
+  [ListPlans](API_ListPlans.md) returns the plans for an app.
+  [UpdatePlan](API_UpdatePlan.md) updates an existing plan.
+  [ArchivePlan](API_ArchivePlan.md) archives a plan, removing it from the app's draft configuration.
+  [GetPlanRecommendation](API_GetPlanRecommendation.md) returns a recommended pricing model and plan set for an app.

  **One-time prices**
A one-time price is a usage pack that a user can buy once to add units of a metric.
+  [CreateOneTimePrice](API_CreateOneTimePrice.md) creates a one-time price for an app.
+  [GetOneTimePrice](API_GetOneTimePrice.md) returns the details of a one-time price.
+  [ListOneTimePrices](API_ListOneTimePrices.md) lists the one-time prices for an app.
+  [UpdateOneTimePrice](API_UpdateOneTimePrice.md) updates the definition of a one-time price.
+  [DeleteOneTimePrice](API_DeleteOneTimePrice.md) deletes a one-time price from an app.

  **Payment registration**
Before an app can sell a paid plan or one-time price, its owner registers the payment and tax details that payouts and invoices require. These operations create and read that registration.
+  [CreateAppPaymentRegistration](API_CreateAppPaymentRegistration.md) creates a hosted URL that an app owner uses to register payment and tax details.
+  [GetAppPaymentRegistration](API_GetAppPaymentRegistration.md) returns the current payment registration status and seller profile for an app.
+  [UpdateAppPaymentRegistration](API_UpdateAppPaymentRegistration.md) updates the payment and tax details on an app's payment registration.

  **Subscriptions and entitlements**
A subscription records the plan that a user is on. An entitlement decision tells your application whether a user may perform an action under that plan and why.
+  [CancelSubscription](API_CancelSubscription.md) cancels a user's subscription at the end of the current billing period.
+  [GetSubscription](API_GetSubscription.md) returns a user's current subscription and any pending change.
+  [GetSubscriptionHistory](API_GetSubscriptionHistory.md) returns the historical subscription records for a user.
+  [ListSubscriptions](API_ListSubscriptions.md) returns the subscriptions for an app.
+  [GetEntitlementDecision](API_GetEntitlementDecision.md) returns an entitlement decision for a user action, indicating whether the action is allowed and why.

  **Hosted checkout and billing portal**
These operations start a session on the hosted pages where users subscribe, make one-time purchases, and manage their billing, and return the URL to send the user to.
+  [CreateSubscriptionCheckoutSession](API_CreateSubscriptionCheckoutSession.md) subscribes a user to a plan or changes the user's current plan.
+  [CreateOneTimeCheckoutSession](API_CreateOneTimeCheckoutSession.md) creates a checkout session for a one-time purchase of usage packs or add-ons.
+  [CreateBillingPortalSession](API_CreateBillingPortalSession.md) creates a billing portal session for a user and returns the URL of the hosted billing portal to redirect the user to.

  **Analytics and cost tracking**
These operations report subscriptions, usage, revenue, and AWS infrastructure cost for an app, and record third-party costs that you declare.
+  [GetAppSubscriptionSummary](API_GetAppSubscriptionSummary.md) returns subscription counts for an app, grouped by status or by plan.
+  [GetAppUsageSummary](API_GetAppUsageSummary.md) returns usage for an app, grouped by metric, user, or time.
+  [GetMetricUsage](API_GetMetricUsage.md) returns a user's raw per-metric usage over a caller-supplied window.
+  [GetAppRevenueSummary](API_GetAppRevenueSummary.md) returns billed revenue for an app for a billing period, grouped by plan.
+  [GetAppInfraCostSummary](API_GetAppInfraCostSummary.md) returns AWS infrastructure cost for an app, grouped by service, user, or time.
+  [PutThirdPartyCost](API_PutThirdPartyCost.md) adds or updates a seller-declared third-party monthly cost for an app.
+  [GetThirdPartyCost](API_GetThirdPartyCost.md) returns a single third-party cost by its identifier.
+  [ListThirdPartyCosts](API_ListThirdPartyCosts.md) returns the third-party costs for an app.
+  [DeleteThirdPartyCost](API_DeleteThirdPartyCost.md) removes a third-party cost.

  **Tags**
Tags are key-value labels that you add to apps, plans, metrics, and one-time prices to organize them and to control access with tag-based policies.
+  [TagResource](API_TagResource.md) adds or overwrites tags on an app, pricing plan, billing metric, or one-time price.
+  [UntagResource](API_UntagResource.md) removes tags from an app, pricing plan, billing metric, or one-time price.
+  [ListTagsForResource](API_ListTagsForResource.md) lists the tags on an app, pricing plan, billing metric, or one-time price.

This document was last published on December 10, 2026.
