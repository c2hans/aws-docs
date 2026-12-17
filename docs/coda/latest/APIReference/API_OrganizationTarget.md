---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_OrganizationTarget.html
---

# OrganizationTarget

An entire customer organization in AWS Organizations, identified by its management account. The delegation covers every account in the organization, including the organization's management account. Accounts that join the organization later are covered, and accounts that leave it are no longer covered. IAM CODA does not create capability grants for accounts that are suspended or closed.

## Contents
<a name="API_OrganizationTarget_Contents"></a>

 ** ManagementAccountId **   <a name="CODA-Type-OrganizationTarget-ManagementAccountId"></a>
The account ID of the organization's management account. The delegation can be accepted only from this account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

## See Also
<a name="API_OrganizationTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/OrganizationTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/OrganizationTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/OrganizationTarget)
