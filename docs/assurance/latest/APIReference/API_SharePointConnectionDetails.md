---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_SharePointConnectionDetails.html
---

# SharePointConnectionDetails

The Microsoft Entra tenant and SharePoint Online sites that a connection reads.

## Contents
<a name="API_SharePointConnectionDetails_Contents"></a>

 ** tenantId **   <a name="assurance-Type-SharePointConnectionDetails-tenantId"></a>
The ID of the Microsoft Entra tenant that the administrator approved access in.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: Yes

 ** sites **   <a name="assurance-Type-SharePointConnectionDetails-sites"></a>
The URLs of the SharePoint sites that the connection can read.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[a-zA-Z0-9][a-zA-Z0-9.-]+[a-zA-Z0-9](/.*)?`
Required: No

 ** siteUrl **   <a name="assurance-Type-SharePointConnectionDetails-siteUrl"></a>
A site URL that the connection resolved. This field is empty if the connection didn't resolve a site URL.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[a-zA-Z0-9][a-zA-Z0-9.-]+[a-zA-Z0-9](/.*)?`
Required: No

## See Also
<a name="API_SharePointConnectionDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/SharePointConnectionDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/SharePointConnectionDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/SharePointConnectionDetails)
