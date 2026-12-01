---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_RoleAssociationEntry.html
---

# RoleAssociationEntry

A system-defined role and the principals associated with it.

## Contents
<a name="API_RoleAssociationEntry_Contents"></a>

 ** principals **   <a name="redshiftserverless-Type-RoleAssociationEntry-principals"></a>
The principals associated with the role type.
Type: Array of [PrincipalOutput](API_PrincipalOutput.md) objects
Required: Yes

 ** roleType **   <a name="redshiftserverless-Type-RoleAssociationEntry-roleType"></a>
The system-defined role.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: Yes

## See Also
<a name="API_RoleAssociationEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/RoleAssociationEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/RoleAssociationEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/RoleAssociationEntry)
