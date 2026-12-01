---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_BatchGetModel.html
---

# BatchGetModel

Describes the specified models from the supported model catalog.

## Request Syntax
<a name="API_BatchGetModel_RequestSyntax"></a>

```
{
   "ModelIds": [ "{{string}}" ]
}
```

## Request Parameters
<a name="API_BatchGetModel_RequestParameters"></a>

The request accepts the following data in JSON format.

 ** [ModelIds](#API_BatchGetModel_RequestSyntax) **   <a name="WorkSpaces-BatchGetModel-request-ModelIds"></a>
The identifiers of the models to describe. If you specify an identifier more than once, the response includes it only once.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[a-z0-9][a-z0-9._:-]*$`
Required: Yes

## Response Syntax
<a name="API_BatchGetModel_ResponseSyntax"></a>

```
{
   "Errors": [
      {
         "ErrorCode": "string",
         "Message": "string",
         "ModelId": "string"
      }
   ],
   "Models": [
      {
         "ModelId": "string",
         "Name": "string"
      }
   ]
}
```

## Response Elements
<a name="API_BatchGetModel_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Errors](#API_BatchGetModel_ResponseSyntax) **   <a name="WorkSpaces-BatchGetModel-response-Errors"></a>
The identifiers that the service couldn't return, with the reason for each.
Type: Array of [ModelError](API_ModelError.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [Models](#API_BatchGetModel_ResponseSyntax) **   <a name="WorkSpaces-BatchGetModel-response-Models"></a>
The models.
Type: Array of [Model](API_Model.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

## Errors
<a name="API_BatchGetModel_Errors"></a>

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
<a name="API_BatchGetModel_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/workspaces-2015-04-08/BatchGetModel)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/BatchGetModel)
