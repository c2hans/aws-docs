---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_RegionalScope.html
---

# RegionalScope

The Regions to collect from.

## Contents
<a name="API_RegionalScope_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Mode **   <a name="ACM-Type-RegionalScope-Mode"></a>
How the Regions list is applied.
Type: String
Valid Values: `ALL_REGIONS | INCLUDE | EXCLUDE`
Required: Yes

 ** Regions **   <a name="ACM-Type-RegionalScope-Regions"></a>
The Regions to include or exclude. Required when `Mode` is `INCLUDE` or `EXCLUDE`, and not allowed when `Mode` is `ALL_REGIONS`.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 6. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)+-[0-9]+`
Required: No

## See Also
<a name="API_RegionalScope_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/RegionalScope)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/RegionalScope)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/RegionalScope)
