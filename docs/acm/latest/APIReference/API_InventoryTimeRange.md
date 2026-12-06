---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryTimeRange.html
---

# InventoryTimeRange

A time range that includes `After` and excludes `Before`. Set at least one of them.

## Contents
<a name="API_InventoryTimeRange_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** After **   <a name="ACM-Type-InventoryTimeRange-After"></a>
The start of the range, included.
Type: Timestamp
Required: No

 ** Before **   <a name="ACM-Type-InventoryTimeRange-Before"></a>
The end of the range, excluded. Must be later than `After`.
Type: Timestamp
Required: No

## See Also
<a name="API_InventoryTimeRange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryTimeRange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryTimeRange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryTimeRange)
