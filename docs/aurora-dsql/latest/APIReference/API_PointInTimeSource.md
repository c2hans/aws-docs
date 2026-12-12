---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_PointInTimeSource.html
---

# PointInTimeSource

Specifies the source cluster and the point in its history to create a new cluster from. The point in time must be within the source cluster's recovery window. Creating a cluster from a source doesn't change the source cluster.

## Contents
<a name="API_PointInTimeSource_Contents"></a>

 ** sourceClusterIdentifier **   <a name="auroradsql-Type-PointInTimeSource-sourceClusterIdentifier"></a>
The source cluster's ID or ARN. You can specify the source cluster as either of the following:
+ The source cluster ID.
+ The source cluster ARN.
The source cluster must be in the same partition, AWS Region, and account as the new cluster. You can specify a deleted cluster until its `recoverableUntil` time.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** target **   <a name="auroradsql-Type-PointInTimeSource-target"></a>
The point in the source cluster's history to create the cluster from.
Type: [PointInTimeTarget](API_PointInTimeTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## See Also
<a name="API_PointInTimeSource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/PointInTimeSource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/PointInTimeSource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/PointInTimeSource)
