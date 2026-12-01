---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_GetCatalogDiscovery.html
---

# GetCatalogDiscovery

Retrieves the catalog discovery mode for the AWS Glue Data Catalog in your account, and any problems with the last change to it.

## Response Syntax
<a name="API_GetCatalogDiscovery_ResponseSyntax"></a>

```
{
   "Errors": [
      {
         "ErrorCode": "string",
         "ErrorMessage": "string"
      }
   ],
   "Mode": "string"
}
```

## Response Elements
<a name="API_GetCatalogDiscovery_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Errors](#API_GetCatalogDiscovery_ResponseSyntax) **   <a name="Glue-GetCatalogDiscovery-response-Errors"></a>
The problems with the last change to the catalog discovery mode. This includes the work that AWS Glue runs in the background after the change. The list is empty when nothing failed.
Type: Array of [CatalogDiscoveryError](API_CatalogDiscoveryError.md) objects
Array Members: Maximum number of 25 items.

 ** [Mode](#API_GetCatalogDiscovery_ResponseSyntax) **   <a name="Glue-GetCatalogDiscovery-response-Mode"></a>
Whether business context and search is turned on for the Data Catalog. Valid values are `OPTED_IN` and `OPTED_OUT`.
Type: String
Valid Values: `OPTED_IN | OPTED_OUT`

## Errors
<a name="API_GetCatalogDiscovery_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** InternalServiceException **
An internal service error occurred.
 ** Message **
A message describing the problem.
HTTP Status Code: 500

 ** ThrottlingException **
The throttling threshhold was exceeded.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

## See Also
<a name="API_GetCatalogDiscovery_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/GetCatalogDiscovery)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/GetCatalogDiscovery)
