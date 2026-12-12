---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_ClusterSourceDetails.html
---

# ClusterSourceDetails

Contains information about the source that you created a cluster from, including the source cluster's ARN.

## Contents
<a name="API_ClusterSourceDetails_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** pointInTime **   <a name="auroradsql-Type-ClusterSourceDetails-pointInTime"></a>
The source cluster that the cluster was created from.
Type: [PointInTimeSourceDetails](API_PointInTimeSourceDetails.md) object
Required: No

## See Also
<a name="API_ClusterSourceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/ClusterSourceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/ClusterSourceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/ClusterSourceDetails)
