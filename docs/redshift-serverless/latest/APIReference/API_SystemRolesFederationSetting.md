---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_SystemRolesFederationSetting.html
---

# SystemRolesFederationSetting

The system roles federation setting for a namespace, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups, and whether it is inherited from the account.

## Contents
<a name="API_SystemRolesFederationSetting_Contents"></a>

 ** inherited **   <a name="redshiftserverless-Type-SystemRolesFederationSetting-inherited"></a>
Whether the system roles federation setting is inherited from the account. If `false`, the account-level setting is overridden for this namespace.
Type: Boolean
Required: No

 ** roles **   <a name="redshiftserverless-Type-SystemRolesFederationSetting-roles"></a>
The Amazon Redshift system-defined roles that an IdP group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see [System-defined roles](https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html) in the Amazon Redshift Database Developer Guide.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

## See Also
<a name="API_SystemRolesFederationSetting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/SystemRolesFederationSetting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/SystemRolesFederationSetting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/SystemRolesFederationSetting)
