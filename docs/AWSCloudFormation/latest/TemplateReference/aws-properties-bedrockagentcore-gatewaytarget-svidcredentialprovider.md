---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-bedrockagentcore-gatewaytarget-svidcredentialprovider.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::BedrockAgentCore::GatewayTarget SvidCredentialProvider

A JSON Web Token SVID (JWT-SVID) credential provider for gateway authentication. This structure contains the configuration for authenticating with the target endpoint using a JWT-SVID that represents the gateway's workload identity, scoped to the audience that you specify.

## Syntax
<a name="aws-properties-bedrockagentcore-gatewaytarget-svidcredentialprovider-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-bedrockagentcore-gatewaytarget-svidcredentialprovider-syntax.json"></a>

```json
{
  "[Audiences](#cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-audiences)" : {{[ String, ... ]}},
  "[SigningAlgorithm](#cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-signingalgorithm)" : {{String}}
}
```

### YAML
<a name="aws-properties-bedrockagentcore-gatewaytarget-svidcredentialprovider-syntax.yaml"></a>

```yaml
  [Audiences](#cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-audiences): {{
    - String}}
  [SigningAlgorithm](#cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-signingalgorithm): {{String}}
```

## Properties
<a name="aws-properties-bedrockagentcore-gatewaytarget-svidcredentialprovider-properties"></a>

`Audiences`  <a name="cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-audiences"></a>
The intended recipient of the web identity token. This value populates the `aud` claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use. Currently, you can specify only one audience.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `1000 | 1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SigningAlgorithm`  <a name="cfn-bedrockagentcore-gatewaytarget-svidcredentialprovider-signingalgorithm"></a>
The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values:
+ `RS256` - RSA with SHA-256
+ `ES384` - ECDSA using the P-384 curve with SHA-384
*Required*: No
*Type*: String
*Allowed values*: `RS256 | ES384`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
