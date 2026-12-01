---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_GetApplianceSizingRecommendation.html
---

# GetApplianceSizingRecommendation

Returns appliance sizing recommendations for the specified workloads and projection period.

## Request Syntax
<a name="API_BKE_GetApplianceSizingRecommendation_RequestSyntax"></a>

```
POST /appliances/sizing-recommendation HTTP/1.1
Content-type: application/json

{
   "NodeFaultTolerance": {{number}},
   "NodeType": "{{string}}",
   "ProjectionYears": {{number}},
   "Workloads": [
      {
         "AnnualGrowthRatePercent": {{number}},
         "BackupConfiguration": { ... },
         "ChangeRatePercent": {{number}},
         "CompletionWindowMinutes": {{number}},
         "EnableCopyToCloud": {{boolean}},
         "InitialSizeTiB": {{number}}
      }
   ]
}
```

## URI Request Parameters
<a name="API_BKE_GetApplianceSizingRecommendation_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_BKE_GetApplianceSizingRecommendation_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [NodeFaultTolerance](#API_BKE_GetApplianceSizingRecommendation_RequestSyntax) **   <a name="Backup-BKE_GetApplianceSizingRecommendation-request-NodeFaultTolerance"></a>
The number of node failures that the appliance can tolerate.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 2.
Required: No

 ** [NodeType](#API_BKE_GetApplianceSizingRecommendation_RequestSyntax) **   <a name="Backup-BKE_GetApplianceSizingRecommendation-request-NodeType"></a>
The type of appliance node to use in the sizing calculation.
Type: String
Valid Values: `EC2 | VMWARE`
Required: Yes

 ** [ProjectionYears](#API_BKE_GetApplianceSizingRecommendation_RequestSyntax) **   <a name="Backup-BKE_GetApplianceSizingRecommendation-request-ProjectionYears"></a>
The number of years for which to calculate appliance sizing projections.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 5.
Required: Yes

 ** [Workloads](#API_BKE_GetApplianceSizingRecommendation_RequestSyntax) **   <a name="Backup-BKE_GetApplianceSizingRecommendation-request-Workloads"></a>
The workloads for which to calculate appliance sizing recommendations.
Type: Array of [SizingWorkload](API_BKE_SizingWorkload.md) objects
Array Members: Minimum number of 1 item. Maximum number of 500 items.
Required: Yes

## Response Syntax
<a name="API_BKE_GetApplianceSizingRecommendation_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Projections": [
      {
         "DataStorageSizeTiBPerNode": number,
         "MetadataStorageSizeTiBPerNode": number,
         "RequiredNodeCount": number,
         "Year": number
      }
   ]
}
```

## Response Elements
<a name="API_BKE_GetApplianceSizingRecommendation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Projections](#API_BKE_GetApplianceSizingRecommendation_ResponseSyntax) **   <a name="Backup-BKE_GetApplianceSizingRecommendation-response-Projections"></a>
The yearly appliance sizing projections for the specified workloads.
Type: Array of [SizingProjection](API_BKE_SizingProjection.md) objects
Array Members: Minimum number of 1 item. Maximum number of 5 items.

## Errors
<a name="API_BKE_GetApplianceSizingRecommendation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The request was denied because you do not have permission to perform the requested operation.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the specified resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal server error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate is too high.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters.
HTTP Status Code: 400

## See Also
<a name="API_BKE_GetApplianceSizingRecommendation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/GetApplianceSizingRecommendation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/GetApplianceSizingRecommendation)
