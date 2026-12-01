---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AccessControlConfig.html
---

# AccessControlConfig

Who can see information a caller writes into AWS Context: an access control list whose entries each allow or deny one end user or group, or every reader (`*`). Deny wins: a reader matched by a `DENY` entry, by ID, through a group or by `*`, is denied even when an `ALLOW` entry also matches. Otherwise a reader matched by an `ALLOW` entry is allowed. Every other reader is denied. What an absent `AccessControlConfig`, or an absent or empty list, means is stated by the operation member that takes it.

## Contents
<a name="API_AccessControlConfig_Contents"></a>

 ** accessControlList **   <a name="context-Type-AccessControlConfig-accessControlList"></a>
Entries, each allowing or denying one principal.
Type: Array of [AccessControlEntry](API_AccessControlEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

## See Also
<a name="API_AccessControlConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AccessControlConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AccessControlConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AccessControlConfig)
