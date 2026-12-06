---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteSecondaryNetworkAclEntries.html
---

# DeleteSecondaryNetworkAclEntries

Deletes one or more entries from a secondary network ACL.

You identify each entry by its direction and rule number.

## Request Parameters
<a name="API_DeleteSecondaryNetworkAclEntries_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Entry.N**
The entries to delete. Each entry must exist in the secondary network ACL.
Type: Array of [SecondaryNetworkAclEntryKeyRequest](API_SecondaryNetworkAclEntryKeyRequest.md) objects
Required: No

 **SecondaryNetworkAclId**
The ID of the secondary network ACL.
Type: String
Required: Yes

## Response Elements
<a name="API_DeleteSecondaryNetworkAclEntries_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **secondaryNetworkAclEntrySet**
Information about the entries that were deleted.
Type: Array of [SecondaryNetworkAclEntry](API_SecondaryNetworkAclEntry.md) objects

## Errors
<a name="API_DeleteSecondaryNetworkAclEntries_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DeleteSecondaryNetworkAclEntries_Examples"></a>

### Example – Delete an inbound entry from a secondary network ACL
<a name="API_DeleteSecondaryNetworkAclEntries_Example_1"></a>

This example deletes an inbound entry from a secondary network ACL.

#### Sample Request
<a name="API_DeleteSecondaryNetworkAclEntries_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DeleteSecondaryNetworkAclEntries
   &SecondaryNetworkAclId=snacl-1234567890abcdef0
   &Entry.1.Direction=ingress
   &Entry.1.RuleNumber=100
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DeleteSecondaryNetworkAclEntries_Example_1_Response"></a>

```xml
<DeleteSecondaryNetworkAclEntriesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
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
   </secondaryNetworkAclEntrySet>
</DeleteSecondaryNetworkAclEntriesResponse>
```

## See Also
<a name="API_DeleteSecondaryNetworkAclEntries_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DeleteSecondaryNetworkAclEntries)
