---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AccountModel.html
---

# AccountModel

Describes a model on your account's model list.

## Contents
<a name="API_AccountModel_Contents"></a>

 ** ModelId **   <a name="WorkSpaces-Type-AccountModel-ModelId"></a>
The identifier of the model.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[a-z0-9][a-z0-9._:-]*$`
Required: Yes

 ** Status **   <a name="WorkSpaces-Type-AccountModel-Status"></a>
The status of the model on your account's model list.
Type: String
Valid Values: `ASSOCIATED`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AccountModel-Name"></a>
The name of the model. This field is absent when the model is no longer in the supported model catalog.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## See Also
<a name="API_AccountModel_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AccountModel)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AccountModel)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AccountModel)
