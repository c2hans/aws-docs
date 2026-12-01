---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloFilterCriteria.html
---

# SloFilterCriteria

Filters for ListOmniSlos. All members are optional, and each omitted member is unconstrained. At most one of names, namePrefix and ids may be provided. The remaining members combine with AND.

## Contents
<a name="API_SloFilterCriteria_Contents"></a>

 ** ids **   <a name="cloudwatchomni-Type-SloFilterCriteria-ids"></a>
SLOs whose sloId exactly matches any entry. Mutually exclusive with names and namePrefix.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Fixed length of 32.
Pattern: `[0-9a-f]{32}`
Required: No

 ** namePrefix **   <a name="cloudwatchomni-Type-SloFilterCriteria-namePrefix"></a>
SLOs whose name starts with this prefix. Mutually exclusive with names and ids.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.@~()-]+`
Required: No

 ** names **   <a name="cloudwatchomni-Type-SloFilterCriteria-names"></a>
SLOs whose name exactly matches any entry. Mutually exclusive with namePrefix and ids.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.@~()-]+`
Required: No

 ** stateValue **   <a name="cloudwatchomni-Type-SloFilterCriteria-stateValue"></a>
SLOs currently in any of these states.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 4 items.
Valid Values: `OK | WARNING | CRITICAL | NODATA`
Required: No

## See Also
<a name="API_SloFilterCriteria_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloFilterCriteria)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloFilterCriteria)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloFilterCriteria)
