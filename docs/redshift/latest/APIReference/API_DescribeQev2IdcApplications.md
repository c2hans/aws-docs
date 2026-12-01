---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_DescribeQev2IdcApplications.html
---

# DescribeQev2IdcApplications

Lists the Amazon Redshift Query Editor (QEV2) IAM Identity Center applications. To retrieve additional results, use the MaxRecords and Marker parameters.

## Request Parameters
<a name="API_DescribeQev2IdcApplications_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** Marker **
A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** MaxRecords **
The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in a marker field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.
Type: Integer
Required: No

 ** Qev2IdcApplicationArn **
The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) application that integrates with IAM Identity Center.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

## Response Elements
<a name="API_DescribeQev2IdcApplications_ResponseElements"></a>

The following elements are returned by the service.

 ** Marker **
A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request.
Type: String
Length Constraints: Maximum length of 2147483647.

 **Qev2IdcApplications.member.N**
The list of Amazon Redshift Query Editor (QEV2) IAM Identity Center applications.
Type: Array of [Qev2IdcApplication](API_Qev2IdcApplication.md) objects

## Errors
<a name="API_DescribeQev2IdcApplications_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DependentServiceAccessDenied **
A dependent service denied access for the integration.
HTTP Status Code: 403

 ** DependentServiceUnavailableFault **
Your request cannot be completed because a dependent internal service is temporarily unavailable. Wait 30 to 60 seconds and try again.
HTTP Status Code: 400

 ** Qev2IdcApplicationNotExists **
The specified Amazon Redshift Query Editor (QEV2) IAM Identity Center application doesn't exist. Verify that the application ARN is correct and that the application exists in this Region.
HTTP Status Code: 404

 ** UnsupportedOperation **
The requested operation isn't supported.
HTTP Status Code: 400

## See Also
<a name="API_DescribeQev2IdcApplications_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-2012-12-01/DescribeQev2IdcApplications)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/DescribeQev2IdcApplications)
