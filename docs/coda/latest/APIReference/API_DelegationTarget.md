---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationTarget.html
---

# DelegationTarget

The customer target of a delegation: a single account, an entire organization in AWS Organizations, or specific organizational units (OUs) within an organization.

## Contents
<a name="API_DelegationTarget_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Account **   <a name="CODA-Type-DelegationTarget-Account"></a>
A single customer account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** Organization **   <a name="CODA-Type-DelegationTarget-Organization"></a>
An entire customer organization.
Type: [OrganizationTarget](API_OrganizationTarget.md) object
Required: No

 ** OrganizationalUnits **   <a name="CODA-Type-DelegationTarget-OrganizationalUnits"></a>
Specific organizational units (OUs) within a customer organization.
Type: [OrganizationalUnitsTarget](API_OrganizationalUnitsTarget.md) object
Required: No

## See Also
<a name="API_DelegationTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationTarget)
