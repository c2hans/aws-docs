---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticConnectorOAuthConfig.html
---

# AgenticConnectorOAuthConfig

Describes the OAuth settings of an agentic connector.

## Contents
<a name="API_AgenticConnectorOAuthConfig_Contents"></a>

 ** AuthorizationUrl **   <a name="WorkSpaces-Type-AgenticConnectorOAuthConfig-AuthorizationUrl"></a>
The OAuth authorization URL.
Type: String
Length Constraints: Maximum length of 2048.
Required: No

 ** ClientId **   <a name="WorkSpaces-Type-AgenticConnectorOAuthConfig-ClientId"></a>
The OAuth client ID.
Type: String
Length Constraints: Maximum length of 256.
Required: No

 ** ClientSecretArn **   <a name="WorkSpaces-Type-AgenticConnectorOAuthConfig-ClientSecretArn"></a>
The Amazon Resource Name (ARN) of the AWS Secrets Manager secret that holds the OAuth client secret.
Type: String
Pattern: `^arn:aws[a-z-]{0,7}:secretsmanager:[A-za-z0-9_/.-]{0,63}:[A-za-z0-9_/.-]{0,63}:secret:[A-Za-z0-9][A-za-z0-9_/.-]{8,519}$`
Required: No

 ** Scopes **   <a name="WorkSpaces-Type-AgenticConnectorOAuthConfig-Scopes"></a>
The OAuth scopes to request.
Type: Array of strings
Array Members: Maximum number of 50 items.
Length Constraints: Maximum length of 256.
Required: No

 ** TokenUrl **   <a name="WorkSpaces-Type-AgenticConnectorOAuthConfig-TokenUrl"></a>
The OAuth token URL.
Type: String
Length Constraints: Maximum length of 2048.
Required: No

## See Also
<a name="API_AgenticConnectorOAuthConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticConnectorOAuthConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticConnectorOAuthConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticConnectorOAuthConfig)
