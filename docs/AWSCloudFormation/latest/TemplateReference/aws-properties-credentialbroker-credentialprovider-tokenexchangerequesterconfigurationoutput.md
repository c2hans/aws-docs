---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider TokenExchangeRequesterConfigurationOutput

The exchange request's client authentication as stored, with any client secret reported as a Secrets Manager ARN rather than a value.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-syntax.json"></a>

```json
{
  "[NoClient](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-noclient)" : {{Json}},
  "[RequesterClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-requesterclientauthenticationconfiguration)" : {{ClientAuthenticationConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-syntax.yaml"></a>

```yaml
  [NoClient](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-noclient): {{Json}}
  [RequesterClientAuthenticationConfiguration](#cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-requesterclientauthenticationconfiguration): {{
    ClientAuthenticationConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-properties"></a>

`NoClient`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-noclient"></a>
No client credentials are sent on the exchange request. Takes no parameters.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RequesterClientAuthenticationConfiguration`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangerequesterconfigurationoutput-requesterclientauthenticationconfiguration"></a>
The client credentials used to authenticate the exchange request.
*Required*: No
*Type*: [ClientAuthenticationConfigurationOutput](aws-properties-credentialbroker-credentialprovider-clientauthenticationconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
