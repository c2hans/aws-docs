---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_NetworkScopeSummary.html
---

# NetworkScopeSummary

Describes a network scope returned by `ListNetworkScopes`.

## Contents
<a name="API_NetworkScopeSummary_Contents"></a>

 ** AccessMode **   <a name="networkmanager-Type-NetworkScopeSummary-AccessMode"></a>
How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With `ACCOUNTS`, the account can be any AWS account. With `ORGANIZATIONS`, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it.
Type: String
Valid Values: `ACCOUNTS | ORGANIZATIONS`
Required: Yes

 ** CreatedAt **   <a name="networkmanager-Type-NetworkScopeSummary-CreatedAt"></a>
The date and time that the network scope was created.
Type: Timestamp
Required: Yes

 ** Name **   <a name="networkmanager-Type-NetworkScopeSummary-Name"></a>
The name of the network scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[\s\S]*`
Required: Yes

 ** NetworkScopeArn **   <a name="networkmanager-Type-NetworkScopeSummary-NetworkScopeArn"></a>
The Amazon Resource Name (ARN) of the network scope.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 500.
Pattern: `[\s\S]*`
Required: Yes

 ** NetworkScopeId **   <a name="networkmanager-Type-NetworkScopeSummary-NetworkScopeId"></a>
The ID of the network scope.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `[\s\S]*`
Required: Yes

 ** State **   <a name="networkmanager-Type-NetworkScopeSummary-State"></a>
The state of the network scope. To see the Regions of the network scope, call `GetNetworkScope`.
Type: String
Valid Values: `PENDING | AVAILABLE | UPDATING | DELETING | DELETED | FAILED`
Required: Yes

 ** StateReason **   <a name="networkmanager-Type-NetworkScopeSummary-StateReason"></a>
The reason for the current state of the network scope, if a reason applies.
Type: [NetworkScopeStateReason](API_NetworkScopeStateReason.md) object
Required: No

## See Also
<a name="API_NetworkScopeSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/NetworkScopeSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/NetworkScopeSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/NetworkScopeSummary)
