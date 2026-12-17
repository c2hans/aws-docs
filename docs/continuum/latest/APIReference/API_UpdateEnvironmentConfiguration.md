---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_UpdateEnvironmentConfiguration.html
---

# UpdateEnvironmentConfiguration

The update Environment Configuration.

## Contents
<a name="API_UpdateEnvironmentConfiguration_Contents"></a>

 ** codeConfiguration **   <a name="continuum-Type-UpdateEnvironmentConfiguration-codeConfiguration"></a>
The code Configuration.
Type: [UpdateCodeConfiguration](API_UpdateCodeConfiguration.md) object
Required: No

 ** pentestConfiguration **   <a name="continuum-Type-UpdateEnvironmentConfiguration-pentestConfiguration"></a>
Changes to the pentest configuration. Omission or null preserves it. An empty object, or an object whose members are all null, removes it. Each member that is set replaces the stored member; unset members keep their stored values.
Type: [PentestConfigurationInput](API_PentestConfigurationInput.md) object
Required: No

## See Also
<a name="API_UpdateEnvironmentConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/UpdateEnvironmentConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/UpdateEnvironmentConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/UpdateEnvironmentConfiguration)
