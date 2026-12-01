---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_TaskStatistics.html
---

# TaskStatistics

Counts for the task. The counts are final once the task reaches a terminal status.

## Contents
<a name="API_TaskStatistics_Contents"></a>

 ** numberOfChangeSetsAutoApproved **   <a name="context-Type-TaskStatistics-numberOfChangeSetsAutoApproved"></a>
The number of change sets that the agent context's curation policies published without review.
Type: Long
Valid Range: Minimum value of 0.
Required: No

 ** numberOfChangeSetsCreated **   <a name="context-Type-TaskStatistics-numberOfChangeSetsCreated"></a>
The number of change sets that the task has created.
Type: Long
Valid Range: Minimum value of 0.
Required: No

 ** numberOfDocumentsAnalyzed **   <a name="context-Type-TaskStatistics-numberOfDocumentsAnalyzed"></a>
The number of input documents that the task has analyzed.
Type: Long
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_TaskStatistics_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/TaskStatistics)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/TaskStatistics)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/TaskStatistics)
