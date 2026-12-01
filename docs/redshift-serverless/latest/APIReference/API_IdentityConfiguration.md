---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_IdentityConfiguration.html
---

# IdentityConfiguration

The identity configuration of a namespace.

## Contents
<a name="API_IdentityConfiguration_Contents"></a>

 ** identityFederation **   <a name="redshiftserverless-Type-IdentityConfiguration-identityFederation"></a>
The identity federation setting for the namespace, which controls how a TIP for IAM federated user's login is handled.
Type: [IdentityFederationSetting](API_IdentityFederationSetting.md) object
Required: No

 ** systemRolesFederation **   <a name="redshiftserverless-Type-IdentityConfiguration-systemRolesFederation"></a>
The system roles federation setting for the namespace, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.
Type: [SystemRolesFederationSetting](API_SystemRolesFederationSetting.md) object
Required: No

## See Also
<a name="API_IdentityConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/IdentityConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/IdentityConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/IdentityConfiguration)
