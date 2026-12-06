---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_AccountToAdd.html
---

# AccountToAdd

An account that you can add to the monitoring scope for a monitor, so that Network Flow Monitor can resolve the network paths for traffic to and from resources in the account.

## Contents
<a name="API_AccountToAdd_Contents"></a>

 ** accountId **   <a name="networkflowmonitor-Type-AccountToAdd-accountId"></a>
The ID of the account that you can add to the monitoring scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** membership **   <a name="networkflowmonitor-Type-AccountToAdd-membership"></a>
Whether the account is a member of the same organization as the account that owns the monitor. The membership status can be one of the following
+  `IN_ORG`: The account is a member of the same organization.
+  `NOT_IN_ORG`: The account isn't a member of the same organization.
+  `UNKNOWN`: Network Flow Monitor can't determine the organization membership of the account.
Type: String
Valid Values: `IN_ORG | NOT_IN_ORG | UNKNOWN`
Required: Yes

 ** region **   <a name="networkflowmonitor-Type-AccountToAdd-region"></a>
The AWS Region of the traffic that Network Flow Monitor identified for the account.
Type: String
Required: Yes

## See Also
<a name="API_AccountToAdd_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/AccountToAdd)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/AccountToAdd)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/AccountToAdd)
