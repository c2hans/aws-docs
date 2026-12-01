---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_ManagedCrawlerDetails.html
---

# ManagedCrawlerDetails

Details of a crawler that AWS Glue creates and manages to synchronize a federated catalog.

## Contents
<a name="API_ManagedCrawlerDetails_Contents"></a>

 ** Status **   <a name="Glue-Type-ManagedCrawlerDetails-Status"></a>
The provisioning status of the managed crawler: `PROVISIONING`, `PROVISIONED`, or `FAILED`.
Type: String
Valid Values: `PROVISIONING | PROVISIONED | FAILED`
Required: Yes

 ** CrawlerArn **   <a name="Glue-Type-ManagedCrawlerDetails-CrawlerArn"></a>
The ARN of the managed crawler.
Type: String
Required: No

 ** Error **   <a name="Glue-Type-ManagedCrawlerDetails-Error"></a>
The error that occurred when provisioning the managed crawler failed.
Type: [ErrorDetail](API_ErrorDetail.md) object
Required: No

## See Also
<a name="API_ManagedCrawlerDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/ManagedCrawlerDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/ManagedCrawlerDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/ManagedCrawlerDetails)
