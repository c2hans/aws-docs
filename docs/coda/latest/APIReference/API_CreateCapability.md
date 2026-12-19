---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CreateCapability.html
---

# CreateCapability

Creates a capability: a permission template that you can bundle in a package and delegate. If the request would exceed your quota for capabilities, the operation fails with `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_CreateCapability_RequestSyntax"></a>

```
{
   "ClientToken": "{{string}}",
   "DefaultRoleName": "{{string}}",
   "Description": "{{string}}",
   "ManagedPolicyArns": [ "{{string}}" ],
   "Name": "{{string}}",
   "ParameterDefinitions": [
      {
         "Description": "{{string}}",
         "IsRequired": {{boolean}},
         "Name": "{{string}}",
         "Source": "{{string}}",
         "Type": "{{string}}"
      }
   ],
   "PolicyDocument": "{{string}}",
   "Tags": {
      "{{string}}" : "{{string}}"
   },
   "Type": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateCapability_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [ClientToken](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [DefaultRoleName](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-DefaultRoleName"></a>
The default name for the IAM role provisioned in linked accounts.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\w+=,.@-]+`
Required: No

 ** [Description](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-Description"></a>
A description of the capability. In a delegation that includes the capability, it is returned only to the service provider that created the delegation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** [ManagedPolicyArns](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-ManagedPolicyArns"></a>
The ARNs of the AWS managed policies to attach to the role. Each ARN must identify an existing AWS managed policy.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::aws:policy/([A-Za-z0-9.,+@=_-]+/)*[A-Za-z0-9.,+@=_-]+`
Required: No

 ** [Name](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-Name"></a>
The name of the capability. Names do not have to be unique.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: Yes

 ** [ParameterDefinitions](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-ParameterDefinitions"></a>
The parameters that the capability accepts.
Type: Array of [CapabilityParameterDefinition](API_CapabilityParameterDefinition.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** [PolicyDocument](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-PolicyDocument"></a>
The inline IAM policy template of the capability. String values can use `{{AccountId}}`, which resolves to the account that each role is created in, and `{{params.<name>}}`, where `<name>` is a parameter declared in `ParameterDefinitions`. If the template contains any other `{{...}}` text, the request fails. With its variables resolved, the document must be a valid IAM identity-based policy of at most 10,240 characters, not counting white space.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 20480.
Pattern: `[\u0009\u000A\u000D\u0020-\u00FF]*`
Required: No

 ** [Tags](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-Tags"></a>
The tags to attach to the capability.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** [Type](#API_CreateCapability_RequestSyntax) **   <a name="CODA-CreateCapability-request-Type"></a>
The type of the capability. A `DELEGATION_AND_ACCESS` capability must specify `ManagedPolicyArns`, `PolicyDocument`, or both. A `DELEGATION_ONLY` capability cannot specify `DefaultRoleName`, `ManagedPolicyArns`, or `PolicyDocument`.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: Yes

## Response Syntax
<a name="API_CreateCapability_ResponseSyntax"></a>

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
<a name="API_CreateCapability_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Capability](#API_CreateCapability_ResponseSyntax) **   <a name="CODA-CreateCapability-response-Capability"></a>
The created capability.
Type: [CapabilityDetail](API_CapabilityDetail.md) object

## Errors
<a name="API_CreateCapability_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action.
 ** Message **
The error description.
HTTP Status Code: 400

 ** ConflictException **
The request was rejected because it conflicts with the current state of the resource.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that is in conflict. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that is in conflict. This member is present only when the error identifies a resource.
HTTP Status Code: 400

 ** InternalServerException **
The request failed because of an unexpected server-side error.
 ** Message **
The error description.
HTTP Status Code: 500

 ** ServiceQuotaExceededException **
The request was rejected because it would exceed a service quota.
 ** Message **
The error description.
 ** QuotaCode **
The Service Quotas quota code of the quota that was exceeded.
 ** ResourceType **
The type of the resource that the quota limits.
 ** ServiceCode **
The service code of the quota.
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
<a name="API_CreateCapability_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/CreateCapability)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/CreateCapability)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CreateCapability)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/CreateCapability)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CreateCapability)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/CreateCapability)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/CreateCapability)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/CreateCapability)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/CreateCapability)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CreateCapability)
