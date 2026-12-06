---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OAuthVendorConfigurationInput

Identifies the authorization server a credential provider talks to, and carries the settings that server needs. Set exactly one member; the member you choose fixes the provider's vendor, which cannot be changed afterwards. Well-known vendors resolve their own OAuth endpoints, so you supply only client credentials and any tenant-specific detail. Use `CustomConfiguration` for any other OAuth authorization server.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput-syntax.json"></a>

```json
{
  "[AtlassianConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-atlassianconfiguration)" : {{AtlassianOAuthConfigurationInput}},
  "[CognitoConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-cognitoconfiguration)" : {{CognitoOAuthConfigurationInput}},
  "[CustomConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-customconfiguration)" : {{CustomOAuthConfigurationInput}},
  "[GithubConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-githubconfiguration)" : {{GithubOAuthConfigurationInput}},
  "[GoogleConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-googleconfiguration)" : {{GoogleOAuthConfigurationInput}},
  "[LinkedinConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-linkedinconfiguration)" : {{LinkedinOAuthConfigurationInput}},
  "[MicrosoftConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-microsoftconfiguration)" : {{MicrosoftOAuthConfigurationInput}},
  "[OktaConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-oktaconfiguration)" : {{OktaOAuthConfigurationInput}},
  "[SalesforceConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-salesforceconfiguration)" : {{SalesforceOAuthConfigurationInput}},
  "[SlackConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-slackconfiguration)" : {{SlackOAuthConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput-syntax.yaml"></a>

```yaml
  [AtlassianConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-atlassianconfiguration): {{
    AtlassianOAuthConfigurationInput}}
  [CognitoConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-cognitoconfiguration): {{
    CognitoOAuthConfigurationInput}}
  [CustomConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-customconfiguration): {{
    CustomOAuthConfigurationInput}}
  [GithubConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-githubconfiguration): {{
    GithubOAuthConfigurationInput}}
  [GoogleConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-googleconfiguration): {{
    GoogleOAuthConfigurationInput}}
  [LinkedinConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-linkedinconfiguration): {{
    LinkedinOAuthConfigurationInput}}
  [MicrosoftConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-microsoftconfiguration): {{
    MicrosoftOAuthConfigurationInput}}
  [OktaConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-oktaconfiguration): {{
    OktaOAuthConfigurationInput}}
  [SalesforceConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-salesforceconfiguration): {{
    SalesforceOAuthConfigurationInput}}
  [SlackConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-slackconfiguration): {{
    SlackOAuthConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput-properties"></a>

`AtlassianConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-atlassianconfiguration"></a>
Configuration for Atlassian.
*Required*: No
*Type*: [AtlassianOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CognitoConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-cognitoconfiguration"></a>
Configuration for an Amazon Cognito user pool.
*Required*: No
*Type*: [CognitoOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CustomConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-customconfiguration"></a>
Configuration for any other OAuth authorization server, whose endpoints you supply.
*Required*: No
*Type*: [CustomOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-customoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GithubConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-githubconfiguration"></a>
Configuration for GitHub.
*Required*: No
*Type*: [GithubOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GoogleConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-googleconfiguration"></a>
Configuration for Google.
*Required*: No
*Type*: [GoogleOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LinkedinConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-linkedinconfiguration"></a>
Configuration for LinkedIn.
*Required*: No
*Type*: [LinkedinOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MicrosoftConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-microsoftconfiguration"></a>
Configuration for Microsoft Entra ID.
*Required*: No
*Type*: [MicrosoftOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OktaConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-oktaconfiguration"></a>
Configuration for Okta.
*Required*: No
*Type*: [OktaOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SalesforceConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-salesforceconfiguration"></a>
Configuration for Salesforce.
*Required*: No
*Type*: [SalesforceOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SlackConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationinput-slackconfiguration"></a>
Configuration for Slack.
*Required*: No
*Type*: [SlackOAuthConfigurationInput](aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
