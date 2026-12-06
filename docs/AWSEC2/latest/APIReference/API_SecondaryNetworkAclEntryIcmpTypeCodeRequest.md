---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondaryNetworkAclEntryIcmpTypeCodeRequest.html
---

# SecondaryNetworkAclEntryIcmpTypeCodeRequest

Describes the ICMP type and code that a secondary network ACL entry applies to.

## Contents
<a name="API_SecondaryNetworkAclEntryIcmpTypeCodeRequest_Contents"></a>

 ** Code **
The ICMP code. Specify `-1` for all codes for the ICMP type, or a code from 0 to 255. `Code` is required when you specify `IcmpTypeCode`.
Type: Integer
Required: No

 ** Type **
The ICMP type. Specify `-1` for all types, or a type from 0 to 255. `Type` is required when you specify `IcmpTypeCode`.
Type: Integer
Required: No

## See Also
<a name="API_SecondaryNetworkAclEntryIcmpTypeCodeRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondaryNetworkAclEntryIcmpTypeCodeRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondaryNetworkAclEntryIcmpTypeCodeRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondaryNetworkAclEntryIcmpTypeCodeRequest)
