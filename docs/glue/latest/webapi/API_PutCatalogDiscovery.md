---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_PutCatalogDiscovery.html
---

# PutCatalogDiscovery

Turns business context and search on or off for the AWS Glue Data Catalog in your account. Set `Mode` to `OPTED_IN` to turn it on, or to `OPTED_OUT` to turn it off.

A call with the mode that is already set has no effect, unless the last change failed. In that case the call runs the change again. If an earlier change is still in progress, the call fails with a `ConflictException`.

## Request Syntax
<a name="API_PutCatalogDiscovery_RequestSyntax"></a>

```
{
   "Mode": "{{string}}"
}
```

## Request Parameters
<a name="API_PutCatalogDiscovery_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Mode](#API_PutCatalogDiscovery_RequestSyntax) **   <a name="Glue-PutCatalogDiscovery-request-Mode"></a>
The catalog discovery mode to set. Valid values are `OPTED_IN` and `OPTED_OUT`. This field is required.
Type: String
Valid Values: `OPTED_IN | OPTED_OUT`
Required: No

## Response Syntax
<a name="API_PutCatalogDiscovery_ResponseSyntax"></a>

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
<a name="API_PutCatalogDiscovery_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Errors](#API_PutCatalogDiscovery_ResponseSyntax) **   <a name="Glue-PutCatalogDiscovery-response-Errors"></a>
The problems that occurred while AWS Glue set up the change and that you can fix, such as a missing permission. The mode is still set. After you fix a problem, call `PutCatalogDiscovery` again with the same mode to run the setup again. The list is empty when nothing failed.
Type: Array of [CatalogDiscoveryError](API_CatalogDiscoveryError.md) objects
Array Members: Maximum number of 25 items.

 ** [Mode](#API_PutCatalogDiscovery_ResponseSyntax) **   <a name="Glue-PutCatalogDiscovery-response-Mode"></a>
The catalog discovery mode that is set.
Type: String
Valid Values: `OPTED_IN | OPTED_OUT`

## Errors
<a name="API_PutCatalogDiscovery_Errors"></a>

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
<a name="API_PutCatalogDiscovery_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/PutCatalogDiscovery)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/PutCatalogDiscovery)
