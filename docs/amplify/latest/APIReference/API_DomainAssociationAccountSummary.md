---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DomainAssociationAccountSummary.html
---

# DomainAssociationAccountSummary

Summary information for a domain association, including the app it belongs to.

## Contents
<a name="API_DomainAssociationAccountSummary_Contents"></a>

 ** AppName **   <a name="amplifygen3-Type-DomainAssociationAccountSummary-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** DomainName **   <a name="amplifygen3-Type-DomainAssociationAccountSummary-DomainName"></a>
The fully qualified domain name.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 64.
Pattern: `([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}`
Required: Yes

 ** DomainStatus **   <a name="amplifygen3-Type-DomainAssociationAccountSummary-DomainStatus"></a>
The status of the domain association.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE_VALIDATION | PENDING_OWNERSHIP_VALIDATION | PENDING_DNS_VALIDATION | PENDING_NS_DELEGATION | PROVISIONING | ACTIVE | UPDATING | DELETING | CREATE_FAILED | UPDATE_FAILED | DELETE_FAILED`
Required: Yes

 ** Routing **   <a name="amplifygen3-Type-DomainAssociationAccountSummary-Routing"></a>
The routing configuration for the domain.
Type: [Routing](API_Routing.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## See Also
<a name="API_DomainAssociationAccountSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DomainAssociationAccountSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DomainAssociationAccountSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DomainAssociationAccountSummary)
