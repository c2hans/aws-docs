---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_ClusterStatusReason.html
---

# ClusterStatusReason

Contains the reason that a cluster is in its current status. *GetCluster* returns it when the status is `FAILED`, for example when a cluster that you create from a source can't be restored.

## Contents
<a name="API_ClusterStatusReason_Contents"></a>

 ** error **   <a name="auroradsql-Type-ClusterStatusReason-error"></a>
The reason code. For what each code means, see [Troubleshooting point-in-time restore failures](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/point-in-time-recovery.html#pitr-restore-failures) in the *Aurora DSQL User Guide*.
Type: String
Valid Values: `SOURCE_CMK_INACCESSIBLE | CLUSTER_CMK_INACCESSIBLE | REMOTE_CLUSTER_SOURCE_CMK_INACCESSIBLE | REMOTE_CLUSTER_CMK_INACCESSIBLE | SOURCE_TIME_OUT_OF_RANGE | REMOTE_CLUSTER_SOURCE_TIME_OUT_OF_RANGE | REMOTE_SOURCE_CLUSTER_ID_MISMATCH | REMOTE_SOURCE_TIME_MISMATCH | REMOTE_SOURCE_PRESENCE_MISMATCH | INTERNAL_ERROR`
Required: Yes

## See Also
<a name="API_ClusterStatusReason_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/ClusterStatusReason)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/ClusterStatusReason)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/ClusterStatusReason)
