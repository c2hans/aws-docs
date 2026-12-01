---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_RecordVisibilityConfigurationUpdate.html
---

# RecordVisibilityConfigurationUpdate

A change to a registry's record visibility configuration. Specify exactly one of the following members:
+  `put` – Adds a configuration or replaces the whole existing configuration.
+  `delete` – Removes the configuration.

## Contents
<a name="API_RecordVisibilityConfigurationUpdate_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** delete **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationUpdate-delete"></a>
Removes the record visibility configuration.
Type: [RecordVisibilityConfigurationDelete](API_RecordVisibilityConfigurationDelete.md) object
Required: No

 ** put **   <a name="agentregistrycontrol-Type-RecordVisibilityConfigurationUpdate-put"></a>
Adds a record visibility configuration or replaces the whole existing configuration.
Type: [RecordVisibilityConfigurationPut](API_RecordVisibilityConfigurationPut.md) object
Required: No

## See Also
<a name="API_RecordVisibilityConfigurationUpdate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/RecordVisibilityConfigurationUpdate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/RecordVisibilityConfigurationUpdate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/RecordVisibilityConfigurationUpdate)
