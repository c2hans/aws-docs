---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableWorkloadIdentityProviderOutboundSigner.html
---

# EnableWorkloadIdentityProviderOutboundSigner

Resumes X.509 signing that was stopped with [DisableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html).

For an organization-scoped provider, only the organization's management account or a delegated administrator can call this operation.

In each slot, IAM resumes the entry that stopped signing most recently, even if that entry has already become `INACTIVE`. Each resumed entry returns to `IN_TRANSITION` and IAM clears its end and expiration times. The entry starts signing after `SigningDelayInHours`, so its trust material reaches verifiers again first. Other entries keep retiring on their own schedule.

Two rules govern which entries IAM can resume. IAM never resumes an entry that a cancelled rotation stopped before it ever signed, and it does resume an entry that you disabled during its `IN_TRANSITION` period.

**Important**
IAM does not recheck the certificate authority when it resumes a signer. Confirm that the certificate authority is still active in AWS Private CA before you enable the signer. Otherwise, credentials issued after signing resumes fail.

## Request Parameters
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** SignerType **
The credential format to resume. The value must be `X509`. IAM rejects `JWT`, because IAM manages the outbound signers for JWT credentials, and you cannot disable, enable or delete them.
Type: String
Valid Values: `X509 | JWT`
Required: Yes

 ** SigningDelayInHours **
The number of hours before each resumed signer starts signing.
Default: 1.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 48.
Required: No

 ** WorkloadIdentityProviderArn **
The Amazon Resource Name (ARN) of the workload identity provider.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Errors
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_Errors"></a>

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
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_Examples"></a>

### Example – Resume X.509 signing for a provider
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_Example_1"></a>

Signing resumes one hour after the call.

#### Sample Request
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=EnableWorkloadIdentityProviderOutboundSigner
&WorkloadIdentityProviderArn=arn%3Aaws%3Aiam%3A%3A111122223333%3Aworkload-identity-provider%2FPaymentsProd
&SignerType=X509
&SigningDelayInHours=1
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_Example_1_Response"></a>

```xml
<EnableWorkloadIdentityProviderOutboundSignerResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ResponseMetadata>
    <RequestId>7a62c49f-347e-4fc4-9331-6e8eEXAMPLE</RequestId>
  </ResponseMetadata>
</EnableWorkloadIdentityProviderOutboundSignerResponse>
```

## See Also
<a name="API_EnableWorkloadIdentityProviderOutboundSigner_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/EnableWorkloadIdentityProviderOutboundSigner)
