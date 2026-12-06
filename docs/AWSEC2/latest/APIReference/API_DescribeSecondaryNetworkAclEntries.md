---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecondaryNetworkAclEntries.html
---

# DescribeSecondaryNetworkAclEntries

Describes the entries in your secondary network ACLs.

## Request Parameters
<a name="API_DescribeSecondaryNetworkAclEntries_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `action` – The action for the entry (`allow` \| `deny`).
+  `direction` – The direction of traffic for the entry (`ingress` \| `egress`).
+  `ipv4-cidr-block` – The IPv4 CIDR block of the entry.
+  `ipv6-cidr-block` – The IPv6 CIDR block of the entry.
+  `owner-id` – The ID of the AWS account that owns the secondary network ACL.
+  `port-range.from` – The first port in the port range of the entry.
+  `port-range.to` – The last port in the port range of the entry.
+  `protocol` – The protocol number of the entry.
+  `rule-number` – The rule number of the entry.
+  `secondary-network-acl-id` – The ID of the secondary network ACL.
Type: Array of [Filter](API_Filter.md) objects
Required: No

 **MaxResults**
The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.
Type: Integer
Valid Range: Minimum value of 5. Maximum value of 1000.
Required: No

 **NextToken**
The token for the next page of results.
Type: String
Required: No

## Response Elements
<a name="API_DescribeSecondaryNetworkAclEntries_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **secondaryNetworkAclEntrySet**
Information about the secondary network ACL entries.
Type: Array of [SecondaryNetworkAclEntry](API_SecondaryNetworkAclEntry.md) objects

## Errors
<a name="API_DescribeSecondaryNetworkAclEntries_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeSecondaryNetworkAclEntries_Examples"></a>

### Example – Describe entries in a secondary network ACL
<a name="API_DescribeSecondaryNetworkAclEntries_Example_1"></a>

This example describes the entries in the specified secondary network ACL.

#### Sample Request
<a name="API_DescribeSecondaryNetworkAclEntries_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeSecondaryNetworkAclEntries
   &Filter.1.Name=secondary-network-acl-id
   &Filter.1.Value.1=snacl-1234567890abcdef0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeSecondaryNetworkAclEntries_Example_1_Response"></a>

```xml
<DescribeSecondaryNetworkAclEntriesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <secondaryNetworkAclEntrySet>
      <item>
         <secondaryNetworkAclId>snacl-1234567890abcdef0</secondaryNetworkAclId>
         <ruleNumber>100</ruleNumber>
         <protocol>6</protocol>
         <portRange>
            <from>443</from>
            <to>443</to>
         </portRange>
         <ipv4CidrBlock>0.0.0.0/0</ipv4CidrBlock>
         <direction>ingress</direction>
         <action>allow</action>
         <ownerId>111122223333</ownerId>
      </item>
      <item>
         <secondaryNetworkAclId>snacl-1234567890abcdef0</secondaryNetworkAclId>
         <ruleNumber>110</ruleNumber>
         <protocol>6</protocol>
         <portRange>
            <from>179</from>
            <to>179</to>
         </portRange>
         <ipv4CidrBlock>10.0.0.0/24</ipv4CidrBlock>
         <direction>ingress</direction>
         <action>allow</action>
         <ownerId>111122223333</ownerId>
      </item>
   </secondaryNetworkAclEntrySet>
</DescribeSecondaryNetworkAclEntriesResponse>
```

## See Also
<a name="API_DescribeSecondaryNetworkAclEntries_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeSecondaryNetworkAclEntries)
