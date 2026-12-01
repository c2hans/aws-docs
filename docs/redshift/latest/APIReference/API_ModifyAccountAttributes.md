---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_ModifyAccountAttributes.html
---

# ModifyAccountAttributes

Modifies the account-level settings for Amazon Redshift in the current AWS Region. Account-level settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them.

## Request Parameters
<a name="API_ModifyAccountAttributes_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** IdentityConfiguration **
The identity configuration to apply to the account.
Type: [AccountIdentityConfiguration](API_AccountIdentityConfiguration.md) object
Required: No

## Response Elements
<a name="API_ModifyAccountAttributes_ResponseElements"></a>

The following element is returned by the service.

 ** IdentityConfiguration **
The account's identity configuration after the change.
Type: [AccountIdentityConfiguration](API_AccountIdentityConfiguration.md) object

## Errors
<a name="API_ModifyAccountAttributes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** UnauthorizedOperation **
Your account is not authorized to perform the requested operation.
HTTP Status Code: 400

 ** UnsupportedOperation **
The requested operation isn't supported.
HTTP Status Code: 400

## Examples
<a name="API_ModifyAccountAttributes_Examples"></a>

### Example
<a name="API_ModifyAccountAttributes_Example_1"></a>

This example illustrates one usage of ModifyAccountAttributes.

#### Sample Request
<a name="API_ModifyAccountAttributes_Example_1_Request"></a>

```
https://redshift.us-east-2.amazonaws.com/
       ?Action=ModifyAccountAttributes
&IdentityConfiguration.IdentityFederation.Mode=FEDERATED_WITH_GROUPS
&IdentityConfiguration.SystemRolesFederation.Roles.SystemRoleName.1=sys:monitor
&IdentityConfiguration.SystemRolesFederation.Roles.SystemRoleName.2=sys:operator
&SignatureMethod=HmacSHA256&SignatureVersion=4
&Version=2012-12-01
&X-Amz-Algorithm=AWS4-HMAC-SHA256
&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE/20190817/us-east-2/redshift/aws4_request
&X-Amz-Date=20190825T160000Z
&X-Amz-SignedHeaders=content-type;host;user-agent;x-amz-content-sha256;x-amz-date
&X-Amz-Signature=0aa1234bb5cc678ddddd901ee2ff3aa45678b90c12d345e6ff789012345a6b7b
```

#### Sample Response
<a name="API_ModifyAccountAttributes_Example_1_Response"></a>

```
<ModifyAccountAttributesResponse xmlns="http://redshift.amazonaws.com/doc/2012-12-01/">
  <ModifyAccountAttributesResult>
    <IdentityConfiguration>
      <SystemRolesFederation>
        <Roles>
          <SystemRoleName>sys:monitor</SystemRoleName>
          <SystemRoleName>sys:operator</SystemRoleName>
        </Roles>
      </SystemRolesFederation>
      <IdentityFederation>
        <Mode>FEDERATED_WITH_GROUPS</Mode>
      </IdentityFederation>
    </IdentityConfiguration>
  </ModifyAccountAttributesResult>
  <ResponseMetadata>
    <RequestId>bf760186-c019-4305-8776-e9ec6d3b68f4</RequestId>
  </ResponseMetadata>
</ModifyAccountAttributesResponse>
```

## See Also
<a name="API_ModifyAccountAttributes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-2012-12-01/ModifyAccountAttributes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/ModifyAccountAttributes)
