---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CreateDelegation.html
---

# CreateDelegation

Offers a package of capabilities to a customer account, or to an organization or organizational units (OUs) in AWS Organizations. Your account must have an eligible AWS Support plan; otherwise, the operation fails with `AccessDeniedException`. The delegation starts in `REQUESTED` status. If the customer does not accept or reject it within 7 days, it moves to `REQUEST_EXPIRED`. If the request would exceed your quota for pending delegations, or for the rate of delegations offered to the same target account, the operation fails with `ServiceQuotaExceededException`.

## Request Syntax
<a name="API_CreateDelegation_RequestSyntax"></a>

```
{
   "CapabilityParameters": [
      {
         "CapabilityArn": "{{string}}",
         "Parameters": [
            {
               "Name": "{{string}}",
               "Value": "{{string}}"
            }
         ],
         "RoleName": "{{string}}"
      }
   ],
   "ClientToken": "{{string}}",
   "DefaultAccessGroupArn": "{{string}}",
   "Description": "{{string}}",
   "ExpiresAt": {{number}},
   "Message": "{{string}}",
   "PackageArn": "{{string}}",
   "RoleTags": {
      "{{string}}" : "{{string}}"
   },
   "Tags": {
      "{{string}}" : "{{string}}"
   },
   "Target": { ... },
   "TargetName": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateDelegation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CapabilityParameters](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-CapabilityParameters"></a>
Per-capability inputs for the package's capabilities, one entry per capability, keyed by capability ARN. An entry can set parameter values and a `RoleName` to use for the capability in place of its `DefaultRoleName`. An entry that sets neither has no effect.
Type: Array of [DelegationCapabilityParameter](API_DelegationCapabilityParameter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [ClientToken](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [DefaultAccessGroupArn](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-DefaultAccessGroupArn"></a>
The ARN of the access group that capability grants are associated with when the delegation is accepted. You must own the access group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: Yes

 ** [Description](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-Description"></a>
A description of the delegation, shown to the customer.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** [ExpiresAt](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-ExpiresAt"></a>
The date and time when the delegation and its grants expire. The value must be at least 8 days after the request and no later than 23:59:59 UTC on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29). Both bounds are inclusive.
Type: Timestamp
Required: Yes

 ** [Message](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-Message"></a>
A message delivered to the customer with the offer.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** [PackageArn](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-PackageArn"></a>
The ARN of the package to delegate. You must own the package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):package/[a-z0-9]{1,64}`
Required: Yes

 ** [RoleTags](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-RoleTags"></a>
The tags to apply to the IAM roles provisioned in linked accounts. Tag keys cannot begin with `aws:` or `coda:`.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 25 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** [Tags](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-Tags"></a>
The tags to attach to the delegation.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** [Target](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-Target"></a>
The customer target: a single account, an entire organization, or specific organizational units (OUs). The target account, or the management account of the target organization, cannot be your account.
Type: [DelegationTarget](API_DelegationTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** [TargetName](#API_CreateDelegation_RequestSyntax) **   <a name="CODA-CreateDelegation-request-TargetName"></a>
A label that you assign to the delegation's target, such as the customer's name. It cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

## Response Syntax
<a name="API_CreateDelegation_ResponseSyntax"></a>

```
{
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
<a name="API_CreateDelegation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Delegation](#API_CreateDelegation_ResponseSyntax) **   <a name="CODA-CreateDelegation-response-Delegation"></a>
The created delegation.
Type: [DelegationDetail](API_DelegationDetail.md) object

## Errors
<a name="API_CreateDelegation_Errors"></a>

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

 ** ResourceNotFoundException **
The request was rejected because it referenced a resource that does not exist.
 ** Message **
The error description.
 ** ResourceId **
The ARN of the resource that was not found. This member is present only when the error identifies a resource.
 ** ResourceType **
The type of the resource that was not found.
HTTP Status Code: 400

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
<a name="API_CreateDelegation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/CreateDelegation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CreateDelegation)
