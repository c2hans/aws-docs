---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_GetAssetType.html
---

# GetAssetType

Retrieves an asset type in AWS Glue Data Catalog by its identifier.

## Request Syntax
<a name="API_GetAssetType_RequestSyntax"></a>

```
{
   "Identifier": "{{string}}"
}
```

## Request Parameters
<a name="API_GetAssetType_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Identifier](#API_GetAssetType_RequestSyntax) **   <a name="Glue-GetAssetType-request-Identifier"></a>
The identifier of the asset type to retrieve.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## Response Syntax
<a name="API_GetAssetType_ResponseSyntax"></a>

```
{
   "Forms": {
      "string" : {
         "FormTypeId": "string"
      }
   },
   "Id": "string",
   "Name": "string"
}
```

## Response Elements
<a name="API_GetAssetType_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Forms](#API_GetAssetType_ResponseSyntax) **   <a name="Glue-GetAssetType-response-Forms"></a>
The forms that make up the asset type, keyed by form name.
Type: String to [AssetTypeFormOutput](API_AssetTypeFormOutput.md) object map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `^(?![0-9_])\w+$|^_\w*[a-zA-Z0-9]\w*$`

 ** [Id](#API_GetAssetType_ResponseSyntax) **   <a name="Glue-GetAssetType-response-Id"></a>
The identifier of the asset type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [Name](#API_GetAssetType_ResponseSyntax) **   <a name="Glue-GetAssetType-response-Name"></a>
The name of the asset type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^(?![0-9_])\w+$|^_\w*[a-zA-Z0-9]\w*$`

## Errors
<a name="API_GetAssetType_Errors"></a>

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

## Examples
<a name="API_GetAssetType_Examples"></a>

### Example
<a name="API_GetAssetType_Example_1"></a>

The following example retrieves the built-in reference link asset type, whose `amazon::ReferenceLink` form holds the URI of the content a reference link points to.

```
aws glue get-asset-type --identifier amazon::ReferenceLink

{
    "Id": "amazon::ReferenceLink",
    "Name": "ReferenceLink",
    "Forms": {
        "amazon::GlueBasic": {
            "FormTypeId": "amazon::GlueBasic"
        },
        "catalog::Resource": {
            "FormTypeId": "catalog::Resource"
        },
        "amazon::ReferenceLink": {
            "FormTypeId": "amazon::ReferenceLink"
        }
    }
}
```

## See Also
<a name="API_GetAssetType_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/GetAssetType)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/GetAssetType)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/GetAssetType)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/GetAssetType)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/GetAssetType)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/GetAssetType)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/GetAssetType)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/GetAssetType)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/GetAssetType)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/GetAssetType)
