---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticPersonaConfigurationSummary.html
---

# AgenticPersonaConfigurationSummary

Summary information about an agentic persona configuration.

## Contents
<a name="API_AgenticPersonaConfigurationSummary_Contents"></a>

 ** Id **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationSummary-Id"></a>
The identifier of the persona configuration.
Type: String
Length Constraints: Minimum length of 14. Maximum length of 64.
Pattern: `^wsapc-[0-9a-z]{8,58}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationSummary-Name"></a>
The name of the persona configuration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** Description **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationSummary-Description"></a>
The description of the persona configuration.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_AgenticPersonaConfigurationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticPersonaConfigurationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticPersonaConfigurationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticPersonaConfigurationSummary)
