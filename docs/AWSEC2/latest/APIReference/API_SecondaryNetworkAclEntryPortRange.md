---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondaryNetworkAclEntryPortRange.html
---

# SecondaryNetworkAclEntryPortRange

Describes a range of ports for a secondary network ACL entry.

## Contents
<a name="API_SecondaryNetworkAclEntryPortRange_Contents"></a>

 ** from **
The first port in the range, or `-1` (all ports) for a protocol other than TCP (protocol 6) or UDP (protocol 17).
Type: Integer
Required: No

 ** to **
The last port in the range, or `-1` (all ports) for a protocol other than TCP (protocol 6) or UDP (protocol 17).
Type: Integer
Required: No

## See Also
<a name="API_SecondaryNetworkAclEntryPortRange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondaryNetworkAclEntryPortRange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondaryNetworkAclEntryPortRange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondaryNetworkAclEntryPortRange)
