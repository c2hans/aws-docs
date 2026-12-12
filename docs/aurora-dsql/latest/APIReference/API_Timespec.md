---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_Timespec.html
---

# Timespec

Specifies a point in time to nanosecond precision, as a number of whole seconds since the Unix epoch (1970-01-01T00:00:00Z) plus a number of nanoseconds within that second. Use it when you need finer precision than a timestamp.

## Contents
<a name="API_Timespec_Contents"></a>

 ** seconds **   <a name="auroradsql-Type-Timespec-seconds"></a>
The number of whole seconds since the Unix epoch (1970-01-01T00:00:00Z). The maximum value is 9999-12-31T23:59:59Z.
Type: Long
Valid Range: Minimum value of 0. Maximum value of 253402300799.
Required: Yes

 ** nanoseconds **   <a name="auroradsql-Type-Timespec-nanoseconds"></a>
The number of nanoseconds after `seconds`. The default is 0.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 999999999.
Required: No

## See Also
<a name="API_Timespec_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/Timespec)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/Timespec)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/Timespec)
