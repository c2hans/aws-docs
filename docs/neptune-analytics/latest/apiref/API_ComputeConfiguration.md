---
source_url: https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_ComputeConfiguration.html
---

# ComputeConfiguration

The compute configuration of a graph. A graph is either a provisioned graph or a graph session.

## Contents
<a name="API_ComputeConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** graphSession **   <a name="neptunegraph-Type-ComputeConfiguration-graphSession"></a>
Configuration for a graph session. A graph session uses ephemeral compute that is bootstrapped when a query is sent to the graph. The compute is automatically stopped after a few minutes with no traffic; the next query bootstraps the compute again. Queries that bootstrap the compute are subject to cold start latency.
Type: [GraphSessionConfiguration](API_GraphSessionConfiguration.md) object
Required: No

 ** provisionedGraph **   <a name="neptunegraph-Type-ComputeConfiguration-provisionedGraph"></a>
Configuration for a provisioned graph. A provisioned graph uses dedicated compute that is always available. Use provisioned graphs for workloads that require higher memory or predictable latency.
Type: [ProvisionedGraphConfiguration](API_ProvisionedGraphConfiguration.md) object
Required: No

## See Also
<a name="API_ComputeConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/neptune-graph-2023-11-29/ComputeConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/neptune-graph-2023-11-29/ComputeConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/neptune-graph-2023-11-29/ComputeConfiguration)
