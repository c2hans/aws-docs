---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_ResourceIdentifier.html
---

# ResourceIdentifier

A target without an ARN, named by its type and identifier.

## Contents
<a name="API_ResourceIdentifier_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** ResourceType **   <a name="ACM-Type-ResourceIdentifier-ResourceType"></a>
The type of the target.
Type: String
Valid Values: `HOST | EKS_POD`
Required: Yes

 ** Value **   <a name="ACM-Type-ResourceIdentifier-Value"></a>
The target's identifier, such as a host name.
Type: String
Required: Yes

## See Also
<a name="API_ResourceIdentifier_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/ResourceIdentifier)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/ResourceIdentifier)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/ResourceIdentifier)
