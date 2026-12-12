---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_invoicing_GetEinvoiceDocument.html
---

# GetEinvoiceDocument

 * **This feature API is subject to changing at any time. For more information, see the [AWS Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).** *

Returns one of your e-invoices as a document in a standard e-invoicing format. You can import the document into procurement or accounts payable systems that accept Universal Business Language (UBL) 2.1 or Commerce eXtensible Markup Language (cXML) 1.2. These systems can then process your AWS invoices without manual data entry.

You can get only the e-invoices that belong to the AWS account that makes the request. If the e-invoice doesn't exist or belongs to another account, you receive a `ResourceNotFoundException`. E-invoices for billing periods that start before January 1, 2024 (UTC) aren't supported, and you receive a `ValidationException`.

## Request Syntax
<a name="API_invoicing_GetEinvoiceDocument_RequestSyntax"></a>

```
{
   "DocumentFormat": "{{string}}",
   "EinvoiceId": "{{string}}"
}
```

## Request Parameters
<a name="API_invoicing_GetEinvoiceDocument_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [DocumentFormat](#API_invoicing_GetEinvoiceDocument_RequestSyntax) **   <a name="awscostmanagement-invoicing_GetEinvoiceDocument-request-DocumentFormat"></a>
The standard format to return the e-invoice document in.
Type: String
Valid Values: `UBL_2_1 | CXML_1_2`
Required: Yes

 ** [EinvoiceId](#API_invoicing_GetEinvoiceDocument_RequestSyntax) **   <a name="awscostmanagement-invoicing_GetEinvoiceDocument-request-EinvoiceId"></a>
The ID of the e-invoice to get the document for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `\S+`
Required: Yes

## Response Syntax
<a name="API_invoicing_GetEinvoiceDocument_ResponseSyntax"></a>

```
{
   "Document": "string",
   "DocumentFormat": "string",
   "EinvoiceId": "string"
}
```

## Response Elements
<a name="API_invoicing_GetEinvoiceDocument_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Document](#API_invoicing_GetEinvoiceDocument_ResponseSyntax) **   <a name="awscostmanagement-invoicing_GetEinvoiceDocument-response-Document"></a>
The e-invoice document, as an XML string in the requested format.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10485760.

 ** [DocumentFormat](#API_invoicing_GetEinvoiceDocument_ResponseSyntax) **   <a name="awscostmanagement-invoicing_GetEinvoiceDocument-response-DocumentFormat"></a>
The standard format that the document was generated in.
Type: String
Valid Values: `UBL_2_1 | CXML_1_2`

 ** [EinvoiceId](#API_invoicing_GetEinvoiceDocument_ResponseSyntax) **   <a name="awscostmanagement-invoicing_GetEinvoiceDocument-response-EinvoiceId"></a>
The ID of the e-invoice that the document was generated for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `\S+`

## Errors
<a name="API_invoicing_GetEinvoiceDocument_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient access to perform this action.
 ** resourceName **
You don't have sufficient access to perform this action.
HTTP Status Code: 400

 ** InternalServerException **
The processing request failed because of an unknown error, exception, or failure.
 ** retryAfterSeconds **
The processing request failed because of an unknown error, exception, or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource could not be found.
 ** resourceName **
The resource could not be found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 400

 ** ValidationException **
 The input fails to satisfy the constraints specified by an AWS service.
 ** fieldList **
 The input fails to satisfy the constraints specified by an AWS service.
 ** reason **
You don't have sufficient access to perform this action.
 ** resourceName **
You don't have sufficient access to perform this action.
HTTP Status Code: 400

## See Also
<a name="API_invoicing_GetEinvoiceDocument_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/invoicing-2024-12-01/GetEinvoiceDocument)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/invoicing-2024-12-01/GetEinvoiceDocument)
