---
source_url: https://docs.aws.amazon.com/mwaa-serverless/latest/APIReference/API_OnBehalfOfDetails.html
---

# OnBehalfOfDetails

Describes the identity context that a workflow or workflow run carries in addition to the execution role. For a workflow, Amazon Managed Workflows for Apache Airflow Serverless returns this information only when the workflow has `OnBehalfOf` set to `ORIGIN_IDENTITY`. For a workflow run, Amazon Managed Workflows for Apache Airflow Serverless returns this information only when the run executes with identity context, whatever the `OnBehalfOf` value of the workflow is.

## Contents
<a name="API_OnBehalfOfDetails_Contents"></a>

 ** Subject **   <a name="mwaaserverless-Type-OnBehalfOfDetails-Subject"></a>
The display identifier from the identity context that the workflow or workflow run carries, such as an email address or user ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: No

## See Also
<a name="API_OnBehalfOfDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/mwaa-serverless-2024-07-26/OnBehalfOfDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/mwaa-serverless-2024-07-26/OnBehalfOfDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/mwaa-serverless-2024-07-26/OnBehalfOfDetails)
