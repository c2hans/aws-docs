---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_RevenueGroup.html
---

# RevenueGroup

A revenue breakdown for a single value of the groupBy dimension.

## Contents
<a name="API_RevenueGroup_Contents"></a>

 ** key **   <a name="appmonetization-Type-RevenueGroup-key"></a>
The value of the groupBy dimension for this row.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** subscriptionRevenue **   <a name="appmonetization-Type-RevenueGroup-subscriptionRevenue"></a>
The subscription revenue for this group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`
Required: Yes

 ** totalRevenue **   <a name="appmonetization-Type-RevenueGroup-totalRevenue"></a>
The total revenue for this group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`
Required: Yes

 ** usageRevenue **   <a name="appmonetization-Type-RevenueGroup-usageRevenue"></a>
The usage-based revenue for this group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`
Required: Yes

 ** users **   <a name="appmonetization-Type-RevenueGroup-users"></a>
The number of users attributed to this group.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_RevenueGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/RevenueGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/RevenueGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/RevenueGroup)
