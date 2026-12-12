---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_PointInTimeSourceDetails.html
---

# PointInTimeSourceDetails

Contains information about the source cluster that you created a cluster from.

## Contents
<a name="API_PointInTimeSourceDetails_Contents"></a>

 ** sourceClusterArn **   <a name="auroradsql-Type-PointInTimeSourceDetails-sourceClusterArn"></a>
The ARN of the source cluster.
Type: String
Pattern: `arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}`
Required: Yes

## See Also
<a name="API_PointInTimeSourceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/PointInTimeSourceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/PointInTimeSourceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/PointInTimeSourceDetails)
