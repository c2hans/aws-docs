---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondaryNetworkAclEntryKeyRequest.html
---

# SecondaryNetworkAclEntryKeyRequest

Describes the direction and rule number that identify an entry in a secondary network ACL.

## Contents
<a name="API_SecondaryNetworkAclEntryKeyRequest_Contents"></a>

 ** Direction **
The direction of traffic that the entry applies to.
Type: String
Valid Values: `ingress | egress`
Required: No

 ** RuleNumber **
The rule number of the entry.
Constraints: Positive integer from 1 to 32766.
Type: Integer
Required: No

## See Also
<a name="API_SecondaryNetworkAclEntryKeyRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondaryNetworkAclEntryKeyRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondaryNetworkAclEntryKeyRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondaryNetworkAclEntryKeyRequest)
