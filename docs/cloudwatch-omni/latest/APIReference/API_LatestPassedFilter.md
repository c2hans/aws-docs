---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_LatestPassedFilter.html
---

# LatestPassedFilter

A filter for the run that latestPassed selects. When empty, selects the newest PASSED target run of the experiment on any endpoint.

## Contents
<a name="API_LatestPassedFilter_Contents"></a>

 ** endpointArn **   <a name="cloudwatchomni-Type-LatestPassedFilter-endpointArn"></a>
The ARN of an endpoint of the experiment's AgentCore runtime. Selects only runs whose target is this endpoint (TARGET\_MISMATCH otherwise).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_LatestPassedFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/LatestPassedFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/LatestPassedFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/LatestPassedFilter)
