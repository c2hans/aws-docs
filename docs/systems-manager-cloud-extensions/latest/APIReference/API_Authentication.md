---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_Authentication.html
---

# Authentication

Controls how clients identify themselves when they interact with an extension.

## Contents
<a name="API_Authentication_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** extensionKey **   <a name="systemsmanagercloudextensions-Type-Authentication-extensionKey"></a>
Clients sign requests with Signature Version 4 (SigV4), using an extension key that the service issues.
Type: [ExtensionKey](API_ExtensionKey.md) object
Required: No

 ** none **   <a name="systemsmanagercloudextensions-Type-Authentication-none"></a>
Specifies whether clients can interact with the extension interface without authenticating. Without authentication, any process that can reach the local endpoint can call the extension.
Type: Boolean
Required: No

 ** runtimeCredentials **   <a name="systemsmanagercloudextensions-Type-Authentication-runtimeCredentials"></a>
Clients sign requests with AWS Signature Version 4 (SigV4), using the AWS credentials that the Cloud Extensions orchestrator gets from its environment. This is the default authentication when you don't specify one.
Type: [RuntimeCredentials](API_RuntimeCredentials.md) object
Required: No

## See Also
<a name="API_Authentication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/Authentication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/Authentication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/Authentication)
