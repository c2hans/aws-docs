---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentUpdateSourceConfigRequest.html
---

# EnvironmentUpdateSourceConfigRequest

The source configuration to update for an environment.

## Contents
<a name="API_EnvironmentUpdateSourceConfigRequest_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** GitSource **   <a name="amplifygen3-Type-EnvironmentUpdateSourceConfigRequest-GitSource"></a>
The Git source information.
Type: [EnvironmentGitSourceRequest](API_EnvironmentGitSourceRequest.md) object
Required: No

 ** NoSource **   <a name="amplifygen3-Type-EnvironmentUpdateSourceConfigRequest-NoSource"></a>
Removes the configured source repository.
Type: [NoSource](API_NoSource.md) object
Required: No

## See Also
<a name="API_EnvironmentUpdateSourceConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentUpdateSourceConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentUpdateSourceConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentUpdateSourceConfigRequest)
