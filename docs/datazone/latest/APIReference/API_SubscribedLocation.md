---
source_url: https://docs.aws.amazon.com/datazone/latest/APIReference/API_SubscribedLocation.html
---

# SubscribedLocation

The AWS account and Region in which a subscription grant is fulfilled. If you don't specify a location, the grant is fulfilled in place, in the same account and Region as the published resource.

## Contents
<a name="API_SubscribedLocation_Contents"></a>

 ** accountId **   <a name="datazone-Type-SubscribedLocation-accountId"></a>
The ID of the AWS account in which the subscription grant is fulfilled.
Type: String
Pattern: `\d{12}`
Required: Yes

 ** region **   <a name="datazone-Type-SubscribedLocation-region"></a>
The AWS Region in which the subscription grant is fulfilled.
Type: String
Pattern: `[a-z]{2}-[a-z]{4,10}-\d`
Required: Yes

## See Also
<a name="API_SubscribedLocation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/datazone-2018-05-10/SubscribedLocation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/datazone-2018-05-10/SubscribedLocation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/datazone-2018-05-10/SubscribedLocation)
