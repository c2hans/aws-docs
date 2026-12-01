---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticConnectorSummary.html
---

# AgenticConnectorSummary

Summary information about an agentic connector.

## Contents
<a name="API_AgenticConnectorSummary_Contents"></a>

 ** ActivationStatus **   <a name="WorkSpaces-Type-AgenticConnectorSummary-ActivationStatus"></a>
The activation status of the connector for your account:
+  `ACTIVATED` – You activated the connector.
+  `DEACTIVATED` – You deactivated the connector.
+  `PENDING` – The service is activating the connector.
+  `PENDING_DELETE` – The service is deactivating the connector.
+  `ACTIVATION_ERROR` – The service couldn't activate the connector.
+  `DEACTIVATION_ERROR` – The service couldn't deactivate the connector.
Type: String
Valid Values: `ACTIVATED | DEACTIVATED | PENDING | PENDING_DELETE | ACTIVATION_ERROR | DEACTIVATION_ERROR`
Required: Yes

 ** AuthType **   <a name="WorkSpaces-Type-AgenticConnectorSummary-AuthType"></a>
How the connector authenticates:
+  `OAUTH` – The connector uses OAuth.
+  `API_KEY` – The connector uses an API key.
+  `NONE` – The connector doesn't require authentication.
Type: String
Valid Values: `OAUTH | API_KEY | NONE`
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-AgenticConnectorSummary-Id"></a>
The identifier of the connector.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgenticConnectorSummary-Name"></a>
The name of the connector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** ServerType **   <a name="WorkSpaces-Type-AgenticConnectorSummary-ServerType"></a>
Where the connector's server runs:
+  `HOSTED` – The server is accessed through a URL.
+  `LOCAL` – The server runs on the WorkSpace.
Type: String
Valid Values: `HOSTED | LOCAL`
Required: Yes

 ** Description **   <a name="WorkSpaces-Type-AgenticConnectorSummary-Description"></a>
The description of the connector.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_AgenticConnectorSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticConnectorSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticConnectorSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticConnectorSummary)
