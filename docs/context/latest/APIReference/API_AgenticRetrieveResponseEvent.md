---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AgenticRetrieveResponseEvent.html
---

# AgenticRetrieveResponseEvent

A chunk of the generated answer text.

## Contents
<a name="API_AgenticRetrieveResponseEvent_Contents"></a>

 ** text **   <a name="context-Type-AgenticRetrieveResponseEvent-text"></a>
The next chunk of the generated answer. Concatenate the `text` of every response event, in the order received, to get the complete answer, which the final `result` event also returns.
Type: String
Required: Yes

## See Also
<a name="API_AgenticRetrieveResponseEvent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AgenticRetrieveResponseEvent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AgenticRetrieveResponseEvent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AgenticRetrieveResponseEvent)
