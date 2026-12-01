---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_SelectActionDetails.html
---

# SelectActionDetails

Details about a principal's `SELECT` access on a table.

## Contents
<a name="API_SelectActionDetails_Contents"></a>

 ** AuthorizedColumns **   <a name="lakeformation-Type-SelectActionDetails-AuthorizedColumns"></a>
The columns the principal can access. Present only when access is limited to some columns.
Type: Array of strings
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** CellFilters **   <a name="lakeformation-Type-SelectActionDetails-CellFilters"></a>
The row filter that applies to each column. Present only when different row filters apply to different columns.
Type: Array of [CellFilter](API_CellFilter.md) objects
Required: No

 ** RowFilter **   <a name="lakeformation-Type-SelectActionDetails-RowFilter"></a>
The row filter that applies to the principal's access. Present only when access is limited to some rows.
Type: [RowFilter](API_RowFilter.md) object
Required: No

## See Also
<a name="API_SelectActionDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/SelectActionDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/SelectActionDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/SelectActionDetails)
