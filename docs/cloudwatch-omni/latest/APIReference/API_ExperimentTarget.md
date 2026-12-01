---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentTarget.html
---

# ExperimentTarget

The target that an experiment tests. Each run specifies the version of the target it tests.

## Contents
<a name="API_ExperimentTarget_Contents"></a>

 ** definition **   <a name="cloudwatchomni-Type-ExperimentTarget-definition"></a>
The kind of target and its identity. Cannot be changed after the experiment is created.
Type: [TargetDefinition](API_TargetDefinition.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** environment **   <a name="cloudwatchomni-Type-ExperimentTarget-environment"></a>
The environment the target runs in, for example beta or prod. Copied, with serviceName, into every case and run record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}'\\]+`
Required: Yes

 ** serviceName **   <a name="cloudwatchomni-Type-ExperimentTarget-serviceName"></a>
The service.name of the target's spans. Copied, with environment, into every case and run record. Control characters, apostrophes and backslashes are not allowed, because this value and environment are matched against span attributes and interpolated into telemetry query filters.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}'\\]+`
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-ExperimentTarget-name"></a>
A display name for the target.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

## See Also
<a name="API_ExperimentTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentTarget)
