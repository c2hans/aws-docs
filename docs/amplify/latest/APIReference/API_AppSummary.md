---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppSummary.html
---

# AppSummary

Summary information for an Amplify Gen 3 app.

## Contents
<a name="API_AppSummary_Contents"></a>

 ** AppArn **   <a name="amplifygen3-Type-AppSummary-AppArn"></a>
The Amazon Resource Name (ARN) of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** AppName **   <a name="amplifygen3-Type-AppSummary-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** CreatedAt **   <a name="amplifygen3-Type-AppSummary-CreatedAt"></a>
The time at which the app was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** SourceConfig **   <a name="amplifygen3-Type-AppSummary-SourceConfig"></a>
The source configuration for the app.
Type: [AppSourceConfig](API_AppSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** UpdatedAt **   <a name="amplifygen3-Type-AppSummary-UpdatedAt"></a>
The time at which the app was last updated. The value is in ISO-8601 format.
Type: Timestamp
Required: No

## See Also
<a name="API_AppSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppSummary)
