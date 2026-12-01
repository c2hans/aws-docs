---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_App.html
---

# App

A monetizable application. Apps are the top-level resource that own plans, metrics, subscriptions, and usage data.

## Contents
<a name="API_App_Contents"></a>

 ** appId **   <a name="appmonetization-Type-App-appId"></a>
The service-assigned identifier for the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** name **   <a name="appmonetization-Type-App-name"></a>
A human-readable display name for the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** status **   <a name="appmonetization-Type-App-status"></a>
The lifecycle status of the app.
Type: String
Valid Values: `ACTIVE | DELETED`
Required: Yes

 ** arn **   <a name="appmonetization-Type-App-arn"></a>
The resource ARN of this app.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):.+:.+:.+:.+`
Required: No

 ** createdAt **   <a name="appmonetization-Type-App-createdAt"></a>
The time the app was created.
Type: Timestamp
Required: No

 ** description **   <a name="appmonetization-Type-App-description"></a>
A longer description of what the app does.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `([^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?)?`
Required: No

## See Also
<a name="API_App_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/App)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/App)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/App)
