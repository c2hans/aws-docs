---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_LogEvidenceDetails.html
---

# LogEvidenceDetails

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Fields specific to a log anomaly's evidence window.

## Contents
<a name="API_LogEvidenceDetails_Contents"></a>

 ** statusClass **   <a name="cloudwatchomni-Type-LogEvidenceDetails-statusClass"></a>
The class of HTTP status code a status-code anomaly counted: "1xx" through "5xx". Open-ended — treat an unrecognized value as opaque rather than failing.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16.
Required: No

 ** statusCodeField **   <a name="cloudwatchomni-Type-LogEvidenceDetails-statusCodeField"></a>
The name of the log field the status codes were read from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## See Also
<a name="API_LogEvidenceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/LogEvidenceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/LogEvidenceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/LogEvidenceDetails)
