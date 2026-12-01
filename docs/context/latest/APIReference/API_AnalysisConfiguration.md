---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AnalysisConfiguration.html
---

# AnalysisConfiguration

Controls post-call analysis of the agent run.

## Contents
<a name="API_AnalysisConfiguration_Contents"></a>

 ** emitTrace **   <a name="context-Type-AnalysisConfiguration-emitTrace"></a>
Specifies whether AWS Context stores this call's agent trace for asynchronous analysis. Absent means ENABLED. A trace is stored only when the agent context's traceAnalysisConfig also has status and includeContextAgentTraces ENABLED.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

## See Also
<a name="API_AnalysisConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AnalysisConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AnalysisConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AnalysisConfiguration)
