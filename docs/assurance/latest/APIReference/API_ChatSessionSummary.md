---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ChatSessionSummary.html
---

# ChatSessionSummary

Summary of a chat session in list results.

## Contents
<a name="API_ChatSessionSummary_Contents"></a>

 ** lastMessageAt **   <a name="assurance-Type-ChatSessionSummary-lastMessageAt"></a>
The timestamp of the most recent message in the session.
Type: Timestamp
Required: Yes

 ** sequenceNumber **   <a name="assurance-Type-ChatSessionSummary-sequenceNumber"></a>
The current sequence number for the session.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

 ** sessionId **   <a name="assurance-Type-ChatSessionSummary-sessionId"></a>
The identifier of the chat session.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_]*`
Required: Yes

## See Also
<a name="API_ChatSessionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ChatSessionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ChatSessionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ChatSessionSummary)
