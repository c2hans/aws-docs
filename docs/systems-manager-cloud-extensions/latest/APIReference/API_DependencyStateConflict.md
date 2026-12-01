---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_DependencyStateConflict.html
---

# DependencyStateConflict

Describes a conflict in which a resource that the request depends on is in a state that doesn't allow the request.

## Contents
<a name="API_DependencyStateConflict_Contents"></a>

 ** dependency **   <a name="systemsmanagercloudextensions-Type-DependencyStateConflict-dependency"></a>
The dependency that causes the conflict.
Type: String
Required: No

 ** identifier **   <a name="systemsmanagercloudextensions-Type-DependencyStateConflict-identifier"></a>
An identifier for the conflicting dependency.
Type: String
Required: No

 ** problem **   <a name="systemsmanagercloudextensions-Type-DependencyStateConflict-problem"></a>
The problem that the state of the dependency causes.
Type: String
Required: No

 ** state **   <a name="systemsmanagercloudextensions-Type-DependencyStateConflict-state"></a>
The state of the dependency that conflicts with the request.
Type: String
Required: No

## See Also
<a name="API_DependencyStateConflict_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/DependencyStateConflict)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/DependencyStateConflict)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/DependencyStateConflict)
