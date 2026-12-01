---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_OAuthVendorConfigurationInput.html
---

# OAuthVendorConfigurationInput

Identifies the authorization server a credential provider talks to, and carries the settings that server needs. Set exactly one member; the member you choose fixes the provider's vendor, which cannot be changed afterwards. Well-known vendors resolve their own OAuth endpoints, so you supply only client credentials and any tenant-specific detail. Use `customConfiguration` for any other OAuth authorization server.

## Contents
<a name="API_OAuthVendorConfigurationInput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** atlassianConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-atlassianConfiguration"></a>
Configuration for Atlassian.
Type: [AtlassianOAuthConfigurationInput](API_AtlassianOAuthConfigurationInput.md) object
Required: No

 ** cognitoConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-cognitoConfiguration"></a>
Configuration for an Amazon Cognito user pool.
Type: [CognitoOAuthConfigurationInput](API_CognitoOAuthConfigurationInput.md) object
Required: No

 ** customConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-customConfiguration"></a>
Configuration for any other OAuth authorization server, whose endpoints you supply.
Type: [CustomOAuthConfigurationInput](API_CustomOAuthConfigurationInput.md) object
Required: No

 ** githubConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-githubConfiguration"></a>
Configuration for GitHub.
Type: [GithubOAuthConfigurationInput](API_GithubOAuthConfigurationInput.md) object
Required: No

 ** googleConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-googleConfiguration"></a>
Configuration for Google.
Type: [GoogleOAuthConfigurationInput](API_GoogleOAuthConfigurationInput.md) object
Required: No

 ** linkedinConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-linkedinConfiguration"></a>
Configuration for LinkedIn.
Type: [LinkedinOAuthConfigurationInput](API_LinkedinOAuthConfigurationInput.md) object
Required: No

 ** microsoftConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-microsoftConfiguration"></a>
Configuration for Microsoft Entra ID.
Type: [MicrosoftOAuthConfigurationInput](API_MicrosoftOAuthConfigurationInput.md) object
Required: No

 ** oktaConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-oktaConfiguration"></a>
Configuration for Okta.
Type: [OktaOAuthConfigurationInput](API_OktaOAuthConfigurationInput.md) object
Required: No

 ** salesforceConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-salesforceConfiguration"></a>
Configuration for Salesforce.
Type: [SalesforceOAuthConfigurationInput](API_SalesforceOAuthConfigurationInput.md) object
Required: No

 ** slackConfiguration **   <a name="credentialbrokercontrol-Type-OAuthVendorConfigurationInput-slackConfiguration"></a>
Configuration for Slack.
Type: [SlackOAuthConfigurationInput](API_SlackOAuthConfigurationInput.md) object
Required: No

## See Also
<a name="API_OAuthVendorConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/OAuthVendorConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/OAuthVendorConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/OAuthVendorConfigurationInput)
