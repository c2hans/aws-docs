---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ListPlanViolations.html
---

# ListPlanViolations

Lists the Amplify feature and limit violations that prevent an account from changing flat rate plans. An empty list means the account already fits the target plan. If you allow the ListPlanViolations permission for your account, any requestor can see all Amplify resource names that violate a downgrade from all Regions.

This operation doesn't return violations for bundled resources, such as AWS WAF resources. The Amplify console shows those violations only when you change your plan.

## Request Syntax
<a name="API_ListPlanViolations_RequestSyntax"></a>

```
GET /violations?maxResults={{MaxResults}}&nextToken={{NextToken}}&targetPlan={{TargetPlan}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListPlanViolations_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListPlanViolations_RequestSyntax) **   <a name="amplifygen3-ListPlanViolations-request-uri-MaxResults"></a>
The maximum number of violations to return in one page.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [NextToken](#API_ListPlanViolations_RequestSyntax) **   <a name="amplifygen3-ListPlanViolations-request-uri-NextToken"></a>
A pagination token returned from a previous request.
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [TargetPlan](#API_ListPlanViolations_RequestSyntax) **   <a name="amplifygen3-ListPlanViolations-request-uri-TargetPlan"></a>
The plan to check the account's resources against.
Valid Values: `BASIC | PRO`
Required: Yes

## Request Body
<a name="API_ListPlanViolations_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListPlanViolations_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NextToken": "string",
   "Violations": [
      {
         "AppLimits": [
            {
               "Arn": "string",
               "Current": number,
               "Region": "string",
               "TargetLimit": number
            }
         ],
         "Code": "string",
         "Message": "string",
         "RegionLimits": [
            {
               "Current": number,
               "Region": "string",
               "TargetLimit": number
            }
         ],
         "Resources": [
            {
               "Arn": "string"
            }
         ]
      }
   ]
}
```

## Response Elements
<a name="API_ListPlanViolations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NextToken](#API_ListPlanViolations_ResponseSyntax) **   <a name="amplifygen3-ListPlanViolations-response-NextToken"></a>
A pagination token to retrieve the next page of results. Absent on the last page.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [Violations](#API_ListPlanViolations_ResponseSyntax) **   <a name="amplifygen3-ListPlanViolations-response-Violations"></a>
The reasons the account's resources do not fit the target plan. Empty when the account fits the target plan
Type: Array of [PlanViolation](API_PlanViolation.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.

## Errors
<a name="API_ListPlanViolations_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied because the request rate exceeds the allowed limit.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that caused the throttling.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters or is otherwise malformed.
 ** message **
A message that describes the error.
HTTP Status Code: 400

## See Also
<a name="API_ListPlanViolations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ListPlanViolations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ListPlanViolations)
