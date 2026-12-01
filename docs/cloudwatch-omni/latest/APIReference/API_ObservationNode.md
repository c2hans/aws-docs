---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ObservationNode.html
---

# ObservationNode

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A node affected by an observation.

## Contents
<a name="API_ObservationNode_Contents"></a>

 ** accountId **   <a name="cloudwatchomni-Type-ObservationNode-accountId"></a>
The account that owns the affected node.
Type: String
Required: Yes

 ** cloudProvider **   <a name="cloudwatchomni-Type-ObservationNode-cloudProvider"></a>
The cloud provider hosting the affected node.
Type: String
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-ObservationNode-name"></a>
The display name of the affected node.
Type: String
Required: Yes

 ** nodeType **   <a name="cloudwatchomni-Type-ObservationNode-nodeType"></a>
Whether the affected node is a service, a resource, or a remote service.
Type: String
Valid Values: `SERVICE | RESOURCE | REMOTE_SERVICE`
Required: Yes

 ** region **   <a name="cloudwatchomni-Type-ObservationNode-region"></a>
The region the affected node is in.
Type: String
Required: Yes

 ** nodeId **   <a name="cloudwatchomni-Type-ObservationNode-nodeId"></a>
The context graph identifier of the affected node, when the observation resolved to a node already in the graph.
Type: String
Required: No

 ** sourceAccountId **   <a name="cloudwatchomni-Type-ObservationNode-sourceAccountId"></a>
Account where the signal was detected (may differ for centralized monitoring).
Type: String
Required: No

## See Also
<a name="API_ObservationNode_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ObservationNode)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ObservationNode)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ObservationNode)
