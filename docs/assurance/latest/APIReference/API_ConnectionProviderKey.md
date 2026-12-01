---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ConnectionProviderKey.html
---

# ConnectionProviderKey

Identifies a connection by the source that it connects to. Exactly one member is set.

## Contents
<a name="API_ConnectionProviderKey_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** github **   <a name="assurance-Type-ConnectionProviderKey-github"></a>
The account of a GitHub connection.
Type: [GitHubConnectionKey](API_GitHubConnectionKey.md) object
Required: No

 ** s3 **   <a name="assurance-Type-ConnectionProviderKey-s3"></a>
An Amazon S3 connection, identified by its source URI.
Type: [S3ConnectionKey](API_S3ConnectionKey.md) object
Required: No

 ** sharepoint **   <a name="assurance-Type-ConnectionProviderKey-sharepoint"></a>
The tenant of a SharePoint connection.
Type: [SharePointConnectionKey](API_SharePointConnectionKey.md) object
Required: No

## See Also
<a name="API_ConnectionProviderKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ConnectionProviderKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ConnectionProviderKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ConnectionProviderKey)
