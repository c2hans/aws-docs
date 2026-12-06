---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CredentialBroker::CredentialProvider OAuthCredentialProviderConfigurationInput

OAuth credential provider input configuration. On create, AllowedGrantTypes and VendorConfigurationInput are required (enforced by the service). On update every field is optional; omit a field to leave it unchanged, and the supplied vendor member must match the provider's existing vendor type.

## Syntax
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-syntax.json"></a>

```json
{
  "[AllowedGrantTypes](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedgranttypes)" : {{[ String, ... ]}},
  "[AllowedSessionBindingUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedsessionbindingurls)" : {{[ String, ... ]}},
  "[ProviderEncryptionConfiguration](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-providerencryptionconfiguration)" : {{ProviderEncryptionConfiguration}},
  "[VendorConfigurationInput](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-vendorconfigurationinput)" : {{OAuthVendorConfigurationInput}}
}
```

### YAML
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-syntax.yaml"></a>

```yaml
  [AllowedGrantTypes](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedgranttypes): {{
    - String}}
  [AllowedSessionBindingUrls](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedsessionbindingurls): {{
    - String}}
  [ProviderEncryptionConfiguration](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-providerencryptionconfiguration): {{
    ProviderEncryptionConfiguration}}
  [VendorConfigurationInput](#cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-vendorconfigurationinput): {{
    OAuthVendorConfigurationInput}}
```

## Properties
<a name="aws-properties-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-properties"></a>

`AllowedGrantTypes`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedgranttypes"></a>
The grant types this provider is allowed to use. Required on create; omit on update to leave unchanged.
*Required*: No
*Type*: Array of String
*Allowed values*: `CLIENT_CREDENTIALS | TOKEN_EXCHANGE | JWT_AUTHORIZATION_GRANT | AUTHORIZATION_CODE`
*Minimum*: `1`
*Maximum*: `4`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AllowedSessionBindingUrls`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-allowedsessionbindingurls"></a>
Return URLs this provider accepts at the end of a user consent flow. Required when AllowedGrantTypes includes AUTHORIZATION\_CODE.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `2048 | 10`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ProviderEncryptionConfiguration`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-providerencryptionconfiguration"></a>
Overrides the pool-level customer-managed KMS key. Omit to leave the current encryption configuration unchanged.
*Required*: No
*Type*: [ProviderEncryptionConfiguration](aws-properties-credentialbroker-credentialprovider-providerencryptionconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`VendorConfigurationInput`  <a name="cfn-credentialbroker-credentialprovider-oauthcredentialproviderconfigurationinput-vendorconfigurationinput"></a>
Vendor-specific OAuth configuration (GitHub, Google, custom, and others). Required on create; omit on update to leave unchanged.
*Required*: No
*Type*: [OAuthVendorConfigurationInput](aws-properties-credentialbroker-credentialprovider-oauthvendorconfigurationinput.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
