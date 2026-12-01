---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_AnyResource.html
---

# AnyResource

Represents all resources of the specified type in a Data Catalog, including resources that are created after the grant.

## Contents
<a name="API_AnyResource_Contents"></a>

 ** ResourceType **   <a name="lakeformation-Type-AnyResource-ResourceType"></a>
The type of resource that the grant covers. The only supported value is `TABLE`.
Type: String
Valid Values: `TABLE | ALL`
Required: Yes

 ** CatalogId **   <a name="lakeformation-Type-AnyResource-CatalogId"></a>
The ID of the Data Catalog. By default, it's your account ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

## See Also
<a name="API_AnyResource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/AnyResource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/AnyResource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/AnyResource)
