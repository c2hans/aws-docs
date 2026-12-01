---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RepositorySummary.html
---

# RepositorySummary

A repository that a Git connection can access.

## Contents
<a name="API_RepositorySummary_Contents"></a>

 ** DefaultBranch **   <a name="amplifygen3-Type-RepositorySummary-DefaultBranch"></a>
The repository's default branch, such as main.
Type: String
Required: Yes

 ** Name **   <a name="amplifygen3-Type-RepositorySummary-Name"></a>
The name of the repository.
Type: String
Required: Yes

 ** Owner **   <a name="amplifygen3-Type-RepositorySummary-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, this is the user or organization name.
+ For GitLab, this is the user name.
Type: String
Required: Yes

 ** Provider **   <a name="amplifygen3-Type-RepositorySummary-Provider"></a>
The Git provider.
Type: String
Valid Values: `GITHUB | GITLAB`
Required: Yes

 ** RepositoryPath **   <a name="amplifygen3-Type-RepositorySummary-RepositoryPath"></a>
The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app.
Type: String
Required: Yes

 ** CloneUrl **   <a name="amplifygen3-Type-RepositorySummary-CloneUrl"></a>
The HTTPS URL for cloning the repository with Git.
Type: String
Required: No

 ** UpdatedAt **   <a name="amplifygen3-Type-RepositorySummary-UpdatedAt"></a>
The time when the repository last changed in the Git provider.
Type: Timestamp
Required: No

## See Also
<a name="API_RepositorySummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RepositorySummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RepositorySummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RepositorySummary)
