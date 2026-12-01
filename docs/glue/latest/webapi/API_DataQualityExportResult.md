---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_DataQualityExportResult.html
---

# DataQualityExportResult

The export setting and current export state for data quality results.

## Contents
<a name="API_DataQualityExportResult_Contents"></a>

 ** S3TablesExport **   <a name="Glue-Type-DataQualityExportResult-S3TablesExport"></a>
Whether data quality results are exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** S3TablesExportState **   <a name="Glue-Type-DataQualityExportResult-S3TablesExportState"></a>
The current state of the data quality results export to S3 Tables. Data quality results are exported as they are produced, so this export has no `ENABLING` state.
Type: [S3TablesExportState](API_S3TablesExportState.md) object
Required: No

## See Also
<a name="API_DataQualityExportResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/DataQualityExportResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/DataQualityExportResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/DataQualityExportResult)
