---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider ClientAuthenticationConfigurationInput

The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-syntax.json"></a>

```json
{
  "[ClientAuthenticationMethod](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientauthenticationmethod)" : {{String}},
  "[ClientId](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientid)" : {{String}},
  "[ClientSecret](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientsecret)" : {{ClientSecretInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationMethod](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientauthenticationmethod): {{String}}
  [ClientId](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientid): {{String}}
  [ClientSecret](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientsecret): {{
    ClientSecretInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-properties"></a>

`ClientAuthenticationMethod`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientauthenticationmethod"></a>
How the client authenticates to its authorization server. Optional: when omitted, the service defaults to CLIENT\_SECRET\_BASIC. CLIENT\_SECRET\_BASIC and CLIENT\_SECRET\_POST both require a ClientSecret; NONE is a public client that sends no secret.
*Required*: No
*Type*: String
*Allowed values*: `CLIENT_SECRET_BASIC | CLIENT_SECRET_POST | NONE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientId`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientid"></a>
OAuth client identifier registered with the authorization server.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientSecret`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationinput-clientsecret"></a>
The client secret, supplied either as a value for the service to store or as a reference to a secret you own. Required when ClientAuthenticationMethod is CLIENT\_SECRET\_BASIC or CLIENT\_SECRET\_POST, and must be omitted when it is NONE.
*Required*: No
*Type*: [ClientSecretInput](aws-properties-credentialbroker-credentialprovider-clientsecretinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
