---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GetCollector.html
---

# GetCollector

Retrieves the current state of the Collector for the caller's account.

## Request Syntax
<a name="API_GetCollector_RequestSyntax"></a>

```
GET /collectors/{{collectorId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetCollector_RequestParameters"></a>

The request uses the following URI parameters.

 ** [collectorId](#API_GetCollector_RequestSyntax) **   <a name="continuum-GetCollector-request-uri-collectorId"></a>
The identifier of the collector.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

## Request Body
<a name="API_GetCollector_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetCollector_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "collectorArn": "string",
   "collectorId": "string",
   "configRecorderArn": "string",
   "createdAt": "string",
   "k8ClusterRole": "string",
   "status": "string",
   "tags": {
      "string" : "string"
   },
   "type": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_GetCollector_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [collectorArn](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-collectorArn"></a>
The Amazon Resource Name (ARN) of the collector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:collectors/[a-z0-9]+`

 ** [collectorId](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-collectorId"></a>
The identifier of the collector.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [configRecorderArn](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-configRecorderArn"></a>
The Amazon Resource Name (ARN) of the config Recorder.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:config:[a-z0-9-]+:[0-9]{12}:config(uration)?-recorder/[a-zA-Z0-9_/-]+`

 ** [createdAt](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-createdAt"></a>
The timestamp when the resource was created.
Type: Timestamp

 ** [k8ClusterRole](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-k8ClusterRole"></a>
The Amazon Resource Name (ARN) of the kubernetes Cluster Role.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:iam::[0-9]{12}:role/[a-zA-Z0-9_+=,.@/-]+`

 ** [status](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-status"></a>
The current status of the resource.
Type: String
Valid Values: `ACTIVE | PENDING_DELETION`

 ** [tags](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-tags"></a>
The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [type](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-type"></a>
The type.
Type: String
Valid Values: `AWS_COLLECTOR`

 ** [updatedAt](#API_GetCollector_ResponseSyntax) **   <a name="continuum-GetCollector-response-updatedAt"></a>
The timestamp when the resource was last updated.
Type: Timestamp

## Errors
<a name="API_GetCollector_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred on the server. Try the request again.
 ** message **
Error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource you requested doesn't exist. Check the identifier and try again.
 ** message **
Error description.
HTTP Status Code: 404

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
<a name="API_GetCollector_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/GetCollector)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/GetCollector)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GetCollector)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/GetCollector)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GetCollector)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/GetCollector)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/GetCollector)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/GetCollector)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/GetCollector)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GetCollector)
