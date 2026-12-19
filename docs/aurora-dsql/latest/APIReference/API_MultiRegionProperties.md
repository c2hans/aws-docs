---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_MultiRegionProperties.html
---

# MultiRegionProperties

Defines the structure for multi-Region cluster configurations, including the peer clusters and, for a cluster that has a witness Region, the witness Region.

## Contents
<a name="API_MultiRegionProperties_Contents"></a>

 ** clusters **   <a name="auroradsql-Type-MultiRegionProperties-clusters"></a>
The Amazon Resource Names (ARNs) of the clusters in the multi-Region cluster, one cluster per AWS Region. In a request, specify the ARNs of the peer clusters. *GetCluster* returns the ARNs of all the clusters in the multi-Region cluster, including the cluster that you requested.
Type: Array of strings
Pattern: `arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}`
Required: No

 ** multiRegionEnabled **   <a name="auroradsql-Type-MultiRegionProperties-multiRegionEnabled"></a>
Specifies whether to create the cluster as part of a multi-Region cluster. To create a multi-Region cluster that has three peer Regions and no witness Region, set this property to `true` and omit `witnessRegion`. The cluster stays in the `PENDING_SETUP` state until you peer it with the other clusters by using *UpdateCluster*. For the steps, see [Create a three-Region cluster](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/multi-region-aws-cli.html#creating-three-region-clusters) in the *Aurora DSQL User Guide*.
Specify this property only in requests. *GetCluster* doesn't return `multiRegionEnabled`.
Aurora DSQL rejects the request in the following cases:
+ You provide `multiRegionProperties` without `multiRegionEnabled`, a `witnessRegion`, or `clusters`. To create a single-Region cluster, omit `multiRegionProperties`.
+ In *CreateCluster*, you set `multiRegionEnabled` to `false` and also provide a `witnessRegion` or a non-empty `clusters` list.
+ In *UpdateCluster*, you set `multiRegionEnabled` to `false`.
Removing `multiRegionProperties` doesn't change a multi-Region cluster into a single-Region cluster.
Type: Boolean
Required: No

 ** witnessRegion **   <a name="auroradsql-Type-MultiRegionProperties-witnessRegion"></a>
The AWS Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum.
This property applies only to a multi-Region cluster that has two peer Regions and a witness Region. A multi-Region cluster that has three peer Regions has no witness Region and doesn't include this property.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 50.
Required: No

## See Also
<a name="API_MultiRegionProperties_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/MultiRegionProperties)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/MultiRegionProperties)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/MultiRegionProperties)
