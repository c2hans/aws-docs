---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AssociateCurationPolicy.html
---

# AssociateCurationPolicy

Associates a curation policy with an agent context. The agent context enforces the policy's latest published version, including versions published later. Returns the association.

## Request Parameters
<a name="API_AssociateCurationPolicy_RequestParameters"></a>

 ** agentContextId **
The agent context, by its ID or ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** curationPolicyId **
The ID of the curation policy to associate with the agent context. If the policy doesn't exist in your account, the request fails with `ResourceNotFoundException`. If it was deleted, the request fails with `ConflictException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

## Response Elements
<a name="API_AssociateCurationPolicy_ResponseElements"></a>

The following elements are returned by the service.

 ** agentContextId **
The agent context's ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`

 ** curationPolicyId **
The ID of the curation policy that is associated with the agent context.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`

## Errors
<a name="API_AssociateCurationPolicy_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.
 ** message **
A message that describes the error.
 ** resourceId **
The ID of the resource that caused the conflict. When several resources caused it, a comma-separated list of their IDs.
 ** resourceType **
The type of the resource that caused the conflict.
Valid values:
+  `agent-context` - An agent context.
+  `connection` - A connection.
+  `curation-policy` - A curation policy.
+  `evaluation` - Reserved for future use.
+  `ontology` - An ontology.
+  `ontology-induction` - An ontology induction.
+  `resource-policy` - A resource-based policy.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal error. Retry the request.
 ** message **
A message that describes the error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.
 ** message **
A message that describes the error.
 ** resourceId **
The ID of the resource that was not found.
 ** resourceType **
The type of the resource that wasn't found.
Valid values:
+  `agent-context` - An agent context.
+  `connection` - A connection.
+  `curation-policy` - A curation policy.
+  `evaluation` - Reserved for future use.
+  `ontology` - An ontology.
+  `ontology-induction` - An ontology induction.
+  `resource-policy` - A resource-based policy.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because it exceeded a request rate quota. Wait, then retry the request.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the quota that throttled the request.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request, if AWS Context provides one.
 ** serviceCode **
The code of the service whose quota throttled the request.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.
 ** fieldList **
The fields that failed validation, each with a message that describes why.
 ** message **
A message that describes the error.
 ** reason **
The reason that the input failed validation. Valid values:
+  `unknownOperation` - The operation isn't recognized.
+  `cannotParse` - The request couldn't be parsed.
+  `fieldValidationFailed` - One or more fields failed validation. `fieldList` describes them.
+  `other` - Another reason. `message` describes it.
HTTP Status Code: 400

## See Also
<a name="API_AssociateCurationPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/context-2022-07-26/AssociateCurationPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AssociateCurationPolicy)
