---
source_url: https://docs.aws.amazon.com/awssupport/latest/APIReference/API_DescribeTrustedAdvisorCheckResult.html
---

# DescribeTrustedAdvisorCheckResult

Returns the results of the AWS Trusted Advisor check that has the specified check ID. You can get the check IDs by calling the [DescribeTrustedAdvisorChecks](API_DescribeTrustedAdvisorChecks.md) operation.

The response contains a [TrustedAdvisorCheckResult](API_TrustedAdvisorCheckResult.md) object, which contains these three objects:
+  [TrustedAdvisorCategorySpecificSummary](API_TrustedAdvisorCategorySpecificSummary.md)
+  [TrustedAdvisorResourceDetail](API_TrustedAdvisorResourceDetail.md)
+  [TrustedAdvisorResourcesSummary](API_TrustedAdvisorResourcesSummary.md)

In addition, the response contains these fields:
+  **status** - The alert status of the check can be `ok` (green), `warning` (yellow), `error` (red), or `not_available`.
+  **timestamp** - The time of the last refresh of the check.
+  **checkId** - The unique identifier for the check.

**Note**
You must have an AWS Business Support\+, AWS Enterprise Support, or AWS Unified Operations plan to use the AWS Support API. If you're in an AWS Region that doesn't offer one of these AWS Support plans, or if you haven't transitioned to one of these plans, you can use the AWS Support API with a Business, Enterprise On-Ramp, or Enterprise Support plan.
If you call the AWS Support API from an account that doesn't have an AWS Business Support\+, AWS Enterprise Support, or AWS Unified Operations plan, the `SubscriptionRequiredException` error message appears. For information about changing your support plan, see [AWS Support](http://aws.amazon.com/premiumsupport/).

To call the AWS Trusted Advisor operations in the AWS Support API, you must use the US East (N. Virginia) endpoint. Currently, the US West (Oregon) and Europe (Ireland) endpoints don't support the Trusted Advisor operations. For more information, see [About the AWS Support API](https://docs.aws.amazon.com/awssupport/latest/user/about-support-api.html#endpoint) in the * AWS Support User Guide*.

You can call the Trusted Advisor operations in the AWS Support API only over the AWS Support endpoint. The AWS Support service interface VPC endpoint (AWS PrivateLink, `com.amazonaws.us-east-1.support`) doesn't serve the Trusted Advisor operations. If you call the AWS Support API through an interface VPC endpoint that has private DNS enabled, requests to the Trusted Advisor operations return an `UnknownOperationException` error.

To call these operations from a VPC, send them to the AWS Support endpoint instead of through the interface VPC endpoint. To access Trusted Advisor over AWS PrivateLink, use the [Trusted Advisor API](https://docs.aws.amazon.com/trustedadvisor/latest/APIReference/Welcome.html), which supports interface VPC endpoints (`com.amazonaws.region.trustedadvisor`).

## Request Syntax
<a name="API_DescribeTrustedAdvisorCheckResult_RequestSyntax"></a>

```
{
   "checkId": "{{string}}",
   "language": "{{string}}"
}
```

## Request Parameters
<a name="API_DescribeTrustedAdvisorCheckResult_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [checkId](#API_DescribeTrustedAdvisorCheckResult_RequestSyntax) **   <a name="AWSSupport-DescribeTrustedAdvisorCheckResult-request-checkId"></a>
The unique identifier for the Trusted Advisor check.
Type: String

 ** [language](#API_DescribeTrustedAdvisorCheckResult_RequestSyntax) **   <a name="AWSSupport-DescribeTrustedAdvisorCheckResult-request-language"></a>
The ISO 639-1 code for the language that you want your check results to appear in.
The Support API currently supports the following languages for Trusted Advisor:
+ Chinese, Simplified - `zh`
+ Chinese, Traditional - `zh_TW`
+ English - `en`
+ French - `fr`
+ German - `de`
+ Indonesian - `id`
+ Italian - `it`
+ Japanese - `ja`
+ Korean - `ko`
+ Portuguese, Brazilian - `pt_BR`
+ Spanish - `es`
Type: String

## Response Syntax
<a name="API_DescribeTrustedAdvisorCheckResult_ResponseSyntax"></a>

```
{
   "result": {
      "categorySpecificSummary": {
         "costOptimizing": {
            "estimatedMonthlySavings": number,
            "estimatedPercentMonthlySavings": number
         }
      },
      "checkId": "string",
      "flaggedResources": [
         {
            "isSuppressed": boolean,
            "metadata": [ "string" ],
            "region": "string",
            "resourceId": "string",
            "status": "string"
         }
      ],
      "resourcesSummary": {
         "resourcesFlagged": number,
         "resourcesIgnored": number,
         "resourcesProcessed": number,
         "resourcesSuppressed": number
      },
      "status": "string",
      "timestamp": "string"
   }
}
```

## Response Elements
<a name="API_DescribeTrustedAdvisorCheckResult_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [result](#API_DescribeTrustedAdvisorCheckResult_ResponseSyntax) **   <a name="AWSSupport-DescribeTrustedAdvisorCheckResult-response-result"></a>
The detailed results of the Trusted Advisor check.
Type: [TrustedAdvisorCheckResult](API_TrustedAdvisorCheckResult.md) object

## Errors
<a name="API_DescribeTrustedAdvisorCheckResult_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InternalServerError **
An internal server error occurred.
 ** message **
An internal server error occurred.
HTTP Status Code: 500

 ** ThrottlingException **
 You have exceeded the maximum allowed TPS (Transactions Per Second) for the operations.
HTTP Status Code: 400

## See Also
<a name="API_DescribeTrustedAdvisorCheckResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/support-2013-04-15/DescribeTrustedAdvisorCheckResult)
