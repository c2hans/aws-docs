---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_UpdateCostAllocationTagsStatus.html
---

# UpdateCostAllocationTagsStatus

Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't change the tag status (for example, activating the active tag). If some tag keys in the request don't exist, the operation updates the other tag keys and returns an entry in `Errors` for each missing key.

If none of the tag keys exist, the request fails with a `ValidationException`. Check that the tag keys exist, then try again. If the update would take your account over its quota of active cost allocation tag keys, the request fails with a `ValidationException`. In that case, the request doesn't change the status of any tag key. You can't include the same tag key more than once in a request.

## Request Syntax
<a name="API_UpdateCostAllocationTagsStatus_RequestSyntax"></a>

```
{
   "CostAllocationTagsStatus": [
      {
         "Status": "{{string}}",
         "TagKey": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_UpdateCostAllocationTagsStatus_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CostAllocationTagsStatus](#API_UpdateCostAllocationTagsStatus_RequestSyntax) **   <a name="awscostmanagement-UpdateCostAllocationTagsStatus-request-CostAllocationTagsStatus"></a>
The list of `CostAllocationTagStatusEntry` objects that are used to update cost allocation tags status for this request.
Type: Array of [CostAllocationTagStatusEntry](API_CostAllocationTagStatusEntry.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

## Response Syntax
<a name="API_UpdateCostAllocationTagsStatus_ResponseSyntax"></a>

```
{
   "Errors": [
      {
         "Code": "string",
         "Message": "string",
         "TagKey": "string"
      }
   ]
}
```

## Response Elements
<a name="API_UpdateCostAllocationTagsStatus_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Errors](#API_UpdateCostAllocationTagsStatus_ResponseSyntax) **   <a name="awscostmanagement-UpdateCostAllocationTagsStatus-response-Errors"></a>
A list of `UpdateCostAllocationTagsStatusError` objects with error details about each cost allocation tag that can't be updated. If there's no failure, an empty array returns.
Type: Array of [UpdateCostAllocationTagsStatusError](API_UpdateCostAllocationTagsStatusError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.

## Errors
<a name="API_UpdateCostAllocationTagsStatus_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** LimitExceededException **
You made too many calls in a short period of time. Try again later.
HTTP Status Code: 400

## Examples
<a name="API_UpdateCostAllocationTagsStatus_Examples"></a>

The following are sample requests and responses of the `UpdateCostAllocationTagsStatus` operations.

### Example 1: Successfully updated all tag status
<a name="API_UpdateCostAllocationTagsStatus_Example_1"></a>

This example illustrates one usage of UpdateCostAllocationTagsStatus.

#### Sample Request
<a name="API_UpdateCostAllocationTagsStatus_Example_1_Request"></a>

```
{
    "CostAllocationTagsStatus": [
       {
           "TagKey": "tagA",
           "Status": "Active"
       },
       {
           "TagKey": "tagB",
           "Status": "Inactive"
       }
    ]
}
```

#### Sample Response
<a name="API_UpdateCostAllocationTagsStatus_Example_1_Response"></a>

```
{
    "Errors": []
}
```

### Example 2: Failed to update one of the tag statuses
<a name="API_UpdateCostAllocationTagsStatus_Example_2"></a>

In this example, `tagC` doesn't exist, so the operation returns it in `Errors`. The operation updates the status of `tagD`.

#### Sample Request
<a name="API_UpdateCostAllocationTagsStatus_Example_2_Request"></a>

```
{
    "CostAllocationTagsStatus": [
       {
           "TagKey": "tagC",
           "Status": "Active"
       },
       {
           "TagKey": "tagD",
           "Status": "Inactive"
       }
    ]
}
```

#### Sample Response
<a name="API_UpdateCostAllocationTagsStatus_Example_2_Response"></a>

```
{
    "Errors": [
        {
            "TagKey": "tagC",
            "Code": "404",
            "Message": "tag key missing"
        }
    ]
}
```

## See Also
<a name="API_UpdateCostAllocationTagsStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ce-2017-10-25/UpdateCostAllocationTagsStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ce-2017-10-25/UpdateCostAllocationTagsStatus)
