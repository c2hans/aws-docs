---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AccessControlSummary.html
---

# AccessControlSummary

Summary information for an environment's access control configuration.

## Contents
<a name="API_AccessControlSummary_Contents"></a>

 ** EnvironmentName **   <a name="amplifygen3-Type-AccessControlSummary-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** Status **   <a name="amplifygen3-Type-AccessControlSummary-Status"></a>
The status of the access control configuration.
Type: String
Valid Values: `ENABLING | ENABLED | ENABLE_FAILED | UPDATING | UPDATE_FAILED | DISABLING | DISABLED | DISABLE_FAILED`
Required: Yes

 ** EnabledAt **   <a name="amplifygen3-Type-AccessControlSummary-EnabledAt"></a>
The time at which access control was enabled for the environment.
Type: Timestamp
Required: No

 ** ProviderType **   <a name="amplifygen3-Type-AccessControlSummary-ProviderType"></a>
The type of identity provider.
Type: String
Valid Values: `OIDC | IAM_IDENTITY_CENTER`
Required: No

 ** Rule **   <a name="amplifygen3-Type-AccessControlSummary-Rule"></a>
The rule that determines which users are granted access.
Type: [AccessControlRule](API_AccessControlRule.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** Scope **   <a name="amplifygen3-Type-AccessControlSummary-Scope"></a>
The scope that the access control configuration applies to.
Type: String
Valid Values: `ALL_DEPLOYMENTS | NON_ACTIVE_DEPLOYMENTS`
Required: No

## See Also
<a name="API_AccessControlSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AccessControlSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AccessControlSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AccessControlSummary)
