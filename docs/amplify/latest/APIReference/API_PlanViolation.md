---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_PlanViolation.html
---

# PlanViolation

One reason an account's resources do not fit a target plan.

## Contents
<a name="API_PlanViolation_Contents"></a>

 ** Code **   <a name="amplifygen3-Type-PlanViolation-Code"></a>
The code that identifies the type of violation.
Type: String
Valid Values: `APP_LIMIT | ENVIRONMENT_LIMIT | BACKEND_LIMIT | BRANCH_LIMIT | BRANCH_STORAGE_LIMIT | DATABASE_MAX_CAPACITY_LIMIT | DATABASE_BACKUP_RETENTION_LIMIT | GRADUAL_DEPLOY | VPC_BINDING | OIDC`
Required: Yes

 ** AppLimits **   <a name="amplifygen3-Type-PlanViolation-AppLimits"></a>
The per-app breakdown for a per-app limit that apps exceed under the target plan.
Type: Array of [AppLimit](API_AppLimit.md) objects
Array Members: Minimum number of 0 items. Maximum number of 200 items.
Required: No

 ** Message **   <a name="amplifygen3-Type-PlanViolation-Message"></a>
A human-readable description of the violation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

 ** RegionLimits **   <a name="amplifygen3-Type-PlanViolation-RegionLimits"></a>
The per-Region breakdown for a limit that the account exceeds under the target plan.
Type: Array of [RegionLimit](API_RegionLimit.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** Resources **   <a name="amplifygen3-Type-PlanViolation-Resources"></a>
The resources the target plan does not support.
Type: Array of [ViolationResource](API_ViolationResource.md) objects
Array Members: Minimum number of 0 items. Maximum number of 200 items.
Required: No

## See Also
<a name="API_PlanViolation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/PlanViolation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/PlanViolation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/PlanViolation)
