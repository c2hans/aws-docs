---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_FindingScope.html
---

# FindingScope

What a rule evaluated. Exactly one member is set.

## Contents
<a name="API_FindingScope_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Series **   <a name="ACM-Type-FindingScope-Series"></a>
The ACM certificate ARN, account, and Region of the series the rule evaluated. A series is the set of certificates that one ACM certificate holds across renewals and reimports.
Type: [SeriesFindingContext](API_SeriesFindingContext.md) object
Required: No

## See Also
<a name="API_FindingScope_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/FindingScope)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/FindingScope)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/FindingScope)
