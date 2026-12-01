---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_EdgeIdentifier.html
---

# EdgeIdentifier

Identifies an edge by its endpoint nodes (edges have no standalone ID). The accompanying properties include the edgeType, so it is not repeated here.

## Contents
<a name="API_EdgeIdentifier_Contents"></a>

 ** from **   <a name="context-Type-EdgeIdentifier-from"></a>
The ID of the node where the edge starts.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\w\-\.#:@/%~]+`
Required: Yes

 ** to **   <a name="context-Type-EdgeIdentifier-to"></a>
The ID of the node where the edge ends.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\w\-\.#:@/%~]+`
Required: Yes

## See Also
<a name="API_EdgeIdentifier_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/EdgeIdentifier)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/EdgeIdentifier)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/EdgeIdentifier)
