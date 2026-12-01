---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_VerifyNodes.html
---

# VerifyNodes

Verifies the specified nodes, which must have a status of `PENDING_VERIFICATION`, so that they can be added to the appliance. Returns the updated management status of each node.

## Request Syntax
<a name="API_BKE_VerifyNodes_RequestSyntax"></a>

```
POST /appliances/node/verify-nodes HTTP/1.1
Content-type: application/json

{
   "ApplianceArn": "{{string}}",
   "NodeArns": [ "{{string}}" ]
}
```

## URI Request Parameters
<a name="API_BKE_VerifyNodes_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_BKE_VerifyNodes_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ApplianceArn](#API_BKE_VerifyNodes_RequestSyntax) **   <a name="Backup-BKE_VerifyNodes-request-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

 ** [NodeArns](#API_BKE_VerifyNodes_RequestSyntax) **   <a name="Backup-BKE_VerifyNodes-request-NodeArns"></a>
The Amazon Resource Names (ARNs) of the appliance nodes to verify.
Type: Array of strings
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}`
Required: Yes

## Response Syntax
<a name="API_BKE_VerifyNodes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "VerifiedNodes": [
      {
         "NodeArn": "string",
         "NodeManagementStatus": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BKE_VerifyNodes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [VerifiedNodes](#API_BKE_VerifyNodes_ResponseSyntax) **   <a name="Backup-BKE_VerifyNodes-response-VerifiedNodes"></a>
The verification results for the specified appliance nodes.
Type: Array of [VerifiedApplianceNodeListMember](API_BKE_VerifiedApplianceNodeListMember.md) objects

## Errors
<a name="API_BKE_VerifyNodes_Errors"></a>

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
<a name="API_BKE_VerifyNodes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/VerifyNodes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/VerifyNodes)
