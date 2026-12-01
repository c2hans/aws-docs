---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_SharePointConnectionConfig.html
---

# SharePointConnectionConfig

The Microsoft Entra tenant and the SharePoint Online sites to connect.

## Contents
<a name="API_SharePointConnectionConfig_Contents"></a>

 ** sites **   <a name="assurance-Type-SharePointConnectionConfig-sites"></a>
The URLs of the SharePoint sites that the connection can read, from 1 to 50. Ask a SharePoint administrator to grant the AWS Assurance application read access to each site. The connection can't discover which sites your administrator granted, so list each one here.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[a-zA-Z0-9][a-zA-Z0-9.-]+[a-zA-Z0-9](/.*)?`
Required: Yes

 ** tenantId **   <a name="assurance-Type-SharePointConnectionConfig-tenantId"></a>
The ID of the Microsoft Entra tenant, in globally unique identifier (GUID) format. If you specify it, your administrator approves access in one visit to Microsoft. If you omit it, your administrator approves access in two visits.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: No

## See Also
<a name="API_SharePointConnectionConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/SharePointConnectionConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/SharePointConnectionConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/SharePointConnectionConfig)
