---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OAuthVendorConfigurationOutput

A provider's vendor configuration as stored. The member that is set matches the provider's vendor, which is fixed at creation. Each member reports the OAuth endpoints the service resolved, and reports client secrets as Secrets Manager ARNs rather than values.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-syntax.json"></a>

```json
{
  "[AtlassianConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-atlassianconfiguration)" : {{AtlassianOAuthConfigurationOutput}},
  "[CognitoConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-cognitoconfiguration)" : {{CognitoOAuthConfigurationOutput}},
  "[CustomConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-customconfiguration)" : {{CustomOAuthConfigurationOutput}},
  "[GithubConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-githubconfiguration)" : {{GithubOAuthConfigurationOutput}},
  "[GoogleConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-googleconfiguration)" : {{GoogleOAuthConfigurationOutput}},
  "[LinkedinConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-linkedinconfiguration)" : {{LinkedinOAuthConfigurationOutput}},
  "[MicrosoftConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-microsoftconfiguration)" : {{MicrosoftOAuthConfigurationOutput}},
  "[OktaConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-oktaconfiguration)" : {{OktaOAuthConfigurationOutput}},
  "[SalesforceConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-salesforceconfiguration)" : {{SalesforceOAuthConfigurationOutput}},
  "[SlackConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-slackconfiguration)" : {{SlackOAuthConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-syntax.yaml"></a>

```yaml
  [AtlassianConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-atlassianconfiguration): {{
    AtlassianOAuthConfigurationOutput}}
  [CognitoConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-cognitoconfiguration): {{
    CognitoOAuthConfigurationOutput}}
  [CustomConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-customconfiguration): {{
    CustomOAuthConfigurationOutput}}
  [GithubConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-githubconfiguration): {{
    GithubOAuthConfigurationOutput}}
  [GoogleConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-googleconfiguration): {{
    GoogleOAuthConfigurationOutput}}
  [LinkedinConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-linkedinconfiguration): {{
    LinkedinOAuthConfigurationOutput}}
  [MicrosoftConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-microsoftconfiguration): {{
    MicrosoftOAuthConfigurationOutput}}
  [OktaConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-oktaconfiguration): {{
    OktaOAuthConfigurationOutput}}
  [SalesforceConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-salesforceconfiguration): {{
    SalesforceOAuthConfigurationOutput}}
  [SlackConfiguration](#cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-slackconfiguration): {{
    SlackOAuthConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-properties"></a>

`AtlassianConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-atlassianconfiguration"></a>
Configuration of an Atlassian provider.
*Required*: No
*Type*: [AtlassianOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CognitoConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-cognitoconfiguration"></a>
Configuration of an Amazon Cognito provider.
*Required*: No
*Type*: [CognitoOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-cognitooauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CustomConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-customconfiguration"></a>
Configuration of a provider for any other OAuth authorization server.
*Required*: No
*Type*: [CustomOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-customoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GithubConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-githubconfiguration"></a>
Configuration of a GitHub provider.
*Required*: No
*Type*: [GithubOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-githuboauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`GoogleConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-googleconfiguration"></a>
Configuration of a Google provider.
*Required*: No
*Type*: [GoogleOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-googleoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LinkedinConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-linkedinconfiguration"></a>
Configuration of a LinkedIn provider.
*Required*: No
*Type*: [LinkedinOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-linkedinoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MicrosoftConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-microsoftconfiguration"></a>
Configuration of a Microsoft Entra ID provider.
*Required*: No
*Type*: [MicrosoftOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-microsoftoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OktaConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-oktaconfiguration"></a>
Configuration of an Okta provider.
*Required*: No
*Type*: [OktaOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-oktaoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SalesforceConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-salesforceconfiguration"></a>
Configuration of a Salesforce provider.
*Required*: No
*Type*: [SalesforceOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-salesforceoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SlackConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthvendorconfigurationoutput-slackconfiguration"></a>
Configuration of a Slack provider.
*Required*: No
*Type*: [SlackOAuthConfigurationOutput](aws-properties-credentialbroker-credentialprovider-slackoauthconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
