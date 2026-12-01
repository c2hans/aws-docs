---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticContextMetadata.html
---

# AgenticContextMetadata

Describes an agentic context, without its body.

## Contents
<a name="API_AgenticContextMetadata_Contents"></a>

 ** ContextType **   <a name="WorkSpaces-Type-AgenticContextMetadata-ContextType"></a>
The type of the context. Valid values:
+  `STEERING` – Guidance that shapes how the agent behaves.
+  `SKILL` – A reusable capability that the agent can use.
+  `WORKFLOW` – A multi-step procedure that the agent follows.
Type: String
Valid Values: `STEERING | SKILL | WORKFLOW`
Required: Yes

 ** CreatedAt **   <a name="WorkSpaces-Type-AgenticContextMetadata-CreatedAt"></a>
The time when the context was created.
Type: Timestamp
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-AgenticContextMetadata-Id"></a>
The identifier of the context.
Type: String
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgenticContextMetadata-Name"></a>
The name of the context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** TargetFilePath **   <a name="WorkSpaces-Type-AgenticContextMetadata-TargetFilePath"></a>
The name of the Markdown file that the context is written to on the WorkSpace, for example `code-review.md`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `^(?!\.\.?$)[A-Za-z0-9._-]+$`
Required: Yes

 ** UpdatedAt **   <a name="WorkSpaces-Type-AgenticContextMetadata-UpdatedAt"></a>
The time when the context was last updated.
Type: Timestamp
Required: Yes

 ** ContextBodySizeBytes **   <a name="WorkSpaces-Type-AgenticContextMetadata-ContextBodySizeBytes"></a>
The size of the context body, in UTF-8 bytes.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** Description **   <a name="WorkSpaces-Type-AgenticContextMetadata-Description"></a>
The description of the context.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_AgenticContextMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticContextMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticContextMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticContextMetadata)
