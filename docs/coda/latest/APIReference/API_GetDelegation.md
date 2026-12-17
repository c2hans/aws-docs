---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_GetDelegation.html
---

# GetDelegation

Returns the specified delegation, including the permissions that each capability provisions.

## Request Syntax
<a name="API_GetDelegation_RequestSyntax"></a>

```
{
   "DelegationArn": "{{string}}"
}
```

## Request Parameters
<a name="API_GetDelegation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [DelegationArn](#API_GetDelegation_RequestSyntax) **   <a name="CODA-GetDelegation-request-DelegationArn"></a>
The ARN of the delegation to return.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

## Response Syntax
<a name="API_GetDelegation_ResponseSyntax"></a>

```
{
   "Capabilities": [
      {
         "CapabilityArn": "string",
         "CapabilityName": "string",
         "Description": "string",
         "GrantType": "string",
         "ManagedPolicyArns": [ "string" ],
         "Parameters": [
            {
               "Name": "string",
               "Value": "string"
            }
         ],
         "PolicyDocument": "string",
         "RoleName": "string"
      }
   ],
   "Delegation": {
      "AcceptanceAcknowledgments": [ "string" ],
      "AcceptedAt": number,
      "CreatedAt": number,
      "DefaultAccessGroupArn": "string",
      "DelegationArn": "string",
      "Description": "string",
      "ExpiresAt": number,
      "Message": "string",
      "PackageArn": "string",
      "ProposedExpiresAt": number,
      "RenewalStatus": "string",
      "RevokedAt": number,
      "RoleTags": {
         "string" : "string"
      },
      "Status": "string",
      "StatusReason": "string",
      "Tags": {
         "string" : "string"
      },
      "Target": { ... },
      "TargetAccountId": "string",
      "TargetName": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_GetDelegation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Capabilities](#API_GetDelegation_ResponseSyntax) **   <a name="CODA-GetDelegation-response-Capabilities"></a>
The permissions that each capability of the delegation provisions, shown to the customer before acceptance.
Type: Array of [DelegationCapability](API_DelegationCapability.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [Delegation](#API_GetDelegation_ResponseSyntax) **   <a name="CODA-GetDelegation-response-Delegation"></a>
The delegation.
Type: [DelegationDetail](API_DelegationDetail.md) object

## Errors
<a name="API_GetDelegation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The request was rejected because it referenced a resource that does not exist.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that was not found. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that was not found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was rejected because of throttling.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ValidationException **
The request was rejected because the input is not valid.
 ** Message **
The error description.
HTTP Status Code: 400

## See Also
<a name="API_GetDelegation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/GetDelegation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/GetDelegation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/GetDelegation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/GetDelegation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/GetDelegation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/GetDelegation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/GetDelegation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/GetDelegation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/GetDelegation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/GetDelegation)
