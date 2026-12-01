---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_CreateGlossary.html
---

# CreateGlossary

Creates a business glossary in AWS Glue Data Catalog. A glossary is a container for glossary terms that define business concepts.

## Request Syntax
<a name="API_CreateGlossary_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "Description": "{{string}}",
   "Name": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateGlossary_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateGlossary_RequestSyntax) **   <a name="Glue-CreateGlossary-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** [Description](#API_CreateGlossary_RequestSyntax) **   <a name="Glue-CreateGlossary-request-Description"></a>
The description of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

 ** [Name](#API_CreateGlossary_RequestSyntax) **   <a name="Glue-CreateGlossary-request-Name"></a>
The name of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

## Response Syntax
<a name="API_CreateGlossary_ResponseSyntax"></a>

```
{
   "Description": "string",
   "Id": "string",
   "Name": "string"
}
```

## Response Elements
<a name="API_CreateGlossary_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Description](#API_CreateGlossary_ResponseSyntax) **   <a name="Glue-CreateGlossary-response-Description"></a>
The description of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

 ** [Id](#API_CreateGlossary_ResponseSyntax) **   <a name="Glue-CreateGlossary-response-Id"></a>
The unique identifier of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 36.
Pattern: `^[a-z0-9]+$`

 ** [Name](#API_CreateGlossary_ResponseSyntax) **   <a name="Glue-CreateGlossary-response-Name"></a>
The name of the glossary.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

## Errors
<a name="API_CreateGlossary_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** AlreadyExistsException **
A resource to be created or added already exists.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** ConcurrentModificationException **
Two processes are trying to modify a resource simultaneously.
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
<a name="API_CreateGlossary_Examples"></a>

### Example
<a name="API_CreateGlossary_Example_1"></a>

The following example creates a business glossary.

```
aws glue create-glossary \
    --name "Sales Terms" \
    --description "Glossary of sales-domain business terms"

{
    "Id": "6n5f21s641nbjb",
    "Name": "Sales Terms",
    "Description": "Glossary of sales-domain business terms"
}
```

## See Also
<a name="API_CreateGlossary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/glue-2017-03-31/CreateGlossary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/CreateGlossary)
