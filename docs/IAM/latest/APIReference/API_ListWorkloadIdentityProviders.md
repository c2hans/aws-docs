---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviders.html
---

# ListWorkloadIdentityProviders

Lists the workload identity providers in one collection. If there are none, the operation returns an empty list.

 `ResourceScope` selects the collection and defaults to `ACCOUNT`, matching the create default, so you list an organization's providers by passing `ORGANIZATION`.

You can paginate the results using the `MaxItems` and `Marker` parameters.

## Request Parameters
<a name="API_ListWorkloadIdentityProviders_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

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
The collection to list. `ACCOUNT` lists the providers in your account and `ORGANIZATION` lists the providers in your organization. If you do not include this parameter, it defaults to `ACCOUNT`.
Type: String
Valid Values: `ACCOUNT | ORGANIZATION`
Required: No

## Response Elements
<a name="API_ListWorkloadIdentityProviders_ResponseElements"></a>

The following elements are returned by the service.

 ** IsTruncated **
A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results.
Type: Boolean

 ** Marker **
When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request.
Type: String

 **WorkloadIdentityProviders.member.N**
A list of providers. The list is empty when the collection holds no provider.
Type: Array of [WorkloadIdentityProviderListEntry](API_WorkloadIdentityProviderListEntry.md) objects
Array Members: Maximum number of 1000 items.

## Errors
<a name="API_ListWorkloadIdentityProviders_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InvalidInput **
The request was rejected because an invalid or out-of-range value was supplied for an input parameter.
HTTP Status Code: 400

 ** ServiceFailure **
The request processing has failed because of an unknown error, exception or failure.
HTTP Status Code: 500

## Examples
<a name="API_ListWorkloadIdentityProviders_Examples"></a>

### Example
<a name="API_ListWorkloadIdentityProviders_Example_1"></a>

This example illustrates one usage of ListWorkloadIdentityProviders.

#### Sample Request
<a name="API_ListWorkloadIdentityProviders_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=ListWorkloadIdentityProviders
&ResourceScope=ACCOUNT
&MaxItems=100
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_ListWorkloadIdentityProviders_Example_1_Response"></a>

```xml
<ListWorkloadIdentityProvidersResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ListWorkloadIdentityProvidersResult>
    <IsTruncated>false</IsTruncated>
    <WorkloadIdentityProviders>
      <member>
        <Arn>arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd</Arn>
        <ProviderName>PaymentsProd</ProviderName>
        <ProviderId>AWPAI3LGJ4EXAMPLE</ProviderId>
        <ResourceScope>ACCOUNT</ResourceScope>
        <Scheme>SPIFFE</Scheme>
        <Description>Payments fleet provider</Description>
        <WorkloadIdentityDomain>example.org</WorkloadIdentityDomain>
        <CreateDate>2012-05-09T15:45:35Z</CreateDate>
      </member>
      <member>
        <Arn>arn:aws:iam::111122223333:workload-identity-provider/PaymentsStaging</Arn>
        <ProviderName>PaymentsStaging</ProviderName>
        <ProviderId>AWPAC2ICXG32EXAMPLEWK</ProviderId>
        <ResourceScope>ACCOUNT</ResourceScope>
        <Scheme>NONE</Scheme>
        <CreateDate>2012-05-09T15:45:45Z</CreateDate>
      </member>
    </WorkloadIdentityProviders>
  </ListWorkloadIdentityProvidersResult>
  <ResponseMetadata>
    <RequestId>20f7279f-99ee-11e1-a4c3-27EXAMPLE804</RequestId>
  </ResponseMetadata>
</ListWorkloadIdentityProvidersResponse>
```

## See Also
<a name="API_ListWorkloadIdentityProviders_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/ListWorkloadIdentityProviders)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/ListWorkloadIdentityProviders)
