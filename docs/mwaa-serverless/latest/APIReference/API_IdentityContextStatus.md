---
source_url: https://docs.aws.amazon.com/mwaa-serverless/latest/APIReference/API_IdentityContextStatus.html
---

# IdentityContextStatus

Describes whether scheduled runs of a workflow version can still carry the identity context from the request that created that version. Amazon Managed Workflows for Apache Airflow Serverless returns this information only for workflows that have `OnBehalfOf` set to `ORIGIN_IDENTITY`.

## Contents
<a name="API_IdentityContextStatus_Contents"></a>

 ** ExpiresAt **   <a name="mwaaserverless-Type-IdentityContextStatus-ExpiresAt"></a>
This value is the latest time that scheduled runs can carry the identity context, in ISO 8601 date-time format. Amazon Managed Workflows for Apache Airflow Serverless can't renew the identity context past this time. For IAM Identity Center users, the background session duration that you configure sets this limit. To extend it, update the workflow with `OnBehalfOf` set to `ORIGIN_IDENTITY` again.
Type: Timestamp
Required: No

 ** Reason **   <a name="mwaaserverless-Type-IdentityContextStatus-Reason"></a>
This message explains why `Status` is `EXPIRED`, for example because the identity context reached its maximum lifetime or was revoked. Amazon Managed Workflows for Apache Airflow Serverless returns this field only when `Status` is `EXPIRED`.
Type: String
Required: No

 ** Status **   <a name="mwaaserverless-Type-IdentityContextStatus-Status"></a>
The identity context has one of the following statuses:
+  `ACTIVE` – Scheduled runs can carry the identity context.
+  `EXPIRED` – Scheduled runs can't carry the identity context, and they fail until you update the workflow with `OnBehalfOf` set to `ORIGIN_IDENTITY` again. Sign the update request with credentials that include the identity context that you want scheduled runs to carry.
Type: String
Valid Values: `ACTIVE | EXPIRED`
Required: No

## See Also
<a name="API_IdentityContextStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/mwaa-serverless-2024-07-26/IdentityContextStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/mwaa-serverless-2024-07-26/IdentityContextStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/mwaa-serverless-2024-07-26/IdentityContextStatus)
