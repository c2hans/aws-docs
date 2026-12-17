---
source_url: https://docs.aws.amazon.com/data-exchange/latest/apireference/API_GetDataSet.html
---

# GetDataSet

**Important**
End of support notice: On February 28, 2028, AWS will end support for AWS Data Exchange. AWS Data Exchange will not accept new subscribers after January 15, 2027. Existing customers can continue to use AWS Data Exchange until February 28, 2028. After that date, you will no longer be able to access AWS Data Exchange resources. AWS recommends [Data as a Service (DaaS) on AWS Marketplace](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-products.html) as an alternative. For more information, see [AWS Data Exchange end of support](https://docs.aws.amazon.com/data-exchange/latest/userguide/data-exchange-end-of-support.html).

This operation returns information about a data set.

## Request Syntax
<a name="API_GetDataSet_RequestSyntax"></a>

```
GET /v1/data-sets/{{DataSetId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetDataSet_RequestParameters"></a>

The request uses the following URI parameters.

 ** [DataSetId](#API_GetDataSet_RequestSyntax) **   <a name="dataexchange-GetDataSet-request-uri-DataSetId"></a>
The unique identifier for a data set.
Pattern: `[a-zA-Z0-9]{30,40}`
Required: Yes

## Request Body
<a name="API_GetDataSet_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetDataSet_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Arn": "string",
   "AssetType": "string",
   "CreatedAt": "string",
   "Description": "string",
   "Id": "string",
   "Name": "string",
   "Origin": "string",
   "OriginDetails": {
      "DataGrantId": "string",
      "ProductId": "string"
   },
   "SourceId": "string",
   "Tags": {
      "string" : "string"
   },
   "UpdatedAt": "string"
}
```

## Response Elements
<a name="API_GetDataSet_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Arn](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Arn"></a>
The ARN for the data set.
Type: String

 ** [AssetType](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-AssetType"></a>
The type of asset that is added to a data set.
Type: String
Valid Values: `S3_SNAPSHOT | REDSHIFT_DATA_SHARE | API_GATEWAY_API | S3_DATA_ACCESS | LAKE_FORMATION_DATA_PERMISSION`

 ** [CreatedAt](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-CreatedAt"></a>
The date and time that the data set was created, in ISO 8601 format.
Type: Timestamp

 ** [Description](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Description"></a>
The description for the data set.
Type: String

 ** [Id](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Id"></a>
The unique identifier for the data set.
Type: String
Pattern: `[a-zA-Z0-9]{30,40}`

 ** [Name](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Name"></a>
The name of the data set.
Type: String

 ** [Origin](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Origin"></a>
A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers).
Type: String
Valid Values: `OWNED | ENTITLED`

 ** [OriginDetails](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-OriginDetails"></a>
If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace.
Type: [OriginDetails](API_OriginDetails.md) object

 ** [SourceId](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-SourceId"></a>
The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set.
Type: String
Pattern: `[a-zA-Z0-9]{30,40}`

 ** [Tags](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-Tags"></a>
The tags for the data set.
Type: String to string map

 ** [UpdatedAt](#API_GetDataSet_ResponseSyntax) **   <a name="dataexchange-GetDataSet-response-UpdatedAt"></a>
The date and time that the data set was last updated, in ISO 8601 format.
Type: Timestamp

## Errors
<a name="API_GetDataSet_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InternalServerException **
An exception occurred with the service.
 ** Message **
The message identifying the service exception that occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource couldn't be found.
 ** Message **
The resource couldn't be found.
 ** ResourceId **
The unique identifier for the resource that couldn't be found.
 ** ResourceType **
The type of resource that couldn't be found.
HTTP Status Code: 404

 ** ThrottlingException **
The limit on the number of requests per second was exceeded.
 ** Message **
The limit on the number of requests per second was exceeded.
HTTP Status Code: 429

 ** ValidationException **
The request was invalid.
 ** ExceptionCause **
The unique identifier for the resource that couldn't be found.
 ** Message **
The message that informs you about what was invalid about the request.
HTTP Status Code: 400

## See Also
<a name="API_GetDataSet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/dataexchange-2017-07-25/GetDataSet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dataexchange-2017-07-25/GetDataSet)
