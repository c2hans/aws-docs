---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_AccountSystemRolesFederation.html
---

# AccountSystemRolesFederation

The account-level system roles federation setting for Amazon Redshift in the current AWS Region, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups. This is the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override it.

## Contents
<a name="API_AccountSystemRolesFederation_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Roles.SystemRoleName.N **
The Amazon Redshift system-defined roles that an identity provider (IdP) group can grant to a TIP for IAM federated user with groups. An empty list means no system-defined roles. For the available roles, see [System-defined roles](https://docs.aws.amazon.com/redshift/latest/dg/r_roles-default.html) in the Amazon Redshift Database Developer Guide.
Default: no system-defined roles
Type: Array of strings
Array Members: Maximum number of 20 items.
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

## See Also
<a name="API_AccountSystemRolesFederation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/AccountSystemRolesFederation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/AccountSystemRolesFederation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/AccountSystemRolesFederation)
