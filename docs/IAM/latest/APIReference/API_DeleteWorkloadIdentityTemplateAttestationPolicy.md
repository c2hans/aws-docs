---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplateAttestationPolicy.html
---

# DeleteWorkloadIdentityTemplateAttestationPolicy

Removes a workload identity template's attestation policy and leaves the template itself in place. The template admits nothing until a policy is set again.

A template that holds no policy returns `NoSuchEntityException` rather than success.

## Request Parameters
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** WorkloadIdentityTemplateArn **
The Amazon Resource Name (ARN) of the template whose policy is removed.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Errors
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** ConcurrentModification **
The request was rejected because multiple requests to change this object were submitted simultaneously. Wait a few minutes and submit your request again.
HTTP Status Code: 409

 ** InvalidInput **
The request was rejected because an invalid or out-of-range value was supplied for an input parameter.
HTTP Status Code: 400

 ** NoSuchEntity **
The request was rejected because it referenced a resource entity that does not exist. The error message describes the resource.
HTTP Status Code: 404

 ** ServiceFailure **
The request processing has failed because of an unknown error, exception or failure.
HTTP Status Code: 500

## Examples
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_Examples"></a>

### Example
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_Example_1"></a>

This example illustrates one usage of DeleteWorkloadIdentityTemplateAttestationPolicy.

#### Sample Request
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=DeleteWorkloadIdentityTemplateAttestationPolicy
&WorkloadIdentityTemplateArn=arn:aws:iam::111122223333:workload-identity-template/PaymentsFleet
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_Example_1_Response"></a>

```xml
<DeleteWorkloadIdentityTemplateAttestationPolicyResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ResponseMetadata>
    <RequestId>913e3f37-99ed-11e1-a4c3-270EXAMPLE04</RequestId>
  </ResponseMetadata>
</DeleteWorkloadIdentityTemplateAttestationPolicyResponse>
```

## See Also
<a name="API_DeleteWorkloadIdentityTemplateAttestationPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/DeleteWorkloadIdentityTemplateAttestationPolicy)
