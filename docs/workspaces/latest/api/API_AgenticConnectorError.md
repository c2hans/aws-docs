---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticConnectorError.html
---

# AgenticConnectorError

Describes an agentic connector that the service couldn't return.

## Contents
<a name="API_AgenticConnectorError_Contents"></a>

 ** AgenticConnectorId **   <a name="WorkSpaces-Type-AgenticConnectorError-AgenticConnectorId"></a>
The identifier of the connector.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: Yes

 ** ErrorCode **   <a name="WorkSpaces-Type-AgenticConnectorError-ErrorCode"></a>
The reason that the service couldn't return the item. `NOT_FOUND` indicates that the item doesn't exist or isn't available to your account.
Type: String
Valid Values: `NOT_FOUND`
Required: Yes

 ** Message **   <a name="WorkSpaces-Type-AgenticConnectorError-Message"></a>
A description of the error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## See Also
<a name="API_AgenticConnectorError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticConnectorError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticConnectorError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticConnectorError)
