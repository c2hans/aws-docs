---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityTemplateAttestationPolicy.html
---

# GetWorkloadIdentityTemplateAttestationPolicy

Retrieves a workload identity template's attestation policy.

 `NoSuchEntityException` covers both a template that does not exist and a template that holds no policy.

## Request Parameters
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** WorkloadIdentityTemplateArn **
The Amazon Resource Name (ARN) of the template whose policy is retrieved.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Response Elements
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_ResponseElements"></a>

The following elements are returned by the service.

 ** AttestationPolicy **
The template's attestation policy. A success always carries a policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 131072.
Pattern: `[\u0009\u000A\u000D\u0020-\u00FF]+`

 ** WorkloadIdentityTemplateArn **
The Amazon Resource Name (ARN) of the template, echoed from the request.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.

## Errors
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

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
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_Examples"></a>

### Example
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_Example_1"></a>

The following example is formatted with line breaks for legibility.

#### Sample Request
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=GetWorkloadIdentityTemplateAttestationPolicy
&WorkloadIdentityTemplateArn=arn:aws:iam::111122223333:workload-identity-template/PaymentsFleet
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_Example_1_Response"></a>

```xml
<GetWorkloadIdentityTemplateAttestationPolicyResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <GetWorkloadIdentityTemplateAttestationPolicyResult>
    <WorkloadIdentityTemplateArn>arn:aws:iam::111122223333:workload-identity-template/PaymentsFleet</WorkloadIdentityTemplateArn>
    <AttestationPolicy>
      {"Version":"2012-10-17","Statement":[{"Effect":"Allow",
      "Principal":{"Service":["eks.amazonaws.com"]},
      "Action":["sts:IssueWorkloadIdentityContext"]}]}
    </AttestationPolicy>
  </GetWorkloadIdentityTemplateAttestationPolicyResult>
  <ResponseMetadata>
    <RequestId>20f7279f-99ee-11e1-a4c3-27EXAMPLE804</RequestId>
  </ResponseMetadata>
</GetWorkloadIdentityTemplateAttestationPolicyResponse>
```

## See Also
<a name="API_GetWorkloadIdentityTemplateAttestationPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/GetWorkloadIdentityTemplateAttestationPolicy)
