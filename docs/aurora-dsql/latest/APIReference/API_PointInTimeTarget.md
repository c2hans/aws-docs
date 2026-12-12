---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_PointInTimeTarget.html
---

# PointInTimeTarget

Specifies a point in a source cluster's history, either as a timestamp to millisecond precision or as a `Timespec` to nanosecond precision. Specify exactly one.

## Contents
<a name="API_PointInTimeTarget_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** timespec **   <a name="auroradsql-Type-PointInTimeTarget-timespec"></a>
The point in time, to nanosecond precision.
Type: [Timespec](API_Timespec.md) object
Required: No

 ** timestamp **   <a name="auroradsql-Type-PointInTimeTarget-timestamp"></a>
The point in time, to millisecond precision.
Type: Timestamp
Required: No

## See Also
<a name="API_PointInTimeTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/PointInTimeTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/PointInTimeTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/PointInTimeTarget)
