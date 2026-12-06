---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider TokenExchangeActorConfigurationOutput

The actor configuration as stored.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-syntax.json"></a>

```json
{
  "[ActorTokenContent](#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokencontent)" : {{String}},
  "[ActorTokenScopes](#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokenscopes)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-syntax.yaml"></a>

```yaml
  [ActorTokenContent](#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokencontent): {{String}}
  [ActorTokenScopes](#cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokenscopes): {{
    - String}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-properties"></a>

`ActorTokenContent`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokencontent"></a>
What the actor token in an on-behalf-of exchange asserts. The actor token identifies the party performing the exchange, as distinct from the user it acts for.
*Required*: Yes
*Type*: String
*Allowed values*: `NONE | M2M`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ActorTokenScopes`  <a name="cfn-credentialbroker-credentialprovider-tokenexchangeactorconfigurationoutput-actortokenscopes"></a>
OAuth scopes to request. The authorization server decides which of them it grants, so the issued token may carry fewer.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `128 | 50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
