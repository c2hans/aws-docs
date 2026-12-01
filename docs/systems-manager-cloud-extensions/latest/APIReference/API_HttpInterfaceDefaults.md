---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_HttpInterfaceDefaults.html
---

# HttpInterfaceDefaults

The default options for the HTTP interfaces of the extensions in a profile.

## Contents
<a name="API_HttpInterfaceDefaults_Contents"></a>

 ** authentication **   <a name="systemsmanagercloudextensions-Type-HttpInterfaceDefaults-authentication"></a>
The default authentication for clients that call an HTTP interface. This authentication applies unless the profile entry sets authentication in the options for that interface. If you don't set a value, the profile uses `runtimeCredentials`.
Type: [Authentication](API_Authentication.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_HttpInterfaceDefaults_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/HttpInterfaceDefaults)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/HttpInterfaceDefaults)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/HttpInterfaceDefaults)
