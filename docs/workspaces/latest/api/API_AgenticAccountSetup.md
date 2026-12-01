---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticAccountSetup.html
---

# AgenticAccountSetup

Describes the agentic setup of your account in a Region.

## Contents
<a name="API_AgenticAccountSetup_Contents"></a>

 ** Status **   <a name="WorkSpaces-Type-AgenticAccountSetup-Status"></a>
The status of the account setup. The service doesn't currently return `FAILED`, `UPDATING`, or `UPDATE_FAILED`.
Type: String
Valid Values: `NOT_SET_UP | SETTING_UP | READY | SETUP_FAILED | FAILED | UPDATING | UPDATE_FAILED`
Required: Yes

 ** ErrorCode **   <a name="WorkSpaces-Type-AgenticAccountSetup-ErrorCode"></a>
The reason that the setup failed. This field is returned only when the status is `SETUP_FAILED`. The service can add values, so make sure that your code handles values that aren't in the list of valid values.
Type: String
Valid Values: `INFERENCE_PROVIDER_ACCESS_DENIED | GATEWAY_FAILED | ROLE_NOT_ASSUMABLE | INSUFFICIENT_CAPACITY | UNKNOWN | INTERNAL_ERROR`
Required: No

 ** ErrorMessage **   <a name="WorkSpaces-Type-AgenticAccountSetup-ErrorMessage"></a>
A description of why the setup failed. This field is returned whenever `ErrorCode` is returned.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_AgenticAccountSetup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticAccountSetup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticAccountSetup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticAccountSetup)
