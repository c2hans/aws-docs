---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_ExtensionKey.html
---

# ExtensionKey

A Signature Version 4 (SigV4) key that clients use to interact with an extension interface. An extension key has an access key ID and a secret key.

## Contents
<a name="API_ExtensionKey_Contents"></a>

 ** accessKeyId **   <a name="systemsmanagercloudextensions-Type-ExtensionKey-accessKeyId"></a>
The SigV4 access key ID, which the service generates. The ID is `CXEK` followed by 16 uppercase letters or digits. The service sets this value and ignores any value that you supply in a request. The access key ID stays the same when you update the profile.
Type: String
Pattern: `CXEK[A-Z0-9]{16}`
Required: No

 ** secretKey **   <a name="systemsmanagercloudextensions-Type-ExtensionKey-secretKey"></a>
The SigV4 secret key, which you supply inline or by reference to an AWS Secrets Manager secret. If you omit the secret key, the service generates a literal secret key. An update that doesn't supply a secret key rotates the key.
Type: [SecretKey](API_SecretKey.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_ExtensionKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/ExtensionKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/ExtensionKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/ExtensionKey)
