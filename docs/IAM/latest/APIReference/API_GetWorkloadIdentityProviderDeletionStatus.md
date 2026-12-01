---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProviderDeletionStatus.html
---

# GetWorkloadIdentityProviderDeletionStatus

Reads the status of the deletion whose identifier [DeleteWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html) returned. Only the account that sent the delete can read it, and only until the identifier expires.

## Request Parameters
<a name="API_GetWorkloadIdentityProviderDeletionStatus_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** DeletionTaskId **
The identifier of the deletion to read, which is the value returned by [DeleteWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProvider.html).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1000.
Required: Yes

## Response Elements
<a name="API_GetWorkloadIdentityProviderDeletionStatus_ResponseElements"></a>

The following elements are returned by the service.

 ** Status **
The state of the deletion. `SUCCEEDED` means the deletion completed.
Type: String
Valid Values: `SUCCEEDED | IN_PROGRESS | FAILED | NOT_STARTED`

 ** WorkloadIdentityProviderArn **
The Amazon Resource Name (ARN) of the provider the deletion applied to.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.

## Errors
<a name="API_GetWorkloadIdentityProviderDeletionStatus_Errors"></a>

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
<a name="API_GetWorkloadIdentityProviderDeletionStatus_Examples"></a>

### Example
<a name="API_GetWorkloadIdentityProviderDeletionStatus_Example_1"></a>

This example illustrates one usage of GetWorkloadIdentityProviderDeletionStatus.

#### Sample Request
<a name="API_GetWorkloadIdentityProviderDeletionStatus_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=GetWorkloadIdentityProviderDeletionStatus
&DeletionTaskId=v1.AQICAHiEXAMPLEOpaqueTokenEXAMPLE
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_GetWorkloadIdentityProviderDeletionStatus_Example_1_Response"></a>

```xml
<GetWorkloadIdentityProviderDeletionStatusResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <GetWorkloadIdentityProviderDeletionStatusResult>
    <WorkloadIdentityProviderArn>arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd</WorkloadIdentityProviderArn>
    <Status>SUCCEEDED</Status>
  </GetWorkloadIdentityProviderDeletionStatusResult>
  <ResponseMetadata>
    <RequestId>7a62c49f-347e-4fc4-9331-6e8eEXAMPLE</RequestId>
  </ResponseMetadata>
</GetWorkloadIdentityProviderDeletionStatusResponse>
```

## See Also
<a name="API_GetWorkloadIdentityProviderDeletionStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/GetWorkloadIdentityProviderDeletionStatus)
