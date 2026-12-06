---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_FilterParameter.html
---

# FilterParameter

A filter for a query, to return a subset of the results.

## Contents
<a name="API_FilterParameter_Contents"></a>

 ** field **   <a name="networkflowmonitor-Type-FilterParameter-field"></a>
The name of the field that you want to filter on. The fields that you can specify depend on the type of query.
Type: String
Required: Yes

 ** operator **   <a name="networkflowmonitor-Type-FilterParameter-operator"></a>
The operator to use to compare the field with the values that you specify. The operator can be one of the following
+  `EQUALS`: The field matches a single value.
+  `NOT_EQUALS`: The field doesn't match a single value.
+  `IN`: The field matches any one of several values.
+  `CONTAINS`: The field contains a value.
Type: String
Valid Values: `EQUALS | NOT_EQUALS | IN | CONTAINS`
Required: Yes

 ** values **   <a name="networkflowmonitor-Type-FilterParameter-values"></a>
The values to compare the field with.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Required: Yes

## See Also
<a name="API_FilterParameter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/FilterParameter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/FilterParameter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/FilterParameter)
