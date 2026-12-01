---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_AccountIdentityConfiguration.html
---

# AccountIdentityConfiguration

The account-level identity configuration for Amazon Redshift in the current AWS Region. These settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them.

## Contents
<a name="API_AccountIdentityConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** IdentityFederation **
The account-level identity federation setting, which controls how a TIP for IAM federated user's login is handled.
Type: [AccountIdentityFederation](API_AccountIdentityFederation.md) object
Required: No

 ** SystemRolesFederation **
The account-level system roles federation setting, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.
Type: [AccountSystemRolesFederation](API_AccountSystemRolesFederation.md) object
Required: No

## See Also
<a name="API_AccountIdentityConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/AccountIdentityConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/AccountIdentityConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/AccountIdentityConfiguration)
