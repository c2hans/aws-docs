---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_MeasuredConversion.html
---

# MeasuredConversion

For a deployed app: how many of its users pay today.

## Contents
<a name="API_MeasuredConversion_Contents"></a>

 ** payingUsers **   <a name="appmonetization-Type-MeasuredConversion-payingUsers"></a>
Users who pay. At most `users`.
Type: Long
Valid Range: Minimum value of 0. Maximum value of 10000000000.
Required: Yes

 ** users **   <a name="appmonetization-Type-MeasuredConversion-users"></a>
Users of the app.
Type: Long
Valid Range: Minimum value of 1. Maximum value of 10000000000.
Required: Yes

## See Also
<a name="API_MeasuredConversion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/MeasuredConversion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/MeasuredConversion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/MeasuredConversion)
