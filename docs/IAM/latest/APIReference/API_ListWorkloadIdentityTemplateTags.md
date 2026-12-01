---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplateTags.html
---

# ListWorkloadIdentityTemplateTags

Lists the tags that are attached to the specified workload identity template. If no tags are attached to the specified resource, the response contains an empty list. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *IAM User Guide*.

You can paginate the results using the `MaxItems` and `Marker` parameters. If `IsTruncated` is `true`, pass the returned `Marker` in the next request to retrieve the next page.

## Request Parameters
<a name="API_ListWorkloadIdentityTemplateTags_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Marker **
Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the `Marker` element in the response that you received to indicate where the next call should start.
Omit it on the first call.
Type: String
Length Constraints: Minimum length of 1.
Pattern: `[\u0020-\u00FF]+`
Required: No

 ** MaxItems **
Use this only when paginating results to indicate the maximum number of tags you want in the response. If additional tags exist beyond the maximum you specify, the `IsTruncated` response element is `true`.
There is no default value, so a request that omits this parameter leaves the page size to the service. IAM might return fewer results even when there are more results available. In that case, the `IsTruncated` response element returns `true`, and `Marker` contains a value to include in the subsequent call that tells the service where to continue from.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** WorkloadIdentityTemplateArn **
The Amazon Resource Name (ARN) of the workload identity template for which you want to see the list of tags.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

## Response Elements
<a name="API_ListWorkloadIdentityTemplateTags_ResponseElements"></a>

The following elements are returned by the service.

 ** IsTruncated **
A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the `Marker` request parameter to retrieve more items. Note that IAM might return fewer than the `MaxItems` number of results even when there are more results available. We recommend that you check `IsTruncated` after every call to ensure that you receive all your results.
Type: Boolean

 ** Marker **
When `IsTruncated` is `true`, this element is present and contains the value to use for the `Marker` parameter in a subsequent pagination request.
Type: String

 **Tags.member.N**
The tags that are currently attached to the workload identity template. Each tag consists of a key name and an associated value. The list is empty when the template carries no tags.
Type: Array of [Tag](API_Tag.md) objects
Array Members: Maximum number of 50 items.

## Errors
<a name="API_ListWorkloadIdentityTemplateTags_Errors"></a>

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
<a name="API_ListWorkloadIdentityTemplateTags_Examples"></a>

### Example
<a name="API_ListWorkloadIdentityTemplateTags_Example_1"></a>

This example illustrates one usage of ListWorkloadIdentityTemplateTags.

#### Sample Request
<a name="API_ListWorkloadIdentityTemplateTags_Example_1_Request"></a>

```
https://iam.amazonaws.com/?Action=ListWorkloadIdentityTemplateTags
&WorkloadIdentityTemplateArn=arn:aws:iam::111122223333:workload-identity-template/PaymentsFleet
&Version=2010-05-08
&AUTHPARAMS
```

#### Sample Response
<a name="API_ListWorkloadIdentityTemplateTags_Example_1_Response"></a>

```xml
<ListWorkloadIdentityTemplateTagsResponse xmlns="https://iam.amazonaws.com/doc/2010-05-08/">
  <ListWorkloadIdentityTemplateTagsResult>
    <IsTruncated>false</IsTruncated>
    <Tags>
      <member>
        <Key>Dept</Key>
        <Value>Accounting</Value>
      </member>
    </Tags>
  </ListWorkloadIdentityTemplateTagsResult>
  <ResponseMetadata>
    <RequestId>913e3f37-99ed-11e1-a4c3-270EXAMPLE04</RequestId>
  </ResponseMetadata>
</ListWorkloadIdentityTemplateTagsResponse>
```

## See Also
<a name="API_ListWorkloadIdentityTemplateTags_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/ListWorkloadIdentityTemplateTags)
