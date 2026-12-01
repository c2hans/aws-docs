---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_DuplicateValueConflict.html
---

# DuplicateValueConflict

Describes a conflict in which a field that must be unique has a value that another resource already uses.

## Contents
<a name="API_DuplicateValueConflict_Contents"></a>

 ** field **   <a name="systemsmanagercloudextensions-Type-DuplicateValueConflict-field"></a>
The name of the field that causes the conflict.
Type: String
Required: Yes

 ** value **   <a name="systemsmanagercloudextensions-Type-DuplicateValueConflict-value"></a>
The value of the conflicting field.
Type: String
Required: Yes

 ** conflictsWith **   <a name="systemsmanagercloudextensions-Type-DuplicateValueConflict-conflictsWith"></a>
The identifier of the conflicting item.
Type: String
Required: No

## See Also
<a name="API_DuplicateValueConflict_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/DuplicateValueConflict)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/DuplicateValueConflict)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/DuplicateValueConflict)
