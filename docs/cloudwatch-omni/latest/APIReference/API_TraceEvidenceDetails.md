---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TraceEvidenceDetails.html
---

# TraceEvidenceDetails

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Fields specific to a trace anomaly's evidence window.

## Contents
<a name="API_TraceEvidenceDetails_Contents"></a>

 ** alarmedTools **   <a name="cloudwatchomni-Type-TraceEvidenceDetails-alarmedTools"></a>
Tools that also crossed their own threshold in this window. See topContributors for what accounted for the excess.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** alarmedToolsOmitted **   <a name="cloudwatchomni-Type-TraceEvidenceDetails-alarmedToolsOmitted"></a>
Tools that also alarmed beyond those listed in alarmedTools.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** errorCount **   <a name="cloudwatchomni-Type-TraceEvidenceDetails-errorCount"></a>
Failed calls in this window — the exact numerator behind an error-rate measurement. Kept rather than derived because reconstructing it from a rounded rate loses precision at high call volumes.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_TraceEvidenceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TraceEvidenceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TraceEvidenceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TraceEvidenceDetails)
