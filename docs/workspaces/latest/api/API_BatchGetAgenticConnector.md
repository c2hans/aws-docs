---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_BatchGetAgenticConnector.html
---

# BatchGetAgenticConnector

Describes the specified agentic connectors.

## Request Syntax
<a name="API_BatchGetAgenticConnector_RequestSyntax"></a>

```
{
   "AgenticConnectorIds": [ "{{string}}" ]
}
```

## Request Parameters
<a name="API_BatchGetAgenticConnector_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [AgenticConnectorIds](#API_BatchGetAgenticConnector_RequestSyntax) **   <a name="WorkSpaces-BatchGetAgenticConnector-request-AgenticConnectorIds"></a>
The identifiers of the connectors to describe. If you specify an identifier more than once, the response includes it only once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: Yes

## Response Syntax
<a name="API_BatchGetAgenticConnector_ResponseSyntax"></a>

```
{
   "Connectors": [
      {
         "ActivationStatus": "string",
         "AllowedTools": [ "string" ],
         "ApiKeySecretArn": "string",
         "Args": [ "string" ],
         "AuthType": "string",
         "BlockedTools": [ "string" ],
         "Command": "string",
         "CreatedAt": number,
         "Description": "string",
         "Id": "string",
         "Name": "string",
         "OAuthConfig": {
            "AuthorizationUrl": "string",
            "ClientId": "string",
            "ClientSecretArn": "string",
            "Scopes": [ "string" ],
            "TokenUrl": "string"
         },
         "ServerType": "string",
         "UpdatedAt": number,
         "Url": "string"
      }
   ],
   "Errors": [
      {
         "AgenticConnectorId": "string",
         "ErrorCode": "string",
         "Message": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BatchGetAgenticConnector_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Connectors](#API_BatchGetAgenticConnector_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticConnector-response-Connectors"></a>
The connectors.
Type: Array of [AgenticConnector](API_AgenticConnector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

 ** [Errors](#API_BatchGetAgenticConnector_ResponseSyntax) **   <a name="WorkSpaces-BatchGetAgenticConnector-response-Errors"></a>
The identifiers that the service couldn't return, with the reason for each.
Type: Array of [AgenticConnectorError](API_AgenticConnectorError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

## Errors
<a name="API_BatchGetAgenticConnector_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The user is not authorized to access a resource.
HTTP Status Code: 400

 ** ThrottlingException **
The request was throttled. Retry the request with exponential backoff.
 ** message **
The exception error message.
HTTP Status Code: 400

 ** ValidationException **
Your request failed validation. Check the error message for the parameter that isn't valid.
HTTP Status Code: 400

## See Also
<a name="API_BatchGetAgenticConnector_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/BatchGetAgenticConnector)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/BatchGetAgenticConnector)
