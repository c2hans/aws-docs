---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticPersonaConfigurationError.html
---

# AgenticPersonaConfigurationError

Describes an agentic persona configuration that the service couldn't return.

## Contents
<a name="API_AgenticPersonaConfigurationError_Contents"></a>

 ** AgenticPersonaConfigurationId **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationError-AgenticPersonaConfigurationId"></a>
The identifier of the persona configuration.
Type: String
Length Constraints: Minimum length of 14. Maximum length of 64.
Pattern: `^wsapc-[0-9a-z]{8,58}$`
Required: Yes

 ** ErrorCode **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationError-ErrorCode"></a>
The reason that the service couldn't return the item. `NOT_FOUND` indicates that the item doesn't exist or isn't available to your account.
Type: String
Valid Values: `NOT_FOUND`
Required: Yes

 ** Message **   <a name="WorkSpaces-Type-AgenticPersonaConfigurationError-Message"></a>
A description of the error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## See Also
<a name="API_AgenticPersonaConfigurationError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticPersonaConfigurationError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticPersonaConfigurationError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticPersonaConfigurationError)
