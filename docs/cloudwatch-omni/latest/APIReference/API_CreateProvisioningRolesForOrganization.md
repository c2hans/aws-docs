---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateProvisioningRolesForOrganization.html
---

# CreateProvisioningRolesForOrganization

Creates the IAM roles that an organization member account needs before a space can be set up in it: the provisioning role, the space data access role, and the dataset integration role. It also creates an AgentCore evaluation role when `agentCoreEvaluationRoleConfiguration` is set. The provisioning role is reused when it already exists in the target account. The other roles are created once per `clientToken`: retrying with the same token and input returns the same roles.

The caller must be the organization's management account or a delegated administrator with an access grant on the organization domain. The target account must be an active member of the same organization as the domain, and must not be the management account.

Fails with ServiceQuotaExceededException when the target member account already has the maximum number of roles of a type the call creates, or has reached an IAM quota.

## Request Parameters
<a name="API_CreateProvisioningRolesForOrganization_RequestParameters"></a>

 ** agentCoreEvaluationRoleConfiguration **
Settings for the AgentCore evaluation role. Omit this to create none.
Type: [AgentCoreEvaluationRoleConfiguration](API_AgentCoreEvaluationRoleConfiguration.md) object
Required: No

 ** clientToken **
A unique token that makes retries create a single set of roles. Reusing a token with different input is an error. A concurrent request with the same token returns a ConflictException and can be retried.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[!-~]+`
Required: No

 ** domainId **
The ID of the organization domain.
Type: String
Pattern: `d-[0-9a-z]{1,25}`
Required: Yes

 ** spaceDataAccessRoleConfiguration **
Settings for the space data access role, which is always created. Omit for the default: only CloudWatchOmniSpaceAccessPolicy is attached.
Type: [SpaceDataAccessRoleConfiguration](API_SpaceDataAccessRoleConfiguration.md) object
Required: No

 ** targetAccountId **
The ID of the member account to create the roles in.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

## Response Elements
<a name="API_CreateProvisioningRolesForOrganization_ResponseElements"></a>

The following elements are returned by the service.

 ** agentCoreEvaluationRole **
The AgentCore evaluation role in the target account, for the service's Region. Present only when `agentCoreEvaluationRoleConfiguration` is set.
Type: [AgentCoreEvaluationRole](API_AgentCoreEvaluationRole.md) object

 ** datasetIntegrationRole **
The dataset integration role in the target account.
Type: [DatasetIntegrationRole](API_DatasetIntegrationRole.md) object

 ** provisioningRole **
The provisioning role in the target account.
Type: [ProvisioningRole](API_ProvisioningRole.md) object

 ** spaceDataAccessRole **
The space data access role in the target account.
Type: [SpaceDataAccessRole](API_SpaceDataAccessRole.md) object

## Errors
<a name="API_CreateProvisioningRolesForOrganization_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** ConflictException **
The operation could not be completed because of a conflict with the current state of the resource.
 ** conflictType **
The type of conflict that caused the request to fail. Not always present.
 ** errorCode **
The error code associated with the conflict. Not always present.
 ** message **
A human-readable description of the conflict.
 ** resourceId **
The identifier of the resource that is in conflict. Not always present.
 ** resourceType **
The type of the resource that is in conflict. Not always present.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource does not exist.
 ** errorCode **
The error code associated with the failure.
 ** resourceId **
The identifier of the resource that could not be found. Not always present.
 ** resourceType **
The type of the resource that could not be found. Not always present.
HTTP Status Code: 404

 ** ServiceQuotaExceededException **
A service quota was exceeded.
HTTP Status Code: 402

 ** ThrottlingException **
The request was throttled due to exceeding the allowed request rate.
 ** retryAfterSeconds **
The number of seconds to wait before retrying the request. Not always present.
HTTP Status Code: 429

 ** ValidationException **
A parameter is specified incorrectly.
 ** errorCode **
The error code associated with the validation failure.
HTTP Status Code: 400

## Examples
<a name="API_CreateProvisioningRolesForOrganization_Examples"></a>

### Create the default provisioning role and other roles required to set up an Omni space and enable dataset forwarding in a member account
<a name="API_CreateProvisioningRolesForOrganization_Example_1"></a>

The following example creates the provisioning role, the space data access role, the dataset integration role, and an AgentCore evaluation role in an organization member account. CloudWatchOmniSpaceAccessPolicy is always attached to the space data access role and is not configurable; the example also attaches the optional model inference, DevOps agent, and AWS integration policies to it. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_CreateProvisioningRolesForOrganization_Example_1_Request"></a>

```
{
  "agentCoreEvaluationRoleConfiguration": {},
  "domainId": "d-1a2b3c4d5e",
  "spaceDataAccessRoleConfiguration": {
    "includePolicies": [
      "MODEL_INFERENCE",
      "DEVOPS_AGENT",
      "AWS_INTEGRATION"
    ]
  },
  "targetAccountId": "123456789012"
}
```

#### Sample Response
<a name="API_CreateProvisioningRolesForOrganization_Example_1_Response"></a>

```
{
  "agentCoreEvaluationRole": {
    "arn": "arn:aws:iam::123456789012:role/service-role/AgentCoreEvaluationRole-Org-us-east-1-1767225600123"
  },
  "datasetIntegrationRole": {
    "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniDatasetIntegrationRole-Org-1767225600123"
  },
  "provisioningRole": {
    "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniProvisioningRole"
  },
  "spaceDataAccessRole": {
    "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniSpaceDataAccessRole-Org-1767225600123"
  }
}
```

## See Also
<a name="API_CreateProvisioningRolesForOrganization_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CreateProvisioningRolesForOrganization)
