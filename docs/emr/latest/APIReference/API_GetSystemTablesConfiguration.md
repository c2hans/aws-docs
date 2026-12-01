---
source_url: https://docs.aws.amazon.com/emr/latest/APIReference/API_GetSystemTablesConfiguration.html
---

# GetSystemTablesConfiguration

Returns the system tables configuration of your account in the current Region. For each Amazon EMR platform, the response shows which system tables are enabled, how they are encrypted, and the status of each table. You can request a single platform.

## Request Syntax
<a name="API_GetSystemTablesConfiguration_RequestSyntax"></a>

```
{
   "Platform": "{{string}}"
}
```

## Request Parameters
<a name="API_GetSystemTablesConfiguration_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [Platform](#API_GetSystemTablesConfiguration_RequestSyntax) **   <a name="EMR-GetSystemTablesConfiguration-request-Platform"></a>
The platform to return. If you omit it, the response includes every platform.
Type: String
Valid Values: `EMR_EC2 | EMR_SERVERLESS | EMR_EKS`
Required: No

## Response Syntax
<a name="API_GetSystemTablesConfiguration_ResponseSyntax"></a>

```
{
   "Configurations": [
      {
         "EncryptionConfiguration": {
            "KmsKeyArn": "string"
         },
         "Platform": "string",
         "SystemTables": {
            "Mode": "string"
         },
         "Tables": [
            {
               "Status": "string",
               "StatusReason": "string",
               "TableType": "string"
            }
         ]
      }
   ]
}
```

## Response Elements
<a name="API_GetSystemTablesConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Configurations](#API_GetSystemTablesConfiguration_ResponseSyntax) **   <a name="EMR-GetSystemTablesConfiguration-response-Configurations"></a>
The system tables configuration of every platform, or of the platform that you requested. A platform that has never been configured has a `Mode` of `NONE`, and each of its tables is `DISABLED`.
Type: Array of [SystemTablesConfigurationSummary](API_SystemTablesConfigurationSummary.md) objects
Array Members: Maximum number of 4 items.

## Errors
<a name="API_GetSystemTablesConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this operation.
 ** Message **
The message associated with the exception.
HTTP Status Code: 400

 ** InternalServerException **
This exception occurs when there is an internal failure in the Amazon EMR service.
 ** Message **
The message associated with the exception.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied because of request throttling. Retry the request after a delay.
 ** Message **
The message associated with the exception.
HTTP Status Code: 400

 ** ValidationException **
The request failed because an input parameter is not valid.
 ** Message **
The message associated with the exception.
HTTP Status Code: 400

## See Also
<a name="API_GetSystemTablesConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elasticmapreduce-2009-03-31/GetSystemTablesConfiguration)
