---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_BatchGetTargetDomains.html
---

# BatchGetTargetDomains

Retrieves multiple target domains in a single request.

## Request Syntax
<a name="API_BatchGetTargetDomains_RequestSyntax"></a>

```
POST /target-domains:batch-get HTTP/1.1
Content-type: application/json

{
   "targetDomainIds": [ "{{string}}" ]
}
```

## URI Request Parameters
<a name="API_BatchGetTargetDomains_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_BatchGetTargetDomains_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [targetDomainIds](#API_BatchGetTargetDomains_RequestSyntax) **   <a name="continuum-BatchGetTargetDomains-request-targetDomainIds"></a>
List of target domain IDs to retrieve.
Type: Array of strings
Required: Yes

## Response Syntax
<a name="API_BatchGetTargetDomains_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "notFound": [ "string" ],
   "targetDomains": [
      {
         "createdAt": "string",
         "domainName": "string",
         "targetDomainId": "string",
         "verificationDetails": {
            "dnsTxt": {
               "dnsRecordName": "string",
               "dnsRecordType": "string",
               "token": "string"
            },
            "httpRoute": {
               "routePath": "string",
               "token": "string"
            },
            "method": "string"
         },
         "verificationStatus": "string",
         "verificationStatusReason": "string",
         "verifiedAt": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BatchGetTargetDomains_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [notFound](#API_BatchGetTargetDomains_ResponseSyntax) **   <a name="continuum-BatchGetTargetDomains-response-notFound"></a>
List of target domain IDs that could not be found.
Type: Array of strings

 ** [targetDomains](#API_BatchGetTargetDomains_ResponseSyntax) **   <a name="continuum-BatchGetTargetDomains-response-targetDomains"></a>
List of retrieved target domains.
Type: Array of [TargetDomain](API_TargetDomain.md) objects

## Errors
<a name="API_BatchGetTargetDomains_Errors"></a>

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
<a name="API_BatchGetTargetDomains_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/BatchGetTargetDomains)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/BatchGetTargetDomains)
