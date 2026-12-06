---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_BatchGetIntentForProfile.html
---

# BatchGetIntentForProfile

Returns intents for a profile. Predictive Intent analyzes the recent web clickstream activity of the profile to generate the requested intents. The profile is identified using a search key, which consists of a `KeyName` and a `KeyValues` list.

The search key must match exactly one profile. If no profile matches the search key, the operation returns a `ResourceNotFoundException`. If more than one profile matches the search key, the operation returns a `BadRequestException`.

The operation supports partial success. Intents that can't be generated, for example because the intent type isn't enabled in the intent definition or the profile doesn't have enough recent activity, are returned in `Errors`.

## Request Syntax
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax"></a>

```
POST /domains/{{DomainName}}/intents/{{IntentDomain}}/batch-get-for-profile HTTP/1.1
Content-type: application/json

{
   "Intents": [ "{{string}}" ],
   "KeyName": "{{string}}",
   "KeyValues": [ "{{string}}" ]
}
```

## URI Request Parameters
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_RequestParameters"></a>

The request uses the following URI parameters.

 ** [DomainName](#API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-request-uri-DomainName"></a>
The unique name of the Customer Profiles domain.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[a-zA-Z0-9_-]+$`
Required: Yes

 ** [IntentDomain](#API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-request-uri-IntentDomain"></a>
The intent domain of the intent definition. The only supported value is `DEFAULT`.
Valid Values: `DEFAULT`
Required: Yes

## Request Body
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Intents](#API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-request-Intents"></a>
A list of intent types to generate. Intent types that aren't enabled in the intent definition are returned in `Errors` with the `INTENT_NOT_ENABLED` error code.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Valid Values: `PRICE_SENSITIVITY | WEB_SESSION_SUMMARY | UPGRADE_UPSELL_PROPENSITY | LAST_SEARCH_INTENT`
Required: Yes

 ** [KeyName](#API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-request-KeyName"></a>
A searchable identifier of a customer profile. You can use a predefined key, such as `_profileId`, `_phone`, or `_email`, or a custom-defined key. For more information, see [Key definitions in Customer Profiles object type mappings](https://docs.aws.amazon.com/connect/latest/adminguide/mapping-key-definitions.html#object-type-mapping-default-search-keys).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9_-]+`
Required: Yes

 ** [KeyValues](#API_connect-customer-profiles_BatchGetIntentForProfile_RequestSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-request-KeyValues"></a>
A list of key values. Provide one value for each field of the search key.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

## Response Syntax
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Errors": [
      {
         "Code": "string",
         "IntentType": "string",
         "Message": "string"
      }
   ],
   "Intents": [
      {
         "IntentType": "string",
         "Summary": "string",
         "Value": "string"
      }
   ]
}
```

## Response Elements
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Errors](#API_connect-customer-profiles_BatchGetIntentForProfile_ResponseSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-response-Errors"></a>
A list of errors for the requested intent types that couldn't be generated. The list is empty if every requested intent was generated.
Type: Array of [IntentError](API_connect-customer-profiles_IntentError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [Intents](#API_connect-customer-profiles_BatchGetIntentForProfile_ResponseSyntax) **   <a name="connect-connect-customer-profiles_BatchGetIntentForProfile-response-Intents"></a>
A list of the intents that were generated. The list is empty if no intent could be generated.
Type: Array of [IntentResult](API_connect-customer-profiles_IntentResult.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

## Errors
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_Errors"></a>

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

 ** ResourceNotFoundException **
The requested resource does not exist, or access was denied.
HTTP Status Code: 404

 ** ThrottlingException **
You exceeded the maximum number of requests.
HTTP Status Code: 429

## See Also
<a name="API_connect-customer-profiles_BatchGetIntentForProfile_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/customer-profiles-2020-08-15/BatchGetIntentForProfile)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/BatchGetIntentForProfile)
