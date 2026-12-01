---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_PublisherReportPeriod.html
---

# PublisherReportPeriod

The first and last dates of the time period that a publisher report covers. Both dates are included in the period.

## Contents
<a name="API_PublisherReportPeriod_Contents"></a>

 ** endDate **   <a name="ecrpublic-Type-PublisherReportPeriod-endDate"></a>
The last date of the period, in UTC, in the format `YYYY-MM-DD`. For example, `2026-10-31`.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[0-9]{4}-[0-9]{2}-[0-9]{2}`
Required: Yes

 ** startDate **   <a name="ecrpublic-Type-PublisherReportPeriod-startDate"></a>
The first date of the period, in UTC, in the format `YYYY-MM-DD`. For example, `2026-10-01`.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[0-9]{4}-[0-9]{2}-[0-9]{2}`
Required: Yes

## See Also
<a name="API_PublisherReportPeriod_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/PublisherReportPeriod)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/PublisherReportPeriod)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/PublisherReportPeriod)
