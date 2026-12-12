---
source_url: https://docs.aws.amazon.com/datazone/latest/APIReference/API_UpdateAssetOwner.html
---

# UpdateAssetOwner

Transfers the ownership of an asset to another project in the same Amazon DataZone domain. The transfer changes the asset's owning project and moves its published listing, subscriptions, and subscription grants to the target project.

The transfer runs asynchronously, and the operation returns HTTP status code 202. To follow the transfer, call `GetAsset` and check `ownershipTransfer.status` until it is `SUCCEEDED` or `FAILED`.

You need to be an owner of the project that currently owns the asset. You can transfer an asset from the domain's administration project to any project. You can also transfer an asset from any project to the administration project.

An asset can have only one ownership transfer in progress at a time. While a transfer is in progress, requests that change the asset or its listing fail with a `ConflictException`.

## Request Syntax
<a name="API_UpdateAssetOwner_RequestSyntax"></a>

```
PATCH /v2/domains/{{domainIdentifier}}/assets/{{identifier}} HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "targetProjectIdentifier": "{{string}}"
}
```

## URI Request Parameters
<a name="API_UpdateAssetOwner_RequestParameters"></a>

The request uses the following URI parameters.

 ** [domainIdentifier](#API_UpdateAssetOwner_RequestSyntax) **   <a name="datazone-UpdateAssetOwner-request-uri-domainIdentifier"></a>
The ID of the Amazon DataZone domain that contains the asset.
Pattern: `dzd[-_][a-zA-Z0-9_-]{1,36}`
Required: Yes

 ** [identifier](#API_UpdateAssetOwner_RequestSyntax) **   <a name="datazone-UpdateAssetOwner-request-uri-identifier"></a>
The ID of the asset whose ownership is transferred.
Pattern: `[a-zA-Z0-9_-]{1,36}`
Required: Yes

## Request Body
<a name="API_UpdateAssetOwner_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_UpdateAssetOwner_RequestSyntax) **   <a name="datazone-UpdateAssetOwner-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request while its transfer is in progress, the service returns that transfer and doesn't start a new one. This field is automatically populated if not provided.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [targetProjectIdentifier](#API_UpdateAssetOwner_RequestSyntax) **   <a name="datazone-UpdateAssetOwner-request-targetProjectIdentifier"></a>
The ID of the project that the asset is transferred to. The project must be in the same domain and must be different from the project that currently owns the asset.
If the domain's administration project owns the asset, the target can be any project. Otherwise, the target must be the administration project.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`
Required: Yes

## Response Syntax
<a name="API_UpdateAssetOwner_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "id": "string",
   "ownershipTransfer": {
      "sourceProjectId": "string",
      "startedAt": number,
      "status": "string",
      "targetProjectId": "string",
      "updatedAt": number
   },
   "revision": "string"
}
```

## Response Elements
<a name="API_UpdateAssetOwner_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [id](#API_UpdateAssetOwner_ResponseSyntax) **   <a name="datazone-UpdateAssetOwner-response-id"></a>
The ID of the asset.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`

 ** [ownershipTransfer](#API_UpdateAssetOwner_ResponseSyntax) **   <a name="datazone-UpdateAssetOwner-response-ownershipTransfer"></a>
The state of the ownership transfer that the request started.
Type: [AssetOwnershipTransfer](API_AssetOwnershipTransfer.md) object

 ** [revision](#API_UpdateAssetOwner_ResponseSyntax) **   <a name="datazone-UpdateAssetOwner-response-revision"></a>
The revision of the asset that was created when the transfer started.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.

## Errors
<a name="API_UpdateAssetOwner_Errors"></a>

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

 ** ServiceQuotaExceededException **
The request has exceeded the specified service quota.
HTTP Status Code: 402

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
<a name="API_UpdateAssetOwner_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/datazone-2018-05-10/UpdateAssetOwner)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/datazone-2018-05-10/UpdateAssetOwner)
