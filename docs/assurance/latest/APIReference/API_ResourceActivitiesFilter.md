---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ResourceActivitiesFilter.html
---

# ResourceActivitiesFilter

A filter for the results of a resource activities query.

## Contents
<a name="API_ResourceActivitiesFilter_Contents"></a>

 ** name **   <a name="assurance-Type-ResourceActivitiesFilter-name"></a>
The field to filter on. The only supported value is `sessionId`.
Type: String
Valid Values: `sessionId`
Required: Yes

 ** values **   <a name="assurance-Type-ResourceActivitiesFilter-values"></a>
The values to match exactly. A result matches the filter if it matches any of these values.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:/-]*`
Required: Yes

## See Also
<a name="API_ResourceActivitiesFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ResourceActivitiesFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ResourceActivitiesFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ResourceActivitiesFilter)
