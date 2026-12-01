---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_GetExpressConfiguration.html
---

# GetExpressConfiguration

Returns the configuration of Amazon Redshift Serverless with express configuration. The first call in an AWS account and AWS Region activates Amazon Redshift Serverless with express configuration in that Region. To use this operation, you must have the `redshift-serverless:GetExpressConfiguration` permission, and the `iam:CreateServiceLinkedRole` permission if the account doesn't already have the Amazon Redshift service-linked role.

## Response Syntax
<a name="API_GetExpressConfiguration_ResponseSyntax"></a>

```
{
   "expressConfiguration": {
      "configParameters": [
         {
            "parameterKey": "string",
            "parameterValue": "string"
         }
      ],
      "dbName": "string",
      "endpoint": {
         "address": "string",
         "port": number,
         "vpcEndpoints": [
            {
               "networkInterfaces": [
                  {
                     "availabilityZone": "string",
                     "ipv6Address": "string",
                     "networkInterfaceId": "string",
                     "privateIpAddress": "string",
                     "subnetId": "string"
                  }
               ],
               "vpcEndpointId": "string",
               "vpcId": "string"
            }
         ]
      },
      "loggingConfiguration": {
         "logExports": [ "string" ],
         "s3TablePublishStatus": {
            "enabledAll": boolean,
            "lastIngestionTimes": {
               "string" : "string"
            },
            "s3TableGranularity": "string",
            "s3TableNamespace": "string",
            "s3Tables": [ "string" ]
         }
      },
      "maxCapacity": number,
      "workgroupArn": "string",
      "workgroupName": "string"
   }
}
```

## Response Elements
<a name="API_GetExpressConfiguration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [expressConfiguration](#API_GetExpressConfiguration_ResponseSyntax) **   <a name="redshiftserverless-GetExpressConfiguration-response-expressConfiguration"></a>
The configuration of Amazon Redshift Serverless with express configuration.
Type: [ExpressConfiguration](API_ExpressConfiguration.md) object

## Errors
<a name="API_GetExpressConfiguration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 400

 ** ConflictException **
The submitted action has conflicts.
HTTP Status Code: 400

 ** InternalServerException **
The request processing has failed because of an unknown error, exception or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource could not be found.
 ** resourceName **
The name of the resource that could not be found.
HTTP Status Code: 400

 ** ValidationException **
The input failed to satisfy the constraints specified by an AWS service.
HTTP Status Code: 400

## See Also
<a name="API_GetExpressConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-serverless-2021-04-21/GetExpressConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/GetExpressConfiguration)
