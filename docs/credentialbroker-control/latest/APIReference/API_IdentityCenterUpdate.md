---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_IdentityCenterUpdate.html
---

# IdentityCenterUpdate

Union describing the Identity Center action to take during UpdateCredentialProviderPool. Omit the field entirely to preserve the existing binding (no-op).

## Contents
<a name="API_IdentityCenterUpdate_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** associate **   <a name="credentialbrokercontrol-Type-IdentityCenterUpdate-associate"></a>
Associate Identity Center with the pool using the provided configuration.
Type: [IdentityCenterConfiguration](API_IdentityCenterConfiguration.md) object
Required: No

 ** disassociate **   <a name="credentialbrokercontrol-Type-IdentityCenterUpdate-disassociate"></a>
Disassociate Identity Center from the pool. The existing application is deleted.
Type: Structure
Required: No

## See Also
<a name="API_IdentityCenterUpdate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/IdentityCenterUpdate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/IdentityCenterUpdate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/IdentityCenterUpdate)
