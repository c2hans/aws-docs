---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeleteTypePolicy.html
---

# DeleteTypePolicy

Deletes the type policy for a private resource type. The type must be in your current account and Region. After you delete the policy, other accounts can't use the type. Only the management account can call this action. The account must belong to an organization in AWS Organizations.

Deleting a type policy doesn't deregister or change the type. The type stays registered in your account. The type might have no type policy. In that case, the call still succeeds and changes nothing.

Before you delete a type policy, check your member accounts. They might have stacks that use this type. After you delete the policy, those accounts can't use the type. Stack operations that rely on it might fail.

CloudFormation records `DeleteTypePolicy` calls as events in AWS CloudTrail. These events appear in the management account. We recommend that you watch them.

For more about sharing resource types, see [PutTypePolicy](API_PutTypePolicy.md).

## Request Parameters
<a name="API_DeleteTypePolicy_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Type **
The kind of extension. The only supported value is `RESOURCE`.
Type: String
Valid Values: `RESOURCE | MODULE | HOOK`
Required: Yes

 ** TypeName **
The name of the private resource type whose type policy you want to delete, for example `MyOrg::Storage::Bucket`.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 204.
Pattern: `[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}`
Required: Yes

## Errors
<a name="API_DeleteTypePolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** CFNRegistry **
An error occurred during a CloudFormation registry operation.
 ** Message **
A message with details about the error that occurred.
HTTP Status Code: 400

 ** TypeNotFound **
The specified extension doesn't exist in the CloudFormation registry.
HTTP Status Code: 404

## Examples
<a name="API_DeleteTypePolicy_Examples"></a>

### Deleting a type policy
<a name="API_DeleteTypePolicy_Example_1"></a>

The following example deletes the type policy for the `MyOrg::Storage::Bucket` resource type. After the request succeeds, other accounts in the organization can no longer use the resource type.

#### Sample Request
<a name="API_DeleteTypePolicy_Example_1_Request"></a>

```
https://cloudformation.us-east-1.amazonaws.com/
 ?Action=DeleteTypePolicy
 &Version=2010-05-15
 &Type=RESOURCE
 &TypeName=MyOrg::Storage::Bucket
 &X-Amz-Algorithm=AWS4-HMAC-SHA256
 &X-Amz-Credential=[Access key ID and scope]
 &X-Amz-Date=20261015T181601Z
 &X-Amz-SignedHeaders=content-type;host
 &X-Amz-Signature=[Signature]
```

#### Sample Response
<a name="API_DeleteTypePolicy_Example_1_Response"></a>

```
<DeleteTypePolicyResponse xmlns="http://cloudformation.amazonaws.com/doc/2010-05-15/">
  <DeleteTypePolicyResult/>
  <ResponseMetadata>
    <RequestId>5ccc7dcd-744c-11e5-be70-1b08cexample</RequestId>
  </ResponseMetadata>
</DeleteTypePolicyResponse>
```

## See Also
<a name="API_DeleteTypePolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudformation-2010-05-15/DeleteTypePolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudformation-2010-05-15/DeleteTypePolicy)
