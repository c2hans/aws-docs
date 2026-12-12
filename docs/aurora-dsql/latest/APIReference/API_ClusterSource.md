---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_ClusterSource.html
---

# ClusterSource

Specifies where a new cluster's data comes from. To create a cluster from a source cluster's data at a point in time, specify `pointInTime`. If you don't specify a source, the cluster is created empty.

## Contents
<a name="API_ClusterSource_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** pointInTime **   <a name="auroradsql-Type-ClusterSource-pointInTime"></a>
Creates the cluster from a source cluster's data at a point in time.
Type: [PointInTimeSource](API_PointInTimeSource.md) object
Required: No

## See Also
<a name="API_ClusterSource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/ClusterSource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/ClusterSource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/ClusterSource)
