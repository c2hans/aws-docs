---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OAuthCredentialProviderConfigurationOutput

Resolved OAuth configuration with redacted client authentication details.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-syntax.json"></a>

```json
{
  "[AllowedGrantTypes](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedgranttypes)" : {{[ String, ... ]}},
  "[AllowedSessionBindingUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedsessionbindingurls)" : {{[ String, ... ]}},
  "[CallbackUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-callbackurls)" : {{[ String, ... ]}},
  "[EncryptionConfiguration](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionconfiguration)" : {{EncryptionConfiguration}},
  "[EncryptionSource](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionsource)" : {{String}},
  "[IdcInstanceArn](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-idcinstancearn)" : {{String}},
  "[IdentityCenterApplicationArn](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-identitycenterapplicationarn)" : {{String}},
  "[VendorConfigurationOutput](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-vendorconfigurationoutput)" : {{OAuthVendorConfigurationOutput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-syntax.yaml"></a>

```yaml
  [AllowedGrantTypes](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedgranttypes): {{
    - String}}
  [AllowedSessionBindingUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedsessionbindingurls): {{
    - String}}
  [CallbackUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-callbackurls): {{
    - String}}
  [EncryptionConfiguration](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionconfiguration): {{
    EncryptionConfiguration}}
  [EncryptionSource](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionsource): {{String}}
  [IdcInstanceArn](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-idcinstancearn): {{String}}
  [IdentityCenterApplicationArn](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-identitycenterapplicationarn): {{String}}
  [VendorConfigurationOutput](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-vendorconfigurationoutput): {{
    OAuthVendorConfigurationOutput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-properties"></a>

`AllowedGrantTypes`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedgranttypes"></a>
The grant types this credential provider is allowed to use. A token request naming a grant that is not in this list is rejected.
*Required*: Yes
*Type*: Array of String
*Allowed values*: `CLIENT_CREDENTIALS | TOKEN_EXCHANGE | JWT_AUTHORIZATION_GRANT | AUTHORIZATION_CODE`
*Minimum*: `1`
*Maximum*: `4`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AllowedSessionBindingUrls`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-allowedsessionbindingurls"></a>
The return URLs this provider accepts at the end of a user consent flow, as configured at creation. Present only when the provider allows the AUTHORIZATION\_CODE grant.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `2048 | 10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CallbackUrls`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-callbackurls"></a>
Redirect URIs to register with the authorization server as allowed callbacks for this provider. These are the URLs the authorization server redirects a user to after they complete the authorization flow. Present only when the provider allows the AUTHORIZATION\_CODE grant.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `2048 | 10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EncryptionConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionconfiguration"></a>
How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters.
*Required*: No
*Type*: [EncryptionConfiguration](aws-properties-credentialbroker-credentialprovider-encryptionconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EncryptionSource`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-encryptionsource"></a>
Whether EncryptionConfiguration comes from the pool or the provider override.
*Required*: No
*Type*: String
*Allowed values*: `INHERITED | PROVIDER_OVERRIDE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IdcInstanceArn`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-idcinstancearn"></a>
Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso:::instance/ssoins-[0-9a-f]{16}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IdentityCenterApplicationArn`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-identitycenterapplicationarn"></a>
Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value.
*Required*: No
*Type*: String
*Pattern*: `^arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`VendorConfigurationOutput`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationoutput-vendorconfigurationoutput"></a>
Resolved discovery and redacted client authentication details.
*Required*: No
*Type*: [OAuthVendorConfigurationOutput](aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationoutput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
