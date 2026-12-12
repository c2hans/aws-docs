---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_CreateCollector.html
---

# CreateCollector

Creates the Collector for the caller's account. Provisions an AWS Config service-linked recorder using the caller's federated access session and begins recording infrastructure changes.

## Request Syntax
<a name="API_CreateCollector_RequestSyntax"></a>

```
POST /collectors HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "k8ClusterRole": {
      "externalId": "{{string}}",
      "roleArn": "{{string}}"
   },
   "tags": {
      "{{string}}" : "{{string}}"
   },
   "type": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateCollector_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateCollector_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_CreateCollector_RequestSyntax) **   <a name="continuum-CreateCollector-request-clientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]{1,128}`
Required: No

 ** [k8ClusterRole](#API_CreateCollector_RequestSyntax) **   <a name="continuum-CreateCollector-request-k8ClusterRole"></a>
The kubernetes Cluster Role.
Type: [KubernetesClusterRoleConfiguration](API_KubernetesClusterRoleConfiguration.md) object
Required: No

 ** [tags](#API_CreateCollector_RequestSyntax) **   <a name="continuum-CreateCollector-request-tags"></a>
The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [type](#API_CreateCollector_RequestSyntax) **   <a name="continuum-CreateCollector-request-type"></a>
The type.
Type: String
Valid Values: `AWS_COLLECTOR`
Required: No

## Response Syntax
<a name="API_CreateCollector_ResponseSyntax"></a>

```
HTTP/1.1 201
Content-type: application/json

{
   "collectorArn": "string",
   "collectorId": "string",
   "createdAt": "string",
   "status": "string",
   "tags": {
      "string" : "string"
   },
   "type": "string"
}
```

## Response Elements
<a name="API_CreateCollector_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [collectorArn](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-collectorArn"></a>
The Amazon Resource Name (ARN) of the collector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+`

 ** [collectorId](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-collectorId"></a>
The identifier of the collector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [createdAt](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-createdAt"></a>
The timestamp when the resource was created.
Type: Timestamp

 ** [status](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-status"></a>
The current status of the resource.
Type: String
Valid Values: `ACTIVE | PENDING_DELETION`

 ** [tags](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-tags"></a>
The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [type](#API_CreateCollector_ResponseSyntax) **   <a name="continuum-CreateCollector-response-type"></a>
The type.
Type: String
Valid Values: `AWS_COLLECTOR`

## Errors
<a name="API_CreateCollector_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Check the state of the resource and try again.
 ** message **
Error description.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred on the server. Try the request again.
 ** message **
Error description.
HTTP Status Code: 500

 ** ServiceQuotaExceededException **
The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.
 ** message **
Error description.
 ** quotaCode **
Code identifying the quota that would be exceeded.
 ** serviceCode **
Code identifying the service that owns the quota.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Description of the throttling error.
HTTP Status Code: 429

 ** ValidationException **
The request isn't valid. Check the request parameters and try again.
 ** fieldList **
The fields that failed validation, if the failure is about specific fields.
 ** message **
Error description.
HTTP Status Code: 400

## See Also
<a name="API_CreateCollector_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/CreateCollector)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/CreateCollector)
