---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_CreateEnvironment.html
---

# CreateEnvironment

Creates an environment and starts its validation and any requested provisioning. Storage provisioning and dependency checks may continue after the initial 201 response; use GetEnvironment to observe completion.

## Request Syntax
<a name="API_CreateEnvironment_RequestSyntax"></a>

```
POST /environments HTTP/1.1
Content-type: application/json

{
   "configuration": {
      "codeConfiguration": {
         "environmentConfiguration": {
            "focusMode": "{{string}}",
            "issueBudget": {
               "maxIssuesPerScan": {{number}}
            },
            "network": {
               "allowedDomains": [ "{{string}}" ]
            },
            "patchCreationPolicy": "{{string}}",
            "scanFrequency": "{{string}}"
         },
         "sourceConfiguration": {
            "repositorySources": [
               {
                  "defaultBranch": "{{string}}",
                  "integrationId": "{{string}}",
                  "repository": "{{string}}"
               }
            ],
            "s3Sources": [
               {
                  "codePrefix": "{{string}}",
                  "contextPrefix": "{{string}}",
                  "integrationId": "{{string}}"
               }
            ]
         }
      }
   },
   "name": "{{string}}",
   "tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateEnvironment_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateEnvironment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [configuration](#API_CreateEnvironment_RequestSyntax) **   <a name="continuum-CreateEnvironment-request-configuration"></a>
The configuration.
Type: [CreateEnvironmentConfiguration](API_CreateEnvironmentConfiguration.md) object
Required: No

 ** [name](#API_CreateEnvironment_RequestSyntax) **   <a name="continuum-CreateEnvironment-request-name"></a>
The name of the resource.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9 _.\-]{0,254}`
Required: Yes

 ** [tags](#API_CreateEnvironment_RequestSyntax) **   <a name="continuum-CreateEnvironment-request-tags"></a>
The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

## Response Syntax
<a name="API_CreateEnvironment_ResponseSyntax"></a>

```
HTTP/1.1 201
Content-type: application/json

{
   "createdAt": "string",
   "environmentArn": "string",
   "environmentId": "string",
   "status": "string",
   "tags": {
      "string" : "string"
   }
}
```

## Response Elements
<a name="API_CreateEnvironment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_CreateEnvironment_ResponseSyntax) **   <a name="continuum-CreateEnvironment-response-createdAt"></a>
The timestamp when the resource was created.
Type: Timestamp

 ** [environmentArn](#API_CreateEnvironment_ResponseSyntax) **   <a name="continuum-CreateEnvironment-response-environmentArn"></a>
The Amazon Resource Name (ARN) of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:[a-z0-9-]+:continuum:[a-z0-9-]+:[0-9]{12}:environments/[a-z0-9]+`

 ** [environmentId](#API_CreateEnvironment_ResponseSyntax) **   <a name="continuum-CreateEnvironment-response-environmentId"></a>
The identifier of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`

 ** [status](#API_CreateEnvironment_ResponseSyntax) **   <a name="continuum-CreateEnvironment-response-status"></a>
The current status of the resource.
Type: String
Valid Values: `ACTIVE`

 ** [tags](#API_CreateEnvironment_ResponseSyntax) **   <a name="continuum-CreateEnvironment-response-tags"></a>
The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 `aws:cloudformation:` tags when a CloudFormation stack creates it.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

## Errors
<a name="API_CreateEnvironment_Errors"></a>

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

 ** ResourceNotFoundException **
The resource you requested doesn't exist. Check the identifier and try again.
 ** message **
Error description.
HTTP Status Code: 404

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
<a name="API_CreateEnvironment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/CreateEnvironment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/CreateEnvironment)
