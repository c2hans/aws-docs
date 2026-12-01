---
source_url: https://docs.aws.amazon.com/systems-manager-cloud-extensions/latest/APIReference/API_CapabilityDefinition.html
---

# CapabilityDefinition

The definition of a requested capability. Exactly one member is set, which indicates the capability type.

## Contents
<a name="API_CapabilityDefinition_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** aws **   <a name="systemsmanagercloudextensions-Type-CapabilityDefinition-aws"></a>
Permission to call AWS service APIs.
Type: [AwsServiceCapability](API_AwsServiceCapability.md) object
Required: No

 ** exec **   <a name="systemsmanagercloudextensions-Type-CapabilityDefinition-exec"></a>
Permission to run a host command.
Type: [ExecCapability](API_ExecCapability.md) object
Required: No

 ** filesystem **   <a name="systemsmanagercloudextensions-Type-CapabilityDefinition-filesystem"></a>
Access to the host file system.
Type: [FileSystemCapability](API_FileSystemCapability.md) object
Required: No

## See Also
<a name="API_CapabilityDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudextensions-2026-11-29/CapabilityDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudextensions-2026-11-29/CapabilityDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudextensions-2026-11-29/CapabilityDefinition)
