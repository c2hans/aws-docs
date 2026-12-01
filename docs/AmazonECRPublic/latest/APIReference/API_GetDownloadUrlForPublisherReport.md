---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_GetDownloadUrlForPublisherReport.html
---

# GetDownloadUrlForPublisherReport

Returns a URL that you can use to download a publisher report as a compressed CSV file. You can download only reports for your own account. Use `ListPublisherReports` to get the report IDs.

## Request Syntax
<a name="API_GetDownloadUrlForPublisherReport_RequestSyntax"></a>

```
{
   "reportId": "{{string}}"
}
```

## Request Parameters
<a name="API_GetDownloadUrlForPublisherReport_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [reportId](#API_GetDownloadUrlForPublisherReport_RequestSyntax) **   <a name="ecrpublic-GetDownloadUrlForPublisherReport-request-reportId"></a>
The ID of the publisher report to download.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Response Syntax
<a name="API_GetDownloadUrlForPublisherReport_ResponseSyntax"></a>

```
{
   "downloadUrl": "string",
   "reportId": "string"
}
```

## Response Elements
<a name="API_GetDownloadUrlForPublisherReport_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [downloadUrl](#API_GetDownloadUrlForPublisherReport_ResponseSyntax) **   <a name="ecrpublic-GetDownloadUrlForPublisherReport-response-downloadUrl"></a>
The URL that you can use to download the publisher report. The URL is valid for up to one hour and can expire sooner. If the download fails, call `GetDownloadUrlForPublisherReport` again.
Type: String

 ** [reportId](#API_GetDownloadUrlForPublisherReport_ResponseSyntax) **   <a name="ecrpublic-GetDownloadUrlForPublisherReport-response-reportId"></a>
The ID of the publisher report.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

## Errors
<a name="API_GetDownloadUrlForPublisherReport_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InvalidParameterException **
The specified parameter is invalid. Review the available parameters for the API request.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** LimitExceededException **
The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see [Amazon ECR Public service quotas](https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html) in the Amazon Elastic Container Registry Public User Guide.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** PublisherReportNotFoundException **
The specified publisher report can't be found. Check the report ID, and use `ListPublisherReports` to list the available reports.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

 ** ServerException **
These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact AWS Support.
 ** message **
The error message associated with the exception.
HTTP Status Code: 500

 ** UnsupportedCommandException **
The action isn't supported in this Region. Check that the action is available in the AWS Region that you're using, and try again in a supported Region.
 ** message **
The error message associated with the exception.
HTTP Status Code: 400

## See Also
<a name="API_GetDownloadUrlForPublisherReport_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/GetDownloadUrlForPublisherReport)
