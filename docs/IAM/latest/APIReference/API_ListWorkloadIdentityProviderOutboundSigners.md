---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviderOutboundSigners.html
---

# ListWorkloadIdentityProviderOutboundSigners

Lists every outbound signer of a workload identity provider: X.509 and JWT, in every status, including retired (`INACTIVE`) entries.

For an organization-scoped provider, any account in the organization can call this operation.

 [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html) also returns the provider's signers, but at most ten per credential format and without retired entries. Use this operation to see every entry, for example to find retired entries to delete.
+  **One flat list** – `SignerType` on each entry tells you its format and which member of `Configuration` is set.
+  **Consistent order, not chronological** – Signers are returned in the same order on every call, but that order is not by signing time, so a signer recorded later can appear before one recorded earlier. Sort on `StartSigningTime` if you need time order.
+  **Consistent paging** – Signers created or deleted between calls do not shift the page boundary, so each entry appears at most once.
+  **Markers are tied to the request** – A marker only works with the same provider ARN, spelled exactly as in the request that returned it.

A provider with no signers returns an empty list with `IsTruncated` set to `false`. You can paginate the results using the `MaxItems` and `Marker` parameters. If `IsTruncated` is `true`, pass the returned `Marker` in the next request to retrieve the next page, and repeat until `IsTruncated` is `false`.

## Request Parameters
<a name="API_ListWorkloadIdentityProviderOutboundSigners_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Marker **
Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.
Pass the value unmodified. A marker only works with the same provider ARN, spelled exactly as in the request that returned it.
Type: String
Length Constraints: Minimum length of 1.
Pattern: `[\u0020-\u00FF]+`
Required: No

 ** MaxItems **
Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the `IsTruncated` response element is `true`.
If you do not include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** WorkloadIdentityProviderArn **
The Amazon Resource Name (ARN) of the workload identity provider.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Response Elements
<a name="API_ListWorkloadIdentityProviderOutboundSigners_ResponseElements"></a>

The following elements are returned by the service.

 ** IsTruncated **
A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results.
Type: Boolean

 ** Marker **
When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request.
Type: String

 **OutboundSigners.member.N**
The outbound signers on this page. The list is empty when the provider has no signers.
Type: Array of [WorkloadIdentityOutboundSignerSummary](API_WorkloadIdentityOutboundSignerSummary.md) objects
Array Members: Maximum number of 1000 items.

## Errors
<a name="API_ListWorkloadIdentityProviderOutboundSigners_Errors"></a>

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
<a name="API_ListWorkloadIdentityProviderOutboundSigners_Examples"></a>

### Example – List the outbound signers of a provider
<a name="API_ListWorkloadIdentityProviderOutboundSigners_Example_1"></a>

This example lists the signers two at a time. The first page holds a retired X.509 signer and the provider's JWT signer.

#### Sample Request
<a name="API_ListWorkloadIdentityProviderOutboundSigners_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=ListWorkloadIdentityProviderOutboundSigners
&WorkloadIdentityProviderArn=arn%3Aaws%3Aiam%3A%3A111122223333%3Aworkload-identity-provider%2FPaymentsProd
&MaxItems=2
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_ListWorkloadIdentityProviderOutboundSigners_Example_1_Response"></a>

```xml
<ListWorkloadIdentityProviderOutboundSignersResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ListWorkloadIdentityProviderOutboundSignersResult>
    <OutboundSigners>
      <member>
        <SignerType>X509</SignerType>
        <Configuration>
          <X509>
            <CertificateAuthorityId>a1b2c3d4-5678-90ab-cdef-EXAMPLE11111</CertificateAuthorityId>
            <AccountId>111122223333</AccountId>
          </X509>
        </Configuration>
        <Status>INACTIVE</Status>
        <StartSigningTime>2026-06-01T00:00:00Z</StartSigningTime>
        <EndSigningTime>2026-09-01T00:00:00Z</EndSigningTime>
        <DiscoveryExpirationTime>2026-09-01T12:00:00Z</DiscoveryExpirationTime>
      </member>
      <member>
        <SignerType>JWT</SignerType>
        <Configuration>
          <Jwt>
            <KeyAlgorithm>ECC_NIST_P384</KeyAlgorithm>
          </Jwt>
        </Configuration>
        <SigningAlgorithm>ES384</SigningAlgorithm>
        <StartSigningTime>2026-06-01T00:00:00Z</StartSigningTime>
      </member>
    </OutboundSigners>
    <IsTruncated>true</IsTruncated>
    <Marker>AAEAAZlhEXAMPLEMARKERQx8=</Marker>
  </ListWorkloadIdentityProviderOutboundSignersResult>
  <ResponseMetadata>
    <RequestId>7a62c49f-347e-4fc4-9331-6e8eEXAMPLE</RequestId>
  </ResponseMetadata>
</ListWorkloadIdentityProviderOutboundSignersResponse>
```

## See Also
<a name="API_ListWorkloadIdentityProviderOutboundSigners_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/ListWorkloadIdentityProviderOutboundSigners)
