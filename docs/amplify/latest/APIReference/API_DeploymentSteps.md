---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeploymentSteps.html
---

# DeploymentSteps

The steps of a deployment. A step that doesn't apply to the deployment is absent. For example, a frontend-only app has no migration step. A step that hasn't run has a status of NOT\_STARTED.

## Contents
<a name="API_DeploymentSteps_Contents"></a>

 ** Build **   <a name="amplifygen3-Type-DeploymentSteps-Build"></a>
The build step.
Type: [BuildStep](API_BuildStep.md) object
Required: No

 ** Deploy **   <a name="amplifygen3-Type-DeploymentSteps-Deploy"></a>
The deploy step.
Type: [DeployStep](API_DeployStep.md) object
Required: No

 ** Migration **   <a name="amplifygen3-Type-DeploymentSteps-Migration"></a>
The database migration step.
Type: [MigrationStep](API_MigrationStep.md) object
Required: No

## See Also
<a name="API_DeploymentSteps_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeploymentSteps)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeploymentSteps)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeploymentSteps)
