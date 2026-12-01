---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ActionCallDetail.html
---

# ActionCallDetail

Shows how many calls the agent made to one API action of one AWS service, and how many of those calls succeeded and failed.

## Contents
<a name="API_ActionCallDetail_Contents"></a>

 ** api **   <a name="assurance-Type-ActionCallDetail-api"></a>
The name of the API action, such as `PutItem`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z][a-zA-Z0-9]*`
Required: Yes

 ** failureCount **   <a name="assurance-Type-ActionCallDetail-failureCount"></a>
The number of calls to the API action that failed.
Type: Integer
Required: Yes

 ** service **   <a name="assurance-Type-ActionCallDetail-service"></a>
The endpoint name of the AWS service, such as `dynamodb.amazonaws.com`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-z0-9][a-z0-9.-]*`
Required: Yes

 ** successCount **   <a name="assurance-Type-ActionCallDetail-successCount"></a>
The number of calls to the API action that succeeded.
Type: Integer
Required: Yes

## See Also
<a name="API_ActionCallDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ActionCallDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ActionCallDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ActionCallDetail)
