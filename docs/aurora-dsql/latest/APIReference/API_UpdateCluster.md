---
source_url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_UpdateCluster.html
---

# UpdateCluster

The *UpdateCluster* API allows you to modify both single-Region and multi-Region cluster configurations. Use the *multiRegionProperties* parameter to set the peer clusters of a multi-Region cluster. For a cluster that has a witness Region, you can also set the witness Region.

**Note**
 *UpdateCluster* accepts *multiRegionProperties* when a multi-Region cluster is in the `PENDING_SETUP` state. After peering completes, *UpdateCluster* rejects any request that includes *multiRegionProperties*. To use a different witness Region or peer clusters, create a new multi-Region cluster.
Note that updating multi-Region clusters requires additional IAM permissions beyond those needed for standard cluster updates, as detailed in the Permissions section.

 **Required permissions**

dsql:UpdateCluster
Permission to update a DSQL cluster.
Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id `

dsql:UpdateClusterRecoveryConfiguration
With this permission, you can set the cluster's recovery period. You need this permission when you specify `recoveryPeriodInDays`.
Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id `

dsql:PutMultiRegionProperties
Permission to configure multi-Region properties for a cluster.
Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id `

dsql:GetCluster
Permission to retrieve cluster information.
Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id `

dsql:AddPeerCluster
Permission to add peer clusters.
Resources:
+ Local cluster: `arn:aws:dsql:region:account-id:cluster/cluster-id `
+ Each peer cluster: exact ARN of each specified peer cluster

dsql:RemovePeerCluster
Permission to remove peer clusters. When you list peer clusters in `multiRegionProperties.clusters`, you need this permission for each current peer cluster that your list omits.
Resources:
+ Each removed peer cluster: exact ARN of each removed peer cluster, in its own Region

dsql:PutWitnessRegion
Permission to set a witness Region.
Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id `
Condition Keys: dsql:WitnessRegion (matching the specified witness Region)
 **This permission is checked both in the cluster Region and in the witness Region.**

**Important**
The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.
When you list peer clusters in `multiRegionProperties.clusters`, you need `dsql:AddPeerCluster` for every peer cluster in your request. You need `dsql:RemovePeerCluster` only for the peer clusters that the update removes.

## Request Syntax
<a name="API_UpdateCluster_RequestSyntax"></a>

```
POST /cluster/{{identifier}} HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "deletionProtectionEnabled": {{boolean}},
   "kmsEncryptionKey": "{{string}}",
   "metricGroups": [
      {
         "metricGroup": "{{string}}"
      }
   ],
   "multiRegionProperties": {
      "clusters": [ "{{string}}" ],
      "multiRegionEnabled": {{boolean}},
      "witnessRegion": "{{string}}"
   },
   "recoveryPeriodInDays": {{number}}
}
```

## URI Request Parameters
<a name="API_UpdateCluster_RequestParameters"></a>

The request uses the following URI parameters.

 ** [identifier](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-uri-identifier"></a>
The ID of the cluster you want to update.
Pattern: `[a-z0-9]{26}`
Required: Yes

## Request Body
<a name="API_UpdateCluster_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-clientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.
If you don't specify a client token, the AWS SDK automatically generates one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]+`
Required: No

 ** [deletionProtectionEnabled](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-deletionProtectionEnabled"></a>
Specifies whether to enable deletion protection in your cluster.
Type: Boolean
Required: No

 ** [kmsEncryptionKey](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-kmsEncryptionKey"></a>
The AWS KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have AWS create a default key for you.
To switch to the key owned by AWS, specify the reserved value `AWS_OWNED_KMS_KEY`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `[a-zA-Z0-9:/_-]+`
Required: No

 ** [metricGroups](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-metricGroups"></a>
The complete set of metric groups to enable for advanced monitoring on the cluster. This list replaces the current set, so any metric group that you don't include is disabled. To disable all metric groups, specify an empty list (`[]`). If you omit this parameter, the current setting doesn't change.
To view the metric groups enabled on a cluster, use *GetCluster*.
Type: Array of [MetricGroupRequest](API_MetricGroupRequest.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** [multiRegionProperties](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-multiRegionProperties"></a>
The new multi-Region cluster configuration settings to be applied during an update operation.
Type: [MultiRegionProperties](API_MultiRegionProperties.md) object
Required: No

 ** [recoveryPeriodInDays](#API_UpdateCluster_RequestSyntax) **   <a name="auroradsql-UpdateCluster-request-recoveryPeriodInDays"></a>
The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0. If you omit this parameter, the recovery period doesn't change.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 35.
Required: No

## Response Syntax
<a name="API_UpdateCluster_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string",
   "creationTime": number,
   "identifier": "string",
   "status": "string"
}
```

## Response Elements
<a name="API_UpdateCluster_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_UpdateCluster_ResponseSyntax) **   <a name="auroradsql-UpdateCluster-response-arn"></a>
The ARN of the updated cluster.
Type: String
Pattern: `arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}`

 ** [creationTime](#API_UpdateCluster_ResponseSyntax) **   <a name="auroradsql-UpdateCluster-response-creationTime"></a>
The time of when the cluster was created.
Type: Timestamp

 ** [identifier](#API_UpdateCluster_ResponseSyntax) **   <a name="auroradsql-UpdateCluster-response-identifier"></a>
The ID of the cluster to update.
Type: String
Pattern: `[a-z0-9]{26}`

 ** [status](#API_UpdateCluster_ResponseSyntax) **   <a name="auroradsql-UpdateCluster-response-status"></a>
The status of the updated cluster.
Type: String
Valid Values: `CREATING | ACTIVE | IDLE | INACTIVE | UPDATING | DELETING | DELETED | FAILED | PENDING_SETUP | PENDING_DELETE`

## Errors
<a name="API_UpdateCluster_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** ConflictException **
The submitted action has conflicts.
 ** resourceId **
Resource Id
 ** resourceType **
Resource Type
HTTP Status Code: 409

 ** InternalServerException **
The request processing has failed because of an unknown error, exception or failure.
 ** retryAfterSeconds **
Retry after seconds.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource could not be found.
 ** resourceId **
The resource ID could not be found.
 ** resourceType **
The resource type could not be found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
The message that the request was denied due to request throttling.
 ** quotaCode **
The request exceeds a request rate quota.
 ** retryAfterSeconds **
The request exceeds a request rate quota. Retry after seconds.
 ** serviceCode **
The request exceeds a service quota.
HTTP Status Code: 429

 ** ValidationException **
The input failed to satisfy the constraints specified by an AWS service.
 ** fieldList **
A list of fields that didn't validate.
 ** reason **
The reason for the validation exception.
HTTP Status Code: 400

## See Also
<a name="API_UpdateCluster_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/dsql-2018-05-10/UpdateCluster)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dsql-2018-05-10/UpdateCluster)
