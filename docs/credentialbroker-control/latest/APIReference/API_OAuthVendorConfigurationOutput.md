---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_OAuthVendorConfigurationOutput.html
---

# OAuthVendorConfigurationOutput

A provider's vendor configuration as stored. The member that is set matches the provider's vendor, which is fixed at creation. Each member reports the OAuth endpoints the service resolved, and reports client secrets as Secrets Manager ARNs rather than values.

## Contents
<a name="API_OAuthVendorConfigurationOutput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** atlassianConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-atlassianConfiguration"></a>
Configuration of an Atlassian provider.
Type: [AtlassianOAuthConfigurationOutput](API_AtlassianOAuthConfigurationOutput.md) object
Required: No

 ** cognitoConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-cognitoConfiguration"></a>
Configuration of an Amazon Cognito provider.
Type: [CognitoOAuthConfigurationOutput](API_CognitoOAuthConfigurationOutput.md) object
Required: No

 ** customConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-customConfiguration"></a>
Configuration of a provider for any other OAuth authorization server.
Type: [CustomOAuthConfigurationOutput](API_CustomOAuthConfigurationOutput.md) object
Required: No

 ** githubConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-githubConfiguration"></a>
Configuration of a GitHub provider.
Type: [GithubOAuthConfigurationOutput](API_GithubOAuthConfigurationOutput.md) object
Required: No

 ** googleConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-googleConfiguration"></a>
Configuration of a Google provider.
Type: [GoogleOAuthConfigurationOutput](API_GoogleOAuthConfigurationOutput.md) object
Required: No

 ** linkedinConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-linkedinConfiguration"></a>
Configuration of a LinkedIn provider.
Type: [LinkedinOAuthConfigurationOutput](API_LinkedinOAuthConfigurationOutput.md) object
Required: No

 ** microsoftConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-microsoftConfiguration"></a>
Configuration of a Microsoft Entra ID provider.
Type: [MicrosoftOAuthConfigurationOutput](API_MicrosoftOAuthConfigurationOutput.md) object
Required: No

 ** oktaConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-oktaConfiguration"></a>
Configuration of an Okta provider.
Type: [OktaOAuthConfigurationOutput](API_OktaOAuthConfigurationOutput.md) object
Required: No

 ** salesforceConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-salesforceConfiguration"></a>
Configuration of a Salesforce provider.
Type: [SalesforceOAuthConfigurationOutput](API_SalesforceOAuthConfigurationOutput.md) object
Required: No

 ** slackConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationOutput-slackConfiguration"></a>
Configuration of a Slack provider.
Type: [SlackOAuthConfigurationOutput](API_SlackOAuthConfigurationOutput.md) object
Required: No

## See Also
<a name="API_OAuthVendorConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/OAuthVendorConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/OAuthVendorConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/OAuthVendorConfigurationOutput)
