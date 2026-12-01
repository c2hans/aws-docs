---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PendingChange.html
---

# PendingChange

A scheduled change that has not taken effect yet.

## Contents
<a name="API_PendingChange_Contents"></a>

 ** effectiveAt **   <a name="appmonetization-Type-PendingChange-effectiveAt"></a>
The time when the pending change takes effect, at the end of the current billing period.
Type: Timestamp
Required: Yes

 ** planId **   <a name="appmonetization-Type-PendingChange-planId"></a>
The plan the subscription moves to. Absent for a cancellation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: No

 ** planName **   <a name="appmonetization-Type-PendingChange-planName"></a>
Display name of planId's plan, when known.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

## See Also
<a name="API_PendingChange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PendingChange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PendingChange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PendingChange)
