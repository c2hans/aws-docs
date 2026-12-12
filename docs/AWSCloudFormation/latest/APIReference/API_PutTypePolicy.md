---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_PutTypePolicy.html
---

# PutTypePolicy

Creates or replaces the type policy for a private resource type. The type must be in your current account and Region. A type policy shares the type with other accounts. Those accounts are in your organization in AWS Organizations. Allowed accounts can use the type in their templates. They refer to it by its type name. They don't need to register or activate it.

You must call this action as the organization's management account. That account must own the type. To register the type, use [RegisterType](API_RegisterType.md). You can share only private resource types (`RESOURCE`). You can't share modules or Hooks. You can't share a type with accounts outside the organization. A type policy works only in the Region where you create it.

Each type has no more than one type policy. If a policy already exists, `PutTypePolicy` replaces it.

A type policy uses the IAM JSON policy format. It can have 1 to 25 statements. The document can be up to 8,192 characters. A type policy must meet the following requirements:
+  `Version` must be `2012-10-17`.
+  `Effect` must be `Allow` or `Deny`. An explicit `Deny` beats any `Allow`.
+  `Action` must be exactly `cloudformation:DescribeType`.
+  `Resource` must be the unversioned ARN of the type. Use the ARN in the management account and current Region. For example: `arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket`. Don't add a version ID. Don't add a trailing wildcard such as `/*`.
+  `Principal` must be `"*"` or an `AWS` principal. An `AWS` principal lists 1 to 50 account IDs or account root ARNs. A `"*"` principal must also include a `Condition`. The condition must use `aws:PrincipalOrgID` or `aws:PrincipalOrgPaths`.
+  `Condition` supports only a few operators and keys. Use `StringEquals` with `aws:PrincipalOrgID`. Or use `ForAnyValue:StringEquals` or `ForAnyValue:StringLike` with `aws:PrincipalOrgPaths`. Condition values must stay in your own organization. `ForAnyValue:StringEquals` matches an account's full path. To cover an organizational unit (OU), use `ForAnyValue:StringLike`. This also covers its child OUs. Use a path that ends in `/*`.
+  `NotAction`, `NotResource`, and `NotPrincipal` aren't supported. `Sid` values must be alphanumeric.

A shared type has these security notes:
+  **Credentials in member accounts** – The type's execution role isn't shared. The management account set that role. It did so when it registered the type. In a member account, the type's handlers need AWS credentials. They get them from the stack operation's `RoleARN` parameter. The caller sets this service role. Without a `RoleARN`, the handlers get no credentials. CloudFormation doesn't pass the caller's credentials to them. The shared type might call AWS services. Then the member account must set a `RoleARN`. That role must grant the permissions the type needs.
+  **Handler logs** – The management account can set a logging configuration (`LoggingConfig`). It sets this when it registers the type. If it does, CloudFormation sends handler logs to the management account's log group. These logs come from stack operations in member accounts. They can include resource property values. They can also include error messages.
+  **Name precedence** – Templates refer to types by name. A member account might have its own private type with the same name. A public or AWS type might also share the name. In either case, CloudFormation uses that type instead of the shared type. To prevent this, deny `cloudformation:RegisterType` for those accounts. Use IAM policies or service control policies (SCPs).
+  **Monitoring** – CloudFormation records `PutTypePolicy` and `DeleteTypePolicy` calls as events in AWS CloudTrail. These events appear in the management account. Watch them. They track which accounts can use your types.

To view a type policy, use [GetTypePolicy](API_GetTypePolicy.md). To stop sharing a type, use [DeleteTypePolicy](API_DeleteTypePolicy.md).

Type policies aren't supported in the AWS GovCloud (US) Regions or the .

## Request Parameters
<a name="API_PutTypePolicy_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** PolicyDocument **
The type policy document, in JSON format, that specifies which accounts in your organization can use the resource type. The document can be up to 8,192 characters.
Each statement's `Resource` must be exactly the unversioned ARN of the resource type, for example `arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket`, with no version ID and no trailing wildcard. For the full list of policy requirements, see [PutTypePolicy](API_PutTypePolicy.md).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

 ** Type **
The kind of extension. The only supported value is `RESOURCE`.
Type: String
Valid Values: `RESOURCE | MODULE | HOOK`
Required: Yes

 ** TypeName **
The name of the private resource type to share, for example `MyOrg::Storage::Bucket`. The resource type must be registered in the management account in the current Region and must not be deprecated.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 204.
Pattern: `[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}`
Required: Yes

## Errors
<a name="API_PutTypePolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** CFNRegistry **
An error occurred during a CloudFormation registry operation.
 ** Message **
A message with details about the error that occurred.
HTTP Status Code: 400

 ** TypeNotFound **
The specified extension doesn't exist in the CloudFormation registry.
HTTP Status Code: 404

 ** Validation **
The request isn't valid. For example, the type policy document doesn't meet the requirements for [PutTypePolicy](API_PutTypePolicy.md).
HTTP Status Code: 400

## Examples
<a name="API_PutTypePolicy_Examples"></a>

### Sharing a resource type with an organization
<a name="API_PutTypePolicy_Example_1"></a>

The following example shares the `MyOrg::Storage::Bucket` resource type with every account in the organization `o-exampleorgid`, except accounts in the OU `ou-ab12-11111111` and its child OUs. The request passes the following type policy, URL-encoded, in the `PolicyDocument` parameter.

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowOrganization",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "cloudformation:DescribeType",
      "Resource": "arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket",
      "Condition": {
        "StringEquals": { "aws:PrincipalOrgID": "o-exampleorgid" }
      }
    },
    {
      "Sid": "DenySandboxOU",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "cloudformation:DescribeType",
      "Resource": "arn:aws:cloudformation:us-east-1:123456789012:type/resource/MyOrg-Storage-Bucket",
      "Condition": {
        "ForAnyValue:StringLike": { "aws:PrincipalOrgPaths": "o-exampleorgid/r-ab12/ou-ab12-11111111/*" }
      }
    }
  ]
}
```

#### Sample Request
<a name="API_PutTypePolicy_Example_1_Request"></a>

```
https://cloudformation.us-east-1.amazonaws.com/
 ?Action=PutTypePolicy
 &Version=2010-05-15
 &Type=RESOURCE
 &TypeName=MyOrg::Storage::Bucket
 &PolicyDocument=[Type policy document]
 &X-Amz-Algorithm=AWS4-HMAC-SHA256
 &X-Amz-Credential=[Access key ID and scope]
 &X-Amz-Date=20261015T181601Z
 &X-Amz-SignedHeaders=content-type;host
 &X-Amz-Signature=[Signature]
```

#### Sample Response
<a name="API_PutTypePolicy_Example_1_Response"></a>

```
<PutTypePolicyResponse xmlns="http://cloudformation.amazonaws.com/doc/2010-05-15/">
  <PutTypePolicyResult/>
  <ResponseMetadata>
    <RequestId>5ccc7dcd-744c-11e5-be70-1b08cexample</RequestId>
  </ResponseMetadata>
</PutTypePolicyResponse>
```

## See Also
<a name="API_PutTypePolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudformation-2010-05-15/PutTypePolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudformation-2010-05-15/PutTypePolicy)
