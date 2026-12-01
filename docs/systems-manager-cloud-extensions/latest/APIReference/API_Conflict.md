---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_Conflict.html
---

# Conflict

Describes what a request conflicts with. Exactly one member is set.

## Contents
<a name="API_Conflict_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** dependencyState **   <a name="systemsmanagercloudextensions-Type-Conflict-dependencyState"></a>
A resource that the request depends on is in a state that doesn't allow the request.
Type: [DependencyStateConflict](API_DependencyStateConflict.md) object
Required: No

 ** duplicateValue **   <a name="systemsmanagercloudextensions-Type-Conflict-duplicateValue"></a>
Another resource already has the value that the request gives a field that must be unique, such as the name of a profile.
Type: [DuplicateValueConflict](API_DuplicateValueConflict.md) object
Required: No

 ** resourceState **   <a name="systemsmanagercloudextensions-Type-Conflict-resourceState"></a>
The state of the target resource doesn't allow the request.
Type: [ResourceStateConflict](API_ResourceStateConflict.md) object
Required: No

## See Also
<a name="API_Conflict_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/Conflict)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/Conflict)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/Conflict)
