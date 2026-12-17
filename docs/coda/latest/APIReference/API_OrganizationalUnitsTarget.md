---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_OrganizationalUnitsTarget.html
---

# OrganizationalUnitsTarget

Specific organizational units (OUs) within a customer organization in AWS Organizations. The delegation covers every account in the specified OUs and in any OUs nested beneath them. The organization's management account is not covered, even if it belongs to one of those OUs. Accounts that later move into or out of those OUs gain or lose coverage. IAM CODA does not create capability grants for accounts that are suspended or closed.

## Contents
<a name="API_OrganizationalUnitsTarget_Contents"></a>

 ** ManagementAccountId **   <a name="CODA-Type-OrganizationalUnitsTarget-ManagementAccountId"></a>
The account ID of the organization's management account. The delegation can be accepted only from this account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** OrganizationalUnitIds **   <a name="CODA-Type-OrganizationalUnitsTarget-OrganizationalUnitIds"></a>
The IDs of the organizational units (OUs) that the delegation targets. Specify at least one, each only once. Every OU must belong to the organization whose management account is `ManagementAccountId`; otherwise, the delegation cannot be accepted.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 68.
Pattern: `ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}`
Required: Yes

## See Also
<a name="API_OrganizationalUnitsTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/OrganizationalUnitsTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/OrganizationalUnitsTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/OrganizationalUnitsTarget)
