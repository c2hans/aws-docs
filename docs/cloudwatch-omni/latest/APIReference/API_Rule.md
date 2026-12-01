---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_Rule.html
---

# Rule

Top-level rule definition. Exactly one member is set.

Rule members are optional at the Smithy level to support PATCH semantics on UpdateAlert. Both rule kinds apply only the sub-blocks supplied; a present block replaces that block whole. CreateAlert requires a complete rule through service-side validation.

## Contents
<a name="API_Rule_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** sloRule **   <a name="cloudwatchomni-Type-Rule-sloRule"></a>
An alert on the burn rate or the error budget of a service level objective (SLO) in the same space. On UpdateAlert, omitted members stay unchanged and a supplied block replaces that block whole. An alert cannot switch between telemetryRule and sloRule.
Type: [SloRule](API_SloRule.md) object
Required: No

 ** telemetryRule **   <a name="cloudwatchomni-Type-Rule-telemetryRule"></a>
The telemetry-based rule definition.
Type: [TelemetryRule](API_TelemetryRule.md) object
Required: No

## See Also
<a name="API_Rule_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/Rule)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/Rule)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/Rule)
