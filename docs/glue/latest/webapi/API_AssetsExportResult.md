---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_AssetsExportResult.html
---

# AssetsExportResult

The export setting and current export state for asset metadata.

## Contents
<a name="API_AssetsExportResult_Contents"></a>

 ** S3TablesExport **   <a name="Glue-Type-AssetsExportResult-S3TablesExport"></a>
Whether asset metadata is exported to S3 Tables. Valid values are `ENABLED` and `DISABLED`.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** S3TablesExportState **   <a name="Glue-Type-AssetsExportResult-S3TablesExportState"></a>
The current state of the asset metadata export to S3 Tables.
Type: [S3TablesExportState](API_S3TablesExportState.md) object
Required: No

## See Also
<a name="API_AssetsExportResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/AssetsExportResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/AssetsExportResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/AssetsExportResult)
