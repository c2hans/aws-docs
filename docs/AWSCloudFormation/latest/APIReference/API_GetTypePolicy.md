---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetTypePolicy.html
---

# GetTypePolicy

Returns the type policy for a private resource type. The type must be in your current account and Region. A type policy says which accounts can use the type. Those accounts are in your organization. Only the management account can call this action. The account must belong to an organization in AWS Organizations.

The type might have no type policy yet. In that case, this action returns a `TypePolicyNotFoundException` error.

For more about sharing resource types, see [PutTypePolicy](API_PutTypePolicy.md).

## Request Parameters
<a name="API_GetTypePolicy_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Type **
The kind of extension. The only supported value is `RESOURCE`.
Type: String
Valid Values: `RESOURCE | MODULE | HOOK`
Required: Yes

 ** TypeName **
The name of the private resource type whose type policy you want to return, for example `MyOrg::Storage::Bucket`.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 204.
Pattern: `[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}`
Required: Yes

## Response Elements
<a name="API_GetTypePolicy_ResponseElements"></a>

The following elements are returned by the service.

 ** OrganizationId **
The ID of the organization in AWS Organizations that the type policy applies to.
Type: String
Length Constraints: Minimum length of 12. Maximum length of 34.
Pattern: `o-[a-z0-9]{10,32}`

 ** OwnerAccountId **
The ID of the AWS account that owns the resource type and the type policy. This is the management account of the organization.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 12.

 ** PolicyDocument **
The type policy document, in JSON format. CloudFormation returns the policy in a normalized form, so key order and whitespace might differ from the document that you specified in [PutTypePolicy](API_PutTypePolicy.md).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.

 ** UpdatedAt **
The date and time when the type policy was created or last updated.
Type: Timestamp

## Errors
<a name="API_GetTypePolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** CFNRegistry **
An error occurred during a CloudFormation registry operation.
 ** Message **
A message with details about the error that occurred.
HTTP Status Code: 400

 ** TypeNotFound **
The specified extension doesn't exist in the CloudFormation registry.
HTTP Status Code: 404

 ** TypePolicyNotFound **
The specified resource type doesn't have a type policy. To create one, use [PutTypePolicy](API_PutTypePolicy.md).
HTTP Status Code: 404

## Examples
<a name="API_GetTypePolicy_Examples"></a>

### Getting a type policy
<a name="API_GetTypePolicy_Example_1"></a>

The following example returns the type policy for the `MyOrg::Storage::Bucket` resource type.

#### Sample Request
<a name="API_GetTypePolicy_Example_1_Request"></a>

```
https://cloudformation.us-east-1.amazonaws.com/
 ?Action=GetTypePolicy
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
<a name="API_GetTypePolicy_Example_1_Response"></a>

```
<GetTypePolicyResponse xmlns="http://cloudformation.amazonaws.com/doc/2010-05-15/">
  <GetTypePolicyResult>
    <PolicyDocument>[Type policy document]</PolicyDocument>
    <OrganizationId>o-exampleorgid</OrganizationId>
    <OwnerAccountId>123456789012</OwnerAccountId>
    <UpdatedAt>2026-10-15T18:16:01.123Z</UpdatedAt>
  </GetTypePolicyResult>
  <ResponseMetadata>
    <RequestId>5ccc7dcd-744c-11e5-be70-1b08cexample</RequestId>
  </ResponseMetadata>
</GetTypePolicyResponse>
```

## See Also
<a name="API_GetTypePolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudformation-2010-05-15/GetTypePolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudformation-2010-05-15/GetTypePolicy)
