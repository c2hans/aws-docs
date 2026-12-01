---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloReportError.html
---

# SloReportError

An SLO a BatchGetOmniSloReport request could not report on.

## Contents
<a name="API_SloReportError_Contents"></a>

 ** errorCode **   <a name="cloudwatchomni-Type-SloReportError-errorCode"></a>
Why the SLO could not be reported on.
Type: String
Valid Values: `NOT_FOUND`
Required: Yes

 ** message **   <a name="cloudwatchomni-Type-SloReportError-message"></a>
A description of the error.
Type: String
Required: Yes

 ** sloId **   <a name="cloudwatchomni-Type-SloReportError-sloId"></a>
The identifier of the SLO, as requested.
Type: String
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: Yes

## See Also
<a name="API_SloReportError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloReportError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloReportError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloReportError)
