---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_CellFilter.html
---

# CellFilter

A row filter that applies to a column.

## Contents
<a name="API_CellFilter_Contents"></a>

 ** ColumnName **   <a name="lakeformation-Type-CellFilter-ColumnName"></a>
The name of the column.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** RowFilterExpression **   <a name="lakeformation-Type-CellFilter-RowFilterExpression"></a>
The filter expression for the column.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*`
Required: No

## See Also
<a name="API_CellFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/CellFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/CellFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/CellFilter)
