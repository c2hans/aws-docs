---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_IdentityConfiguration.html
---

# IdentityConfiguration

The identity configuration of a cluster.

## Contents
<a name="API_IdentityConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** IdentityFederation **
The identity federation setting for the cluster, which controls how a TIP for IAM federated user's login is handled.
Type: [IdentityFederationSetting](API_IdentityFederationSetting.md) object
Required: No

 ** SystemRolesFederation **
The system roles federation setting for the cluster, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.
Type: [SystemRolesFederationSetting](API_SystemRolesFederationSetting.md) object
Required: No

## See Also
<a name="API_IdentityConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/IdentityConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/IdentityConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/IdentityConfiguration)
