---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_DeliveredChangeRequest.html
---

# DeliveredChangeRequest

The state of a delivered pull or merge request, as Continuum last read it from GitHub or GitLab. Continuum reads it again each time a scan of the environment is queued.

## Contents
<a name="API_DeliveredChangeRequest_Contents"></a>

 ** checkedAt **   <a name="continuum-Type-DeliveredChangeRequest-checkedAt"></a>
When Continuum last read it from the provider.
Type: Timestamp
Required: Yes

 ** state **   <a name="continuum-Type-DeliveredChangeRequest-state"></a>
Whether the pull or merge request is still open, was merged, or was closed without being merged.
Type: String
Valid Values: `OPEN | MERGED | CLOSED`
Required: Yes

 ** closedAt **   <a name="continuum-Type-DeliveredChangeRequest-closedAt"></a>
When it was closed, merged or not. Absent while it is open.
Type: Timestamp
Required: No

 ** mergedAt **   <a name="continuum-Type-DeliveredChangeRequest-mergedAt"></a>
When it was merged. Present only when `state` is MERGED and the provider reported the time.
Type: Timestamp
Required: No

## See Also
<a name="API_DeliveredChangeRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/DeliveredChangeRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/DeliveredChangeRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/DeliveredChangeRequest)
