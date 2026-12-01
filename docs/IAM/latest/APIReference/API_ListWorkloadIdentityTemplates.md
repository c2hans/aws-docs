---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplates.html
---

# ListWorkloadIdentityTemplates

Lists the workload identity templates under a workload identity provider. If there are none, the operation returns an empty list.

You can paginate the results using the `MaxItems` and `Marker` parameters.

## Request Parameters
<a name="API_ListWorkloadIdentityTemplates_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Filter **
A filter expression that narrows the page to templates whose attestation policy admits a given service principal.
The only supported attribute is `service_principal` and the only supported filter type is `=`, so an expression reads `service_principal = "eks.amazonaws.com"`. The value is the service principal as it is written in a policy, for example `eks.amazonaws.com`. Whitespace around `=` is optional. If you omit the filter, the list is not filtered. A filter that is present but blank is rejected. A value that IAM does not recognize as a service principal returns `InvalidInputException` rather than an empty page.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** Marker **
Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.
Type: String
Length Constraints: Minimum length of 1.
Pattern: `[\u0020-\u00FF]+`
Required: No

 ** MaxItems **
Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** ResourceScope **
The scope to list templates at.
Type: String
Valid Values: `ACCOUNT | ORGANIZATION`
Required: No

 ** WorkloadIdentityProviderArn **
The Amazon Resource Name (ARN) of the workload identity provider whose templates are listed.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Response Elements
<a name="API_ListWorkloadIdentityTemplates_ResponseElements"></a>

The following elements are returned by the service.

 ** IsTruncated **
A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results.
Type: Boolean

 ** Marker **
When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request.
Type: String

 **WorkloadIdentityTemplates.member.N**
A list of templates. The list is empty when nothing matches.
Type: Array of [WorkloadIdentityTemplateSummary](API_WorkloadIdentityTemplateSummary.md) objects

## Errors
<a name="API_ListWorkloadIdentityTemplates_Errors"></a>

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
<a name="API_ListWorkloadIdentityTemplates_Examples"></a>

### Example
<a name="API_ListWorkloadIdentityTemplates_Example_1"></a>

This example illustrates one usage of ListWorkloadIdentityTemplates.

#### Sample Request
<a name="API_ListWorkloadIdentityTemplates_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=ListWorkloadIdentityTemplates
&WorkloadIdentityProviderArn=arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd
&ResourceScope=ACCOUNT
&Filter=service_principal%20%3D%20%22eks.amazonaws.com%22
&MaxItems=100
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_ListWorkloadIdentityTemplates_Example_1_Response"></a>

```xml
<ListWorkloadIdentityTemplatesResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ListWorkloadIdentityTemplatesResult>
    <IsTruncated>false</IsTruncated>
    <WorkloadIdentityTemplates>
      <member>
        <Name>PaymentsFleet</Name>
        <Arn>arn:aws:iam::111122223333:workload-identity-template/PaymentsFleet</Arn>
        <WorkloadIdentityProviderArn>arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd</WorkloadIdentityProviderArn>
        <ResourceScope>ACCOUNT</ResourceScope>
        <Description>Payments fleet workloads attested through EKS</Description>
        <PathPrefix>payments</PathPrefix>
        <PathPattern>{aws:WorkloadAttestation/aws/eks/ClusterName}/prod/{aws:WorkloadAttestation/aws/eks/Namespace}</PathPattern>
        <CreateDate>2012-05-09T15:45:35Z</CreateDate>
      </member>
      <member>
        <Name>PaymentsBatchEXAMPLE</Name>
        <Arn>arn:aws:iam::111122223333:workload-identity-template/PaymentsBatchEXAMPLE</Arn>
        <WorkloadIdentityProviderArn>arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd</WorkloadIdentityProviderArn>
        <ResourceScope>ACCOUNT</ResourceScope>
        <PathPattern>{aws:WorkloadAttestation/aws/eks/ClusterName}/batch</PathPattern>
        <CreateDate>2012-05-09T15:45:45Z</CreateDate>
      </member>
    </WorkloadIdentityTemplates>
  </ListWorkloadIdentityTemplatesResult>
  <ResponseMetadata>
    <RequestId>20f7279f-99ee-11e1-a4c3-27EXAMPLE804</RequestId>
  </ResponseMetadata>
</ListWorkloadIdentityTemplatesResponse>
```

## See Also
<a name="API_ListWorkloadIdentityTemplates_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/ListWorkloadIdentityTemplates)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/ListWorkloadIdentityTemplates)
