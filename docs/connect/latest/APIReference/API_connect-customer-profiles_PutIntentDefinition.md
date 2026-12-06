---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_PutIntentDefinition.html
---

# PutIntentDefinition

Creates or updates the intent definition for an intent domain in a domain. The intent definition specifies which Predictive Intent types are enabled. Each request replaces the full set of intent configurations, so include every intent type that you want to keep.

To add or remove tags on an existing intent definition, see [TagResource](https://docs.aws.amazon.com/customerprofiles/latest/APIReference/API_TagResource.html)/[UntagResource](https://docs.aws.amazon.com/customerprofiles/latest/APIReference/API_UntagResource.html).

## Request Syntax
<a name="API_connect-customer-profiles_PutIntentDefinition_RequestSyntax"></a>

```
PUT /domains/{{DomainName}}/intents/{{IntentDomain}} HTTP/1.1
Content-type: application/json

{
   "Intents": [
      { ... }
   ],
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_connect-customer-profiles_PutIntentDefinition_RequestParameters"></a>

The request uses the following URI parameters.

 ** [DomainName](#API_connect-customer-profiles_PutIntentDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-request-uri-DomainName"></a>
The unique name of the Customer Profiles domain.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[a-zA-Z0-9_-]+$`
Required: Yes

 ** [IntentDomain](#API_connect-customer-profiles_PutIntentDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-request-uri-IntentDomain"></a>
The intent domain of the intent definition. The only supported value is `DEFAULT`.
Valid Values: `DEFAULT`
Required: Yes

## Request Body
<a name="API_connect-customer-profiles_PutIntentDefinition_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Intents](#API_connect-customer-profiles_PutIntentDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-request-Intents"></a>
A list of intent configurations. Each entry configures one intent type, and each intent type can appear at most once. At least one intent type must be enabled.
Type: Array of [IntentConfig](API_connect-customer-profiles_IntentConfig.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.
Required: Yes

 ** [Tags](#API_connect-customer-profiles_PutIntentDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-request-Tags"></a>
The tags used to organize, track, or control access for this resource. You can specify tags only when you create the intent definition. If you specify tags when you update an existing intent definition, the operation returns a `BadRequestException`.
Type: String to string map
Map Entries: Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `^(?!aws:)[a-zA-Z+-=._:/]+$`
Value Length Constraints: Maximum length of 256.
Required: No

## Response Syntax
<a name="API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "CreatedAt": number,
   "DomainName": "string",
   "IntentDefinitionArn": "string",
   "IntentDomain": "string",
   "Intents": [
      { ... }
   ],
   "LastUpdatedAt": number,
   "Tags": {
      "string" : "string"
   }
}
```

## Response Elements
<a name="API_connect-customer-profiles_PutIntentDefinition_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CreatedAt](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-CreatedAt"></a>
The timestamp of when the intent definition was created.
Type: Timestamp

 ** [DomainName](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-DomainName"></a>
The unique name of the Customer Profiles domain.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[a-zA-Z0-9_-]+$`

 ** [IntentDefinitionArn](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-IntentDefinitionArn"></a>
The Amazon Resource Name of the intent definition.
Type: String
Pattern: `arn:([a-z\d-]+):profile:.*:.*:.+`

 ** [IntentDomain](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-IntentDomain"></a>
The intent domain of the intent definition.
Type: String
Valid Values: `DEFAULT`

 ** [Intents](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-Intents"></a>
The intent configurations of the intent definition.
Type: Array of [IntentConfig](API_connect-customer-profiles_IntentConfig.md) objects
Array Members: Minimum number of 1 item. Maximum number of 20 items.

 ** [LastUpdatedAt](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-LastUpdatedAt"></a>
The timestamp of when the intent definition was most recently updated.
Type: Timestamp

 ** [Tags](#API_connect-customer-profiles_PutIntentDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_PutIntentDefinition-response-Tags"></a>
The tags used to organize, track, or control access for this resource.
Type: String to string map
Map Entries: Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `^(?!aws:)[a-zA-Z+-=._:/]+$`
Value Length Constraints: Maximum length of 256.

## Errors
<a name="API_connect-customer-profiles_PutIntentDefinition_Errors"></a>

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
<a name="API_connect-customer-profiles_PutIntentDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/customer-profiles-2020-08-15/PutIntentDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/PutIntentDefinition)
