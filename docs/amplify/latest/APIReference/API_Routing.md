---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_Routing.html
---

# Routing

The routing configuration for a domain.

## Contents
<a name="API_Routing_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** alias **   <a name="amplifygen3-Type-Routing-alias"></a>
Routes traffic for the domain to an alias.
Type: [AliasRouting](API_AliasRouting.md) object
Required: No

 ** redirect **   <a name="amplifygen3-Type-Routing-redirect"></a>
Redirects traffic for the domain to another URL.
Type: [RedirectRouting](API_RedirectRouting.md) object
Required: No

## See Also
<a name="API_Routing_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/Routing)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/Routing)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/Routing)
