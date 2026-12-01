---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticContextSummary.html
---

# AgenticContextSummary

Summary information about an agentic context.

## Contents
<a name="API_AgenticContextSummary_Contents"></a>

 ** ContextType **   <a name="WorkSpaces-Type-AgenticContextSummary-ContextType"></a>
The type of the context. Valid values:
+  `STEERING` – Guidance that shapes how the agent behaves.
+  `SKILL` – A reusable capability that the agent can use.
+  `WORKFLOW` – A multi-step procedure that the agent follows.
Type: String
Valid Values: `STEERING | SKILL | WORKFLOW`
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-AgenticContextSummary-Id"></a>
The identifier of the context.
Type: String
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgenticContextSummary-Name"></a>
The name of the context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** Description **   <a name="WorkSpaces-Type-AgenticContextSummary-Description"></a>
The description of the context.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_AgenticContextSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticContextSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticContextSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticContextSummary)
