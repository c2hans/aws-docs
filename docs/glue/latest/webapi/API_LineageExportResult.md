---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_LineageExportResult.html
---

# LineageExportResult

The export setting and current export state for lineage events.

## Contents
<a name="API_LineageExportResult_Contents"></a>

 ** S3TablesExport **   <a name="Glue-Type-LineageExportResult-S3TablesExport"></a>
Whether lineage events are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** S3TablesExportState **   <a name="Glue-Type-LineageExportResult-S3TablesExportState"></a>
The current state of the lineage events export to S3 Tables.
Type: [S3TablesExportState](API_S3TablesExportState.md) object
Required: No

## See Also
<a name="API_LineageExportResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/LineageExportResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/LineageExportResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/LineageExportResult)
