---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_SharePointConnectionKey.html
---

# SharePointConnectionKey

Identifies a SharePoint connection by its Microsoft Entra tenant.

## Contents
<a name="API_SharePointConnectionKey_Contents"></a>

 ** tenantId **   <a name="assurance-Type-SharePointConnectionKey-tenantId"></a>
The ID of the Microsoft Entra tenant. This is the `sharepoint.tenantId` value in `ListEnvironmentConnections`.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`
Required: Yes

## See Also
<a name="API_SharePointConnectionKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/SharePointConnectionKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/SharePointConnectionKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/SharePointConnectionKey)
