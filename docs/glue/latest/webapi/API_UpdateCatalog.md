---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_UpdateCatalog.html
---

# UpdateCatalog

Updates an existing catalog's properties in the AWS Glue Data Catalog.

## Request Syntax
<a name="API_UpdateCatalog_RequestSyntax"></a>

```
{
   "CatalogId": "{{string}}",
   "CatalogInput": {
      "AllowFullTableExternalDataAccess": "{{string}}",
      "CatalogProperties": {
         "CustomProperties": {
            "{{string}}" : "{{string}}"
         },
         "DataLakeAccessProperties": {
            "CatalogType": "{{string}}",
            "DataLakeAccess": {{boolean}},
            "DataTransferRole": "{{string}}",
            "KmsKey": "{{string}}"
         },
         "IcebergOptimizationProperties": {
            "Compaction": {
               "{{string}}" : "{{string}}"
            },
            "OrphanFileDeletion": {
               "{{string}}" : "{{string}}"
            },
            "Retention": {
               "{{string}}" : "{{string}}"
            },
            "RoleArn": "{{string}}"
         }
      },
      "CreateDatabaseDefaultPermissions": [
         {
            "Permissions": [ "{{string}}" ],
            "Principal": {
               "DataLakePrincipalIdentifier": "{{string}}"
            }
         }
      ],
      "CreateTableDefaultPermissions": [
         {
            "Permissions": [ "{{string}}" ],
            "Principal": {
               "DataLakePrincipalIdentifier": "{{string}}"
            }
         }
      ],
      "Description": "{{string}}",
      "FederatedCatalog": {
         "ConnectionName": "{{string}}",
         "ConnectionType": "{{string}}",
         "Identifier": "{{string}}",
         "SyncConfiguration": {
            "AssetsSyncConfiguration": {
               "ManagedCrawlerDetails": {
                  "CrawlerArn": "{{string}}",
                  "Error": {
                     "ErrorCode": "{{string}}",
                     "ErrorMessage": "{{string}}"
                  },
                  "Status": "{{string}}"
               },
               "RefreshIntervalMinutes": {{number}},
               "Status": "{{string}}"
            },
            "LineageSyncConfiguration": {
               "ManagedCrawlerDetails": {
                  "CrawlerArn": "{{string}}",
                  "Error": {
                     "ErrorCode": "{{string}}",
                     "ErrorMessage": "{{string}}"
                  },
                  "Status": "{{string}}"
               },
               "RefreshIntervalMinutes": {{number}},
               "Status": "{{string}}"
            },
            "RoleArn": "{{string}}"
         }
      },
      "OverwriteChildResourcePermissionsWithDefault": "{{string}}",
      "Parameters": {
         "{{string}}" : "{{string}}"
      },
      "TargetRedshiftCatalog": {
         "CatalogArn": "{{string}}"
      }
   }
}
```

## Request Parameters
<a name="API_UpdateCatalog_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CatalogId](#API_UpdateCatalog_RequestSyntax) **   <a name="Glue-UpdateCatalog-request-CatalogId"></a>
The ID of the catalog.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: Yes

 ** [CatalogInput](#API_UpdateCatalog_RequestSyntax) **   <a name="Glue-UpdateCatalog-request-CatalogInput"></a>
A `CatalogInput` object specifying the new properties of an existing catalog.
Type: [CatalogInput](API_CatalogInput.md) object
Required: Yes

## Response Elements
<a name="API_UpdateCatalog_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateCatalog_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ConcurrentModificationException **
Two processes are trying to modify a resource simultaneously.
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

 ** FederationSourceException **
A federation source failed.
 ** FederationSourceErrorCode **
The error code of the problem.
 ** Message **
The message describing the problem.
HTTP Status Code: 400

 ** GlueEncryptionException **
An encryption operation failed.
 ** Message **
The message describing the problem.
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

 ** OperationTimeoutException **
The operation timed out.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

## See Also
<a name="API_UpdateCatalog_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/UpdateCatalog)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/UpdateCatalog)
