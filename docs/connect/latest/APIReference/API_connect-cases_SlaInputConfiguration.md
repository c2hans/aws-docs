---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-cases_SlaInputConfiguration.html
---

# SlaInputConfiguration

Represents the input configuration of an SLA being created.

## Contents
<a name="API_connect-cases_SlaInputConfiguration_Contents"></a>

 ** name **   <a name="connect-Type-connect-cases_SlaInputConfiguration-name"></a>
Name of an SLA.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Pattern: `.*[\S]`
Required: Yes

 ** targetSlaMinutes **   <a name="connect-Type-connect-cases_SlaInputConfiguration-targetSlaMinutes"></a>
Target duration in minutes within which an SLA should be completed.
Type: Long
Valid Range: Minimum value of 1. Maximum value of 1051200.
Required: Yes

 ** type **   <a name="connect-Type-connect-cases_SlaInputConfiguration-type"></a>
Type of SLA.
Type: String
Valid Values: `CaseField`
Required: Yes

 ** fieldId **   <a name="connect-Type-connect-cases_SlaInputConfiguration-fieldId"></a>
Unique identifier of the case field that the SLA tracks. The field must be a single-select field, such as the system `status` field or a custom single-select field.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Required: No

 ** fieldName **   <a name="connect-Type-connect-cases_SlaInputConfiguration-fieldName"></a>
The name of the field that the SLA tracks. You can provide `fieldName` instead of `fieldId`, but not both.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `.*[\S]`
Required: No

 ** targetFieldValues **   <a name="connect-Type-connect-cases_SlaInputConfiguration-targetFieldValues"></a>
Represents a list of target field values for the fieldId specified in SlaInputConfiguration. The SLA is considered met if any one of these target field values matches the actual field value. You can specify up to 50 values. Each value must be an option of the field.
Type: Array of [FieldValueUnion](API_connect-cases_FieldValueUnion.md) objects
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Required: No

## See Also
<a name="API_connect-cases_SlaInputConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connectcases-2022-10-03/SlaInputConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connectcases-2022-10-03/SlaInputConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connectcases-2022-10-03/SlaInputConfiguration)
