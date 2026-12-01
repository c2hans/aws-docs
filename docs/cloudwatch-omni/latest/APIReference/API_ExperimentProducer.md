---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentProducer.html
---

# ExperimentProducer

The tool or system that runs a reported run's cases and reports their results.

## Contents
<a name="API_ExperimentProducer_Contents"></a>

 ** kind **   <a name="cloudwatchomni-Type-ExperimentProducer-kind"></a>
The kind of producer.
Type: String
Valid Values: `SDK | CUSTOM`
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-ExperimentProducer-name"></a>
The name of the producer, from 1 to 128 characters.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}]+`
Required: Yes

 ** externalId **   <a name="cloudwatchomni-Type-ExperimentProducer-externalId"></a>
The ID of the job in the producing system, such as a CI run ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

 ** version **   <a name="cloudwatchomni-Type-ExperimentProducer-version"></a>
The version of the producer, from 1 to 64 characters.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_ExperimentProducer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentProducer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentProducer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentProducer)
