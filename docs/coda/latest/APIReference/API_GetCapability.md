---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_GetCapability.html
---

# GetCapability

Returns the specified capability.

## Request Syntax
<a name="API_GetCapability_RequestSyntax"></a>

```
{
   "CapabilityArn": "{{string}}"
}
```

## Request Parameters
<a name="API_GetCapability_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CapabilityArn](#API_GetCapability_RequestSyntax) **   <a name="CODA-GetCapability-request-CapabilityArn"></a>
The ARN of the capability to return.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

## Response Syntax
<a name="API_GetCapability_ResponseSyntax"></a>

```
{
   "Capability": {
      "CapabilityArn": "string",
      "CreatedAt": number,
      "DefaultRoleName": "string",
      "Description": "string",
      "ManagedPolicyArns": [ "string" ],
      "Name": "string",
      "OwnerType": "string",
      "ParameterDefinitions": [
         {
            "Description": "string",
            "IsRequired": boolean,
            "Name": "string",
            "Source": "string",
            "Type": "string"
         }
      ],
      "PolicyDocument": "string",
      "Tags": {
         "string" : "string"
      },
      "Type": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_GetCapability_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Capability](#API_GetCapability_ResponseSyntax) **   <a name="CODA-GetCapability-response-Capability"></a>
The capability.
Type: [CapabilityDetail](API_CapabilityDetail.md) object

## Errors
<a name="API_GetCapability_Errors"></a>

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
<a name="API_GetCapability_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/GetCapability)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/GetCapability)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/GetCapability)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/GetCapability)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/GetCapability)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/GetCapability)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/GetCapability)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/GetCapability)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/GetCapability)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/GetCapability)
