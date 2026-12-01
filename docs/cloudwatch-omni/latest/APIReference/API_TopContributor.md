---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TopContributor.html
---

# TopContributor

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

One contributor to the anomalous excess in an evidence window, and the share of that excess it accounts for.

## Contents
<a name="API_TopContributor_Contents"></a>

 ** dimension **   <a name="cloudwatchomni-Type-TopContributor-dimension"></a>
The dimension this contributor is a value of.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** name **   <a name="cloudwatchomni-Type-TopContributor-name"></a>
The contributor's name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** share **   <a name="cloudwatchomni-Type-TopContributor-share"></a>
Share attributed to this contributor, from 0.0 to 1.0. The basis differs by dimension: a tool share is a share of the anomalous excess, while an error-class or status-code share is a share of the total. The total is not on the response, so the bases cannot be reconciled — compare shares within a dimension, and do not sum across dimensions.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

## See Also
<a name="API_TopContributor_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TopContributor)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TopContributor)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TopContributor)
