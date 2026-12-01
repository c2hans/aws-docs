---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_EnvironmentConnectionSummary.html
---

# EnvironmentConnectionSummary

Summary view of a single environment connection.

## Contents
<a name="API_EnvironmentConnectionSummary_Contents"></a>

 ** connectionType **   <a name="assurance-Type-EnvironmentConnectionSummary-connectionType"></a>
The type of provider for the connection.
Type: String
Valid Values: `s3 | github | sharepoint`
Required: Yes

 ** status **   <a name="assurance-Type-EnvironmentConnectionSummary-status"></a>
The current lifecycle state of the environment connection.
Type: String
Valid Values: `ACTIVE | PENDING`
Required: Yes

 ** connectionId **   <a name="assurance-Type-EnvironmentConnectionSummary-connectionId"></a>
The ID of the connection. Pass it as `connectionId` to `ListConnectionItems`, `PutEvidence`, and `DeleteEnvironmentConnection`. An environment can have more than one connection to the same provider, and this ID identifies one of them.
An Amazon S3 connection doesn't have this value. To identify an Amazon S3 connection, use `s3.sourceUri`.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: No

 ** createdAt **   <a name="assurance-Type-EnvironmentConnectionSummary-createdAt"></a>
The timestamp when the connection was created.
Type: Timestamp
Required: No

 ** github **   <a name="assurance-Type-EnvironmentConnectionSummary-github"></a>
The configuration of a GitHub connection. The summary includes this field when `connectionType` is `github`.
Type: [GitHubConnectionDetails](API_GitHubConnectionDetails.md) object
Required: No

 ** s3 **   <a name="assurance-Type-EnvironmentConnectionSummary-s3"></a>
The configuration of an Amazon S3 connection. Present when `connectionType` is `s3`.
Type: [S3ConnectionDetails](API_S3ConnectionDetails.md) object
Required: No

 ** sharepoint **   <a name="assurance-Type-EnvironmentConnectionSummary-sharepoint"></a>
The configuration of a SharePoint connection. The summary includes this field when `connectionType` is `sharepoint`.
Type: [SharePointConnectionDetails](API_SharePointConnectionDetails.md) object
Required: No

## See Also
<a name="API_EnvironmentConnectionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/EnvironmentConnectionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/EnvironmentConnectionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/EnvironmentConnectionSummary)
