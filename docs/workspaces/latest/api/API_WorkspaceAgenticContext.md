---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_WorkspaceAgenticContext.html
---

# WorkspaceAgenticContext

Describes an agentic context associated with a WorkSpace.

## Contents
<a name="API_WorkspaceAgenticContext_Contents"></a>

 ** ContextType **   <a name="WorkSpaces-Type-WorkspaceAgenticContext-ContextType"></a>
The type of the context. Valid values:
+  `STEERING` – Guidance that shapes how the agent behaves.
+  `SKILL` – A reusable capability that the agent can use.
+  `WORKFLOW` – A multi-step procedure that the agent follows.
Type: String
Valid Values: `STEERING | SKILL | WORKFLOW`
Required: Yes

 ** FileName **   <a name="WorkSpaces-Type-WorkspaceAgenticContext-FileName"></a>
The name of the Markdown file that the context is written to on the WorkSpace.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `^(?!\.\.?$)[A-Za-z0-9._-]+$`
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-WorkspaceAgenticContext-Id"></a>
The identifier of the context.
Type: String
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-WorkspaceAgenticContext-Name"></a>
The name of the context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

## See Also
<a name="API_WorkspaceAgenticContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/WorkspaceAgenticContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/WorkspaceAgenticContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/WorkspaceAgenticContext)
