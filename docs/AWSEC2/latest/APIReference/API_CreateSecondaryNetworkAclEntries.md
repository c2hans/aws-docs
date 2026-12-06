---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateSecondaryNetworkAclEntries.html
---

# CreateSecondaryNetworkAclEntries

Creates one or more entries in a secondary network ACL.

Each secondary network ACL has a set of numbered ingress entries and a separate set of numbered egress entries. When determining whether a packet is allowed in or out of a secondary subnet that is associated with the secondary network ACL, we process the entries in ascending order by rule number. Each entry must have a unique combination of direction and rule number in the secondary network ACL.

## Request Parameters
<a name="API_CreateSecondaryNetworkAclEntries_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Entry.N**
The entries to create.
Type: Array of [SecondaryNetworkAclEntryRequest](API_SecondaryNetworkAclEntryRequest.md) objects
Required: Yes

 **SecondaryNetworkAclId**
The ID of the secondary network ACL.
Type: String
Required: Yes

## Response Elements
<a name="API_CreateSecondaryNetworkAclEntries_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **secondaryNetworkAclEntrySet**
Information about the entries that were created.
Type: Array of [SecondaryNetworkAclEntry](API_SecondaryNetworkAclEntry.md) objects

## Errors
<a name="API_CreateSecondaryNetworkAclEntries_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateSecondaryNetworkAclEntries_Examples"></a>

### Example – Create inbound entries in a secondary network ACL
<a name="API_CreateSecondaryNetworkAclEntries_Example_1"></a>

This example creates two inbound entries: one that allows HTTPS from anywhere, and one that allows BGP (TCP port 179) from the secondary subnet.

#### Sample Request
<a name="API_CreateSecondaryNetworkAclEntries_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateSecondaryNetworkAclEntries
   &SecondaryNetworkAclId=snacl-1234567890abcdef0
   &Entry.1.RuleNumber=100
   &Entry.1.Direction=ingress
   &Entry.1.Action=allow
   &Entry.1.Protocol=6
   &Entry.1.PortRange.From=443
   &Entry.1.PortRange.To=443
   &Entry.1.Ipv4CidrBlock=0.0.0.0/0
   &Entry.2.RuleNumber=110
   &Entry.2.Direction=ingress
   &Entry.2.Action=allow
   &Entry.2.Protocol=6
   &Entry.2.PortRange.From=179
   &Entry.2.PortRange.To=179
   &Entry.2.Ipv4CidrBlock=10.0.0.0/24
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateSecondaryNetworkAclEntries_Example_1_Response"></a>

```xml
<CreateSecondaryNetworkAclEntriesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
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
</CreateSecondaryNetworkAclEntriesResponse>
```

## See Also
<a name="API_CreateSecondaryNetworkAclEntries_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateSecondaryNetworkAclEntries)
