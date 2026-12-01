---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_LookupSummary.html
---

# LookupSummary

Summary information about a lookup table. Does not include the table's content.

## Contents
<a name="API_LookupSummary_Contents"></a>

 ** arn **   <a name="cloudwatchomni-Type-LookupSummary-arn"></a>
The ARN of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:.+`
Required: Yes

 ** columns **   <a name="cloudwatchomni-Type-LookupSummary-columns"></a>
The column names, in header order.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z_][a-z0-9_]*`
Required: Yes

 ** createdAt **   <a name="cloudwatchomni-Type-LookupSummary-createdAt"></a>
The timestamp when the lookup table was created.
Type: Timestamp
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-LookupSummary-name"></a>
The name of the lookup table.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z_][a-z0-9_]*`
Required: Yes

 ** rowCount **   <a name="cloudwatchomni-Type-LookupSummary-rowCount"></a>
The number of data rows, excluding the CSV header record.
Type: Long
Required: Yes

 ** sizeBytes **   <a name="cloudwatchomni-Type-LookupSummary-sizeBytes"></a>
The size in bytes of the CSV content the table was last written from.
Type: Long
Required: Yes

 ** updatedAt **   <a name="cloudwatchomni-Type-LookupSummary-updatedAt"></a>
The timestamp when the lookup table's content was last written.
Type: Timestamp
Required: Yes

 ** description **   <a name="cloudwatchomni-Type-LookupSummary-description"></a>
The description of the lookup table.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

## See Also
<a name="API_LookupSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/LookupSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/LookupSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/LookupSummary)
