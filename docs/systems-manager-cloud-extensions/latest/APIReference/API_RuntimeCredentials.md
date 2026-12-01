---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_RuntimeCredentials.html
---

# RuntimeCredentials

Verifies clients against the AWS credentials of the Cloud Extensions orchestrator. Clients sign requests with the same credentials that the orchestrator has. This option works only when the credential source returns the same credentials to every process that reads it, such as an instance profile, an Amazon ECS task role, the environment of a Lambda function, or static keys in a shared credentials file. Credentials that are created separately for each reader, such as credentials from an assumed-role, AWS IAM Identity Center, or web identity profile, can't be verified.

## Contents
<a name="API_RuntimeCredentials_Contents"></a>

The members of this exception structure are context-dependent.

## See Also
<a name="API_RuntimeCredentials_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/RuntimeCredentials)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/RuntimeCredentials)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/RuntimeCredentials)
