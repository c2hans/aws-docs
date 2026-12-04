---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_NetworkScopeStateReason.html
---

# NetworkScopeStateReason

Contains a code and a message that describe why a network scope is in its current state.

## Contents
<a name="API_NetworkScopeStateReason_Contents"></a>

 ** Code **   <a name="networkmanager-Type-NetworkScopeStateReason-Code"></a>
A stable code that identifies why the resource is in its current state. Branch on this value rather than on `Message`.
Type: String
Valid Values: `SCOPE_OWNER_NOT_ORGANIZATION_MEMBER | NETWORK_MANAGER_SERVICE_ACCESS_NOT_ENABLED | SCOPE_OWNER_NOT_NETWORK_MANAGER_DELEGATED_ADMINISTRATOR | NETWORK_SECURITY_ANALYSIS_SERVICE_ACCESS_NOT_ENABLED | NETWORK_SECURITY_ANALYSIS_POLICY_TYPE_NOT_ENABLED | NETWORK_SECURITY_ANALYSIS_POLICY_MANAGEMENT_NOT_DELEGATED | PRINCIPALS_NOT_FULLY_COVERED`
Required: No

 ** Message **   <a name="networkmanager-Type-NetworkScopeStateReason-Message"></a>
A human-readable description of the reason, including details such as the action that was denied, the account, or the Region. Don't parse this value to determine state.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10000000.
Pattern: `[\s\S]*`
Required: No

## See Also
<a name="API_NetworkScopeStateReason_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/NetworkScopeStateReason)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/NetworkScopeStateReason)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/NetworkScopeStateReason)
