---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_HttpInterfaceOptions.html
---

# HttpInterfaceOptions

The options for an HTTP interface of an extension.

## Contents
<a name="API_HttpInterfaceOptions_Contents"></a>

 ** authentication **   <a name="systemsmanagercloudextensions-Type-HttpInterfaceOptions-authentication"></a>
The authentication that clients use when they call this interface. This value overrides the authentication in the `interfaceDefaults` of the profile.
Type: [Authentication](API_Authentication.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** basePath **   <a name="systemsmanagercloudextensions-Type-HttpInterfaceOptions-basePath"></a>
The URL path segment under which this interface is served, such as `secretsmanager`, without a leading slash. The service sets this value. A request that sets this value fails. A segment that starts with an underscore (`_`) is reserved for the endpoints of the Cloud Extensions orchestrator.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 256.
Pattern: `[a-zA-Z0-9~-][a-zA-Z0-9._~-]*`
Required: No

## See Also
<a name="API_HttpInterfaceOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/HttpInterfaceOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/HttpInterfaceOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/HttpInterfaceOptions)
