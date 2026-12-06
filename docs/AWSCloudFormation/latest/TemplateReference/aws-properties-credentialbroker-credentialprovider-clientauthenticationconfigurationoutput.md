---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider ClientAuthenticationConfigurationOutput

The client credentials this provider uses to authenticate to its authorization server. The client secret is reported as an AWS Secrets Manager ARN, never as a value.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-syntax.json"></a>

```json
{
  "[ClientAuthenticationMethod](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientauthenticationmethod)" : {{String}},
  "[ClientId](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientid)" : {{String}},
  "[ClientSecretArn](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretarn)" : {{String}},
  "[ClientSecretJsonKey](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretjsonkey)" : {{String}},
  "[ClientSecretSource](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretsource)" : {{String}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-syntax.yaml"></a>

```yaml
  [ClientAuthenticationMethod](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientauthenticationmethod): {{String}}
  [ClientId](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientid): {{String}}
  [ClientSecretArn](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretarn): {{String}}
  [ClientSecretJsonKey](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretjsonkey): {{String}}
  [ClientSecretSource](#cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretsource): {{String}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-properties"></a>

`ClientAuthenticationMethod`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientauthenticationmethod"></a>
How a credential provider authenticates itself to its authorization server on token requests. The authorization server decides which methods it accepts, so choose the one it is configured for.
*Required*: No
*Type*: String
*Allowed values*: `CLIENT_SECRET_BASIC | CLIENT_SECRET_POST | NONE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientId`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientid"></a>
OAuth client identifier registered with the authorization server.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientSecretArn`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretarn"></a>
The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the client secret. Present when ClientAuthenticationMethod is CLIENT\_SECRET\_BASIC or CLIENT\_SECRET\_POST; absent for a public client authenticating with NONE.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):secretsmanager:[a-zA-Z0-9-]{1,64}:[0-9]{12}:secret:[a-zA-Z0-9-_/+=.@!]+$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientSecretJsonKey`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretjsonkey"></a>
Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ClientSecretSource`  <a name="cfn-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput-clientsecretsource"></a>
Whether the client secret is held in a secret the service owns or in one you own.
*Required*: No
*Type*: String
*Allowed values*: `MANAGED | EXTERNAL`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
