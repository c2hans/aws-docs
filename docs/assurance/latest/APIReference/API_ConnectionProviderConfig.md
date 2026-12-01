---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ConnectionProviderConfig.html
---

# ConnectionProviderConfig

Specifies the evidence source of a connection. Set exactly one member.

## Contents
<a name="API_ConnectionProviderConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** github **   <a name="assurance-Type-ConnectionProviderConfig-github"></a>
A GitHub organization or user account.
Type: [GitHubConnectionConfig](API_GitHubConnectionConfig.md) object
Required: No

 ** s3 **   <a name="assurance-Type-ConnectionProviderConfig-s3"></a>
An Amazon S3 bucket, or a prefix within a bucket.
Type: [S3ConnectionConfig](API_S3ConnectionConfig.md) object
Required: No

 ** sharepoint **   <a name="assurance-Type-ConnectionProviderConfig-sharepoint"></a>
A SharePoint Online tenant and the sites to read.
Type: [SharePointConnectionConfig](API_SharePointConnectionConfig.md) object
Required: No

## See Also
<a name="API_ConnectionProviderConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ConnectionProviderConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ConnectionProviderConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ConnectionProviderConfig)
