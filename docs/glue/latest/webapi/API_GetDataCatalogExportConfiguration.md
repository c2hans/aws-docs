---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_GetDataCatalogExportConfiguration.html
---

# GetDataCatalogExportConfiguration

Retrieves the current export configuration for the AWS Glue Data Catalog. The export configuration controls whether catalog metadata is exported to S3 Tables.

## Response Syntax
<a name="API_GetDataCatalogExportConfiguration_ResponseSyntax"></a>

```
{
   "Assets": {
      "S3TablesExport": "string",
      "S3TablesExportState": {
         "Status": "string"
      }
   },
   "CreatedAt": number,
   "DataQuality": {
      "S3TablesExport": "string",
      "S3TablesExportState": {
         "Status": "string"
      }
   },
   "Lineage": {
      "S3TablesExport": "string",
      "S3TablesExportState": {
         "Status": "string"
      }
   },
   "S3TablesConfiguration": {
      "EncryptionConfiguration": {
         "KmsKeyArn": "string",
         "SseAlgorithm": "string"
      },
      "TableBucketArn": "string"
   },
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetDataCatalogExportConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Assets](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-Assets"></a>
The export setting and current export state for asset metadata.
Type: [AssetsExportResult](API_AssetsExportResult.md) object

 ** [CreatedAt](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-CreatedAt"></a>
The timestamp at which the export configuration was created.
Type: Timestamp

 ** [DataQuality](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-DataQuality"></a>
The export setting and current export state for data quality results.
Type: [DataQualityExportResult](API_DataQualityExportResult.md) object

 ** [Lineage](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-Lineage"></a>
The export setting and current export state for lineage events.
Type: [LineageExportResult](API_LineageExportResult.md) object

 ** [S3TablesConfiguration](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-S3TablesConfiguration"></a>
The S3 Tables configuration for the export, including the table bucket that holds the exported catalog metadata and its encryption configuration.
Type: [S3TablesConfigurationResult](API_S3TablesConfigurationResult.md) object

 ** [UpdatedAt](#API_GetDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-GetDataCatalogExportConfiguration-response-UpdatedAt"></a>
The timestamp at which the export configuration was last updated.
Type: Timestamp

## Errors
<a name="API_GetDataCatalogExportConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** EntityNotFoundException **
A specified entity does not exist
 ** FromFederationSource **
Indicates whether or not the exception relates to a federated source.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** InternalServiceException **
An internal service error occurred.
 ** Message **
A message describing the problem.
HTTP Status Code: 500

 ** InvalidInputException **
The input provided was not valid.
 ** FromFederationSource **
Indicates whether or not the exception relates to a federated source.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ThrottlingException **
The throttling threshhold was exceeded.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

## See Also
<a name="API_GetDataCatalogExportConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/GetDataCatalogExportConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/GetDataCatalogExportConfiguration)
