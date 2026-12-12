---
source_url: https://docs.aws.amazon.com/datazone/latest/APIReference/API_DeleteSubscriptionGrant.html
---

# DeleteSubscriptionGrant

Deletes and subscription grant in Amazon DataZone.

## Request Syntax
<a name="API_DeleteSubscriptionGrant_RequestSyntax"></a>

```
DELETE /v2/domains/{{domainIdentifier}}/subscription-grants/{{identifier}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteSubscriptionGrant_RequestParameters"></a>

The request uses the following URI parameters.

 ** [domainIdentifier](#API_DeleteSubscriptionGrant_RequestSyntax) **   <a name="datazone-DeleteSubscriptionGrant-request-uri-domainIdentifier"></a>
The ID of the Amazon DataZone domain where the subscription grant is deleted.
Pattern: `dzd[-_][a-zA-Z0-9_-]{1,36}`
Required: Yes

 ** [identifier](#API_DeleteSubscriptionGrant_RequestSyntax) **   <a name="datazone-DeleteSubscriptionGrant-request-uri-identifier"></a>
The ID of the subscription grant that is deleted.
Pattern: `[a-zA-Z0-9_-]{1,36}`
Required: Yes

## Request Body
<a name="API_DeleteSubscriptionGrant_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteSubscriptionGrant_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "assets": [
      {
         "assetId": "string",
         "assetRevision": "string",
         "assetScope": {
            "assetId": "string",
            "errorMessage": "string",
            "filterIds": [ "string" ],
            "scopeName": "string",
            "status": "string"
         },
         "failureCause": {
            "message": "string"
         },
         "failureTimestamp": number,
         "grantedTimestamp": number,
         "permissions": { ... },
         "status": "string",
         "targetName": "string"
      }
   ],
   "createdAt": number,
   "createdBy": "string",
   "domainId": "string",
   "environmentId": "string",
   "grantedEntity": { ... },
   "id": "string",
   "status": "string",
   "subscribedLocation": {
      "accountId": "string",
      "region": "string"
   },
   "subscribedPrincipal": { ... },
   "subscriptionId": "string",
   "subscriptionTargetId": "string",
   "updatedAt": number,
   "updatedBy": "string"
}
```

## Response Elements
<a name="API_DeleteSubscriptionGrant_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [assets](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-assets"></a>
The assets for which the subsctiption grant that is deleted gave access.
Type: Array of [SubscribedAsset](API_SubscribedAsset.md) objects

 ** [createdAt](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-createdAt"></a>
The timestamp of when the subscription grant that is deleted was created.
Type: Timestamp

 ** [createdBy](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-createdBy"></a>
The Amazon DataZone user who created the subscription grant that is deleted.
Type: String

 ** [domainId](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-domainId"></a>
The ID of the Amazon DataZone domain in which the subscription grant is deleted.
Type: String
Pattern: `dzd[-_][a-zA-Z0-9_-]{1,36}`

 ** [environmentId](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-environmentId"></a>
The ID of the environment in which the subscription grant is deleted.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`

 ** [grantedEntity](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-grantedEntity"></a>
The entity to which the subscription is deleted.
Type: [GrantedEntity](API_GrantedEntity.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [id](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-id"></a>
The ID of the subscription grant that is deleted.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`

 ** [status](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-status"></a>
The status of the subscription grant that is deleted.
Type: String
Valid Values: `PENDING | IN_PROGRESS | GRANT_FAILED | REVOKE_FAILED | GRANT_AND_REVOKE_FAILED | COMPLETED | INACCESSIBLE`

 ** [subscribedLocation](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-subscribedLocation"></a>
The location in which the subscription grant is fulfilled.
Type: [SubscribedLocation](API_SubscribedLocation.md) object

 ** [subscribedPrincipal](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-subscribedPrincipal"></a>
The principal that has the subscription grant.
Type: [SubscribedPrincipal](API_SubscribedPrincipal.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [subscriptionId](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-subscriptionId"></a>
 *This parameter has been deprecated.*
The identifier of the subsctiption whose subscription grant is to be deleted.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`

 ** [subscriptionTargetId](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-subscriptionTargetId"></a>
The ID of the subscription target associated with the subscription grant that is deleted.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`

 ** [updatedAt](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-updatedAt"></a>
The timestamp of when the subscription grant that is deleted was updated.
Type: Timestamp

 ** [updatedBy](#API_DeleteSubscriptionGrant_ResponseSyntax) **   <a name="datazone-DeleteSubscriptionGrant-response-updatedBy"></a>
The Amazon DataZone user who updated the subscription grant that is deleted.
Type: String

## Errors
<a name="API_DeleteSubscriptionGrant_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** ConflictException **
There is a conflict while performing this action.
HTTP Status Code: 409

 ** InternalServerException **
The request has failed because of an unknown error, exception or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource cannot be found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
HTTP Status Code: 429

 ** UnauthorizedException **
You do not have permission to perform this action.
HTTP Status Code: 401

 ** ValidationException **
The input fails to satisfy the constraints specified by the AWS service.
HTTP Status Code: 400

## See Also
<a name="API_DeleteSubscriptionGrant_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/datazone-2018-05-10/DeleteSubscriptionGrant)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/datazone-2018-05-10/DeleteSubscriptionGrant)
