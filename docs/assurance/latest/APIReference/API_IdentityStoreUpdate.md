---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_IdentityStoreUpdate.html
---

# IdentityStoreUpdate

Updates the identity store configuration. Provide a new configuration or set `disabled` to remove the current configuration.

## Contents
<a name="API_IdentityStoreUpdate_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** config **   <a name="assurance-Type-IdentityStoreUpdate-config"></a>
The new identity store configuration to apply.
Type: [IdentityStoreConfig](API_IdentityStoreConfig.md) object
Required: No

 ** disabled **   <a name="assurance-Type-IdentityStoreUpdate-disabled"></a>
Specifies whether to disable or remove identity store configuration.
Type: Boolean
Required: No

## See Also
<a name="API_IdentityStoreUpdate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/IdentityStoreUpdate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/IdentityStoreUpdate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/IdentityStoreUpdate)
