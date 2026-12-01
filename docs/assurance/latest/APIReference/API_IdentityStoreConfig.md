---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_IdentityStoreConfig.html
---

# IdentityStoreConfig

Identity store configuration you provide when creating or updating an environment. AWS Assurance creates and manages the IAM Identity Center application on your behalf.

## Contents
<a name="API_IdentityStoreConfig_Contents"></a>

 ** identityCenterRole **   <a name="assurance-Type-IdentityStoreConfig-identityCenterRole"></a>
The IAM role assumed through Trusted Identity Propagation to issue temporary credentials for IAM Identity Center users. Trust policy must allow the AWS Assurance service principal to sts:AssumeRole and sts:SetContext.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `arn:aws[a-zA-Z-]*:iam::[0-9]{12}:role/.+`
Required: Yes

 ** instanceArn **   <a name="assurance-Type-IdentityStoreConfig-instanceArn"></a>
The ARN of your IAM Identity Center instance.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:aws[a-zA-Z-]*:sso:::instance/.*`
Required: Yes

## See Also
<a name="API_IdentityStoreConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/IdentityStoreConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/IdentityStoreConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/IdentityStoreConfig)
