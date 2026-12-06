---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AccountScope.html
---

# AccountScope

The accounts to collect from, by account ID, by organizational unit, or both. When `Mode` is `INCLUDE` or `EXCLUDE`, `AccountIds` or `OrganizationalUnitIds` must list at least one ID.

## Contents
<a name="API_AccountScope_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Mode **   <a name="ACM-Type-AccountScope-Mode"></a>
How `AccountIds` and `OrganizationalUnitIds` are applied.
Type: String
Valid Values: `ALL_ACCOUNTS | INCLUDE | EXCLUDE`
Required: Yes

 ** AccountIds **   <a name="ACM-Type-AccountScope-AccountIds"></a>
The accounts to include or exclude.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 500 items.
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** OrganizationalUnitIds **   <a name="ACM-Type-AccountScope-OrganizationalUnitIds"></a>
The organizational units to include or exclude.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 16. Maximum length of 68.
Pattern: `ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}`
Required: No

## See Also
<a name="API_AccountScope_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AccountScope)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AccountScope)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AccountScope)
