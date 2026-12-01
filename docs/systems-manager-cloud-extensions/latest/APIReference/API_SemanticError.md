---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_SemanticError.html
---

# SemanticError

Describes a problem with a request that a single field constraint doesn't describe.

## Contents
<a name="API_SemanticError_Contents"></a>

 ** problem **   <a name="systemsmanagercloudextensions-Type-SemanticError-problem"></a>
An uppercase code that names the problem, such as `UNKNOWN_CAPABILITY` or `REQUIRES_EXACTLY_ONE_MEMBER`.
Type: String
Required: Yes

 ** item **   <a name="systemsmanagercloudextensions-Type-SemanticError-item"></a>
The field or item that the problem applies to, such as `approve` or `nextToken`.
Type: String
Required: No

 ** value **   <a name="systemsmanagercloudextensions-Type-SemanticError-value"></a>
The value that caused the problem, if there is one.
Type: String
Required: No

## See Also
<a name="API_SemanticError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/SemanticError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/SemanticError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/SemanticError)
