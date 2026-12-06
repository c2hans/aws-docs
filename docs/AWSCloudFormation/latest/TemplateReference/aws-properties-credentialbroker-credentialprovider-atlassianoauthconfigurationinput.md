---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider AtlassianOAuthConfigurationInput

Settings for a provider that obtains credentials from Atlassian. Atlassian's OAuth endpoints are known to the service, so only client credentials are required.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-syntax.json"></a>

```json
{
  "[ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-clientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-clientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-properties"></a>

`ClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-atlassianoauthconfigurationinput-clientauthenticationconfiguration"></a>
The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.
*Required*: No
*Type*: [ClientAuthenticationConfigurationInput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
