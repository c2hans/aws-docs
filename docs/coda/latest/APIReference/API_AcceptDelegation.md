---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_AcceptDelegation.html
---

# AcceptDelegation

Accepts a delegation that was offered to your account or organization. Only the customer that the delegation targets can call this operation, and only while the delegation is `REQUESTED`. If the delegation is already `ACCEPTED`, the operation returns it unchanged. For any other status, the operation fails with `ConflictException`.

You must have permission to create and view AWS CloudFormation stacks and stack sets and to create the IAM CODA service-linked role in the target account. For an organization or OU target, you must call from the organization's management account and have permission to view the organization, list the accounts in each OU, and activate trusted access for AWS CloudFormation StackSets, which this operation activates if it is not active. If provisioning cannot start, the operation fails with `ValidationException` or `ConflictException`. If acceptance would exceed the service provider's quota for active delegations, the operation fails with `ServiceQuotaExceededException`. In all cases, the delegation remains `REQUESTED`.

After acceptance, IAM CODA creates a capability grant for each capability in the delegated package in each account that the delegation covers, and associates the grants with the delegation's default access group.

## Request Syntax
<a name="API_AcceptDelegation_RequestSyntax"></a>

```
{
   "Acknowledgments": [ "{{string}}" ],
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
   "DelegationArn": "{{string}}"
}
```

## Request Parameters
<a name="API_AcceptDelegation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Acknowledgments](#API_AcceptDelegation_RequestSyntax) **   <a name="CODA-AcceptDelegation-request-Acknowledgments"></a>
The acknowledgments that you make when accepting the delegation. The list must contain `POLICY_AND_SCOPE_REVIEWED`; otherwise, the request fails. By providing this value, you confirm that you have reviewed the request description and the underlying policies, and that you understand the scope of access being granted. You understand that you are responsible for all actions taken by the delegated party using credentials issued under this delegation.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Valid Values: `POLICY_AND_SCOPE_REVIEWED`
Required: Yes

 ** [CapabilityParameters](#API_AcceptDelegation_RequestSyntax) **   <a name="CODA-AcceptDelegation-request-CapabilityParameters"></a>
Per-capability inputs, keyed by capability ARN. You can set only `RoleName`, which replaces the role name set on CreateDelegation. `RoleName` is required for a capability that provisions an IAM role and has no role name set, and is not allowed for a capability that provisions no IAM role. If an entry sets `Parameters` or sets neither member, the request fails.
Type: Array of [DelegationCapabilityParameter](API_DelegationCapabilityParameter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [ClientToken](#API_AcceptDelegation_RequestSyntax) **   <a name="CODA-AcceptDelegation-request-ClientToken"></a>
A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** [DelegationArn](#API_AcceptDelegation_RequestSyntax) **   <a name="CODA-AcceptDelegation-request-DelegationArn"></a>
The ARN of the delegation to accept.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

## Response Syntax
<a name="API_AcceptDelegation_ResponseSyntax"></a>

```
{
   "Delegation": {
      "AcceptanceAcknowledgments": [ "string" ],
      "AcceptedAt": number,
      "CreatedAt": number,
      "DelegationArn": "string",
      "Description": "string",
      "ExpiresAt": number,
      "PackageArn": "string",
      "RenewalStatus": "string",
      "RevokedAt": number,
      "Status": "string",
      "StatusReason": "string",
      "Target": { ... },
      "TargetAccountId": "string",
      "UpdatedAt": number
   }
}
```

## Response Elements
<a name="API_AcceptDelegation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Delegation](#API_AcceptDelegation_ResponseSyntax) **   <a name="CODA-AcceptDelegation-response-Delegation"></a>
The updated delegation.
Type: [DelegationTransition](API_DelegationTransition.md) object

## Errors
<a name="API_AcceptDelegation_Errors"></a>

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
<a name="API_AcceptDelegation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/coda-2026-10-07/AcceptDelegation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/AcceptDelegation)
