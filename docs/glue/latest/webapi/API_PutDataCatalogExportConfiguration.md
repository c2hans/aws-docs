---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_PutDataCatalogExportConfiguration.html
---

# PutDataCatalogExportConfiguration

Creates or updates the export configuration for the AWS Glue Data Catalog. Use this operation to enable or disable the export of catalog metadata to S3 Tables.

## Request Syntax
<a name="API_PutDataCatalogExportConfiguration_RequestSyntax"></a>

```
{
   "Assets": {
      "S3TablesExport": "{{string}}"
   },
   "ClientToken": "{{string}}",
   "DataQuality": {
      "S3TablesExport": "{{string}}"
   },
   "Lineage": {
      "S3TablesExport": "{{string}}"
   },
   "S3TablesConfiguration": {
      "EncryptionConfiguration": {
         "KmsKeyArn": "{{string}}",
         "SseAlgorithm": "{{string}}"
      }
   }
}
```

## Request Parameters
<a name="API_PutDataCatalogExportConfiguration_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Assets](#API_PutDataCatalogExportConfiguration_RequestSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-request-Assets"></a>
The export setting for asset metadata. Set `S3TablesExport` to `ENABLED` to start exporting asset metadata to S3 Tables, or to `DISABLED` to stop exporting.
Type: [AssetsExport](API_AssetsExport.md) object
Required: No

 ** [ClientToken](#API_PutDataCatalogExportConfiguration_RequestSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** [DataQuality](#API_PutDataCatalogExportConfiguration_RequestSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-request-DataQuality"></a>
The export setting for data quality results. Set `S3TablesExport` to `ENABLED` to start exporting AWS Glue Data Quality results to tables in the same `aws-catalog` table bucket and with the same encryption configuration as the catalog metadata export, or to `DISABLED` to stop exporting. Results produced before the export is enabled are not exported.
Type: [DataQualityExport](API_DataQualityExport.md) object
Required: No

 ** [Lineage](#API_PutDataCatalogExportConfiguration_RequestSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-request-Lineage"></a>
The export setting for lineage events. Set `S3TablesExport` to `ENABLED` to start exporting lineage events to the `lineage.events` table in the same `aws-catalog` table bucket and with the same encryption configuration as the catalog metadata export, or to `DISABLED` to stop exporting.
Type: [LineageExport](API_LineageExport.md) object
Required: No

 ** [S3TablesConfiguration](#API_PutDataCatalogExportConfiguration_RequestSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-request-S3TablesConfiguration"></a>
The S3 Tables configuration for the export. The encryption configuration applies only when AWS Glue creates the table bucket that holds the exported catalog metadata. If not specified, the default encryption settings are used.
Type: [S3TablesConfiguration](API_S3TablesConfiguration.md) object
Required: No

## Response Syntax
<a name="API_PutDataCatalogExportConfiguration_ResponseSyntax"></a>

```
{
   "Assets": {
      "S3TablesExport": "string"
   },
   "DataQuality": {
      "S3TablesExport": "string"
   },
   "Lineage": {
      "S3TablesExport": "string"
   },
   "S3TablesConfiguration": {
      "EncryptionConfiguration": {
         "KmsKeyArn": "string",
         "SseAlgorithm": "string"
      }
   }
}
```

## Response Elements
<a name="API_PutDataCatalogExportConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Assets](#API_PutDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-response-Assets"></a>
The export setting for asset metadata.
Type: [AssetsExport](API_AssetsExport.md) object

 ** [DataQuality](#API_PutDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-response-DataQuality"></a>
The export setting for data quality results.
Type: [DataQualityExport](API_DataQualityExport.md) object

 ** [Lineage](#API_PutDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-response-Lineage"></a>
The export setting for lineage events.
Type: [LineageExport](API_LineageExport.md) object

 ** [S3TablesConfiguration](#API_PutDataCatalogExportConfiguration_ResponseSyntax) **   <a name="Glue-PutDataCatalogExportConfiguration-response-S3TablesConfiguration"></a>
The S3 Tables configuration for the export.
Type: [S3TablesConfiguration](API_S3TablesConfiguration.md) object

## Errors
<a name="API_PutDataCatalogExportConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ConflictException **
The `CreatePartitions` API was called on a table that has indexes enabled.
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
<a name="API_PutDataCatalogExportConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/PutDataCatalogExportConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/PutDataCatalogExportConfiguration)
