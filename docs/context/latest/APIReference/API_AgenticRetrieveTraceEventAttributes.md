---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AgenticRetrieveTraceEventAttributes.html
---

# AgenticRetrieveTraceEventAttributes

The details of a trace event: the step it reports on, the status of the step, and the retrievals, warnings, and failures that the step produced.

## Contents
<a name="API_AgenticRetrieveTraceEventAttributes_Contents"></a>

 ** message **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-message"></a>
Human-readable description of the step's state.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 35000.
Required: Yes

 ** status **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-status"></a>
The status of the step. Valid values:
+  `IN_PROGRESS` - The step started.
+  `SUCCEEDED` - The step finished successfully.
+  `FAILED` - The step failed. `failures` describes why.
Type: String
Valid Values: `IN_PROGRESS | SUCCEEDED | FAILED`
Required: Yes

 ** step **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-step"></a>
The step of the agent loop that this event reports on. Valid values:
+  `Planning` - The agent is planning which retrievals to run.
+  `Retrieval` - The agent is running a retrieval.
Type: String
Valid Values: `Planning | Retrieval`
Required: Yes

 ** actions **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-actions"></a>
The retrievals the agent planned. Present on Planning events only.
Type: Array of [AgenticRetrieveAction](API_AgenticRetrieveAction.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** failures **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-failures"></a>
Problems that failed the step.
Type: Array of [AgenticRetrieveFailure](API_AgenticRetrieveFailure.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** warnings **   <a name="context-Type-AgenticRetrieveTraceEventAttributes-warnings"></a>
Problems that did not stop the step.
Type: Array of [AgenticRetrieveWarning](API_AgenticRetrieveWarning.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

## See Also
<a name="API_AgenticRetrieveTraceEventAttributes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AgenticRetrieveTraceEventAttributes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AgenticRetrieveTraceEventAttributes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AgenticRetrieveTraceEventAttributes)
