---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_ListIntentTypes.html
---

# ListIntentTypes

Returns the Predictive Intent types that you can enable in an intent definition, grouped by intent domain.

## Request Syntax
<a name="API_connect-customer-profiles_ListIntentTypes_RequestSyntax"></a>

```
GET /intent-types?intent-domain={{IntentDomain}}&max-results={{MaxResults}}&next-token={{NextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_connect-customer-profiles_ListIntentTypes_RequestParameters"></a>

The request uses the following URI parameters.

 ** [IntentDomain](#API_connect-customer-profiles_ListIntentTypes_RequestSyntax) **   <a name="connect-connect-customer-profiles_ListIntentTypes-request-uri-IntentDomain"></a>
The intent domain to return intent types for. If you don't specify a value, intent types for all intent domains are returned.
Valid Values: `DEFAULT`

 ** [MaxResults](#API_connect-customer-profiles_ListIntentTypes_RequestSyntax) **   <a name="connect-connect-customer-profiles_ListIntentTypes-request-uri-MaxResults"></a>
The maximum number of results to return per page. The value must be between 10 and 100. The default value is 10.
Valid Range: Minimum value of 10. Maximum value of 100.

 ** [NextToken](#API_connect-customer-profiles_ListIntentTypes_RequestSyntax) **   <a name="connect-connect-customer-profiles_ListIntentTypes-request-uri-NextToken"></a>
The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.
Length Constraints: Minimum length of 1. Maximum length of 1024.

## Request Body
<a name="API_connect-customer-profiles_ListIntentTypes_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_connect-customer-profiles_ListIntentTypes_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Items": [
      {
         "IntentDomain": "string",
         "Types": [
            {
               "Description": "string",
               "IntentType": "string"
            }
         ]
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_connect-customer-profiles_ListIntentTypes_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Items](#API_connect-customer-profiles_ListIntentTypes_ResponseSyntax) **   <a name="connect-connect-customer-profiles_ListIntentTypes-response-Items"></a>
A list of intent types, grouped by intent domain.
Type: Array of [IntentTypeGroup](API_connect-customer-profiles_IntentTypeGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

 ** [NextToken](#API_connect-customer-profiles_ListIntentTypes_ResponseSyntax) **   <a name="connect-connect-customer-profiles_ListIntentTypes-response-NextToken"></a>
If there are additional results, this is the token for the next set of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.

## Errors
<a name="API_connect-customer-profiles_ListIntentTypes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** BadRequestException **
The input you provided is invalid.
HTTP Status Code: 400

 ** InternalServerException **
An internal service error occurred.
HTTP Status Code: 500

 ** ThrottlingException **
You exceeded the maximum number of requests.
HTTP Status Code: 429

## See Also
<a name="API_connect-customer-profiles_ListIntentTypes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/customer-profiles-2020-08-15/ListIntentTypes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/ListIntentTypes)
