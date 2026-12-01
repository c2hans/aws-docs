---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_IdentityStoreInfo.html
---

# IdentityStoreInfo

Identity store information returned in responses, includes the service-created application ARN.

## Contents
<a name="API_IdentityStoreInfo_Contents"></a>

 ** applicationArn **   <a name="assurance-Type-IdentityStoreInfo-applicationArn"></a>
The IAM Identity Center application ARN—created and managed by AWS Assurance.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:aws[a-zA-Z-]*:sso::[0-9]{12}:application/.*`
Required: No

 ** identityCenterRole **   <a name="assurance-Type-IdentityStoreInfo-identityCenterRole"></a>
The IAM role assumed through Trusted Identity Propagation to issue temporary credentials for IAM Identity Center users.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `arn:aws[a-zA-Z-]*:iam::[0-9]{12}:role/.+`
Required: No

 ** instanceArn **   <a name="assurance-Type-IdentityStoreInfo-instanceArn"></a>
The ARN of your IAM Identity Center instance, as provided at create or update time.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:aws[a-zA-Z-]*:sso:::instance/.*`
Required: No

 ** region **   <a name="assurance-Type-IdentityStoreInfo-region"></a>
The AWS Region of the IAM Identity Center instance.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

## See Also
<a name="API_IdentityStoreInfo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/IdentityStoreInfo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/IdentityStoreInfo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/IdentityStoreInfo)
