---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AgenticRetrieveTraceEvent.html
---

# AgenticRetrieveTraceEvent

A progress event in an AgenticRetrieveStream response. It reports that a planning or retrieval step of the retrieval started, succeeded, or failed.

## Contents
<a name="API_AgenticRetrieveTraceEvent_Contents"></a>

 ** attributes **   <a name="context-Type-AgenticRetrieveTraceEvent-attributes"></a>
The step that the event reports on, the status of the step, and what happened in it.
Type: [AgenticRetrieveTraceEventAttributes](API_AgenticRetrieveTraceEventAttributes.md) object
Required: Yes

 ** id **   <a name="context-Type-AgenticRetrieveTraceEvent-id"></a>
Unique identifier for the event.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** occurredAt **   <a name="context-Type-AgenticRetrieveTraceEvent-occurredAt"></a>
When the event occurred.
Type: Timestamp
Required: Yes

## See Also
<a name="API_AgenticRetrieveTraceEvent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AgenticRetrieveTraceEvent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AgenticRetrieveTraceEvent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AgenticRetrieveTraceEvent)
