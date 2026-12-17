---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_SessionContextMapping.html
---

# SessionContextMapping

Maps operator attributes to value expressions. IAM CODA uses the mapping to set the operator context keys of each grant context that the IssueGrantContext operation of IAM CODA Access returns: `aws:CodaOperator`, `aws:CodaOperatorEntity`, `aws:CodaOperatorDepartment`, and `aws:CodaOperatorTeam`. You can use these keys in IAM policy conditions. They are not session tags, and they are not present in sessions that a capability provider obtains through IAM CODA Capability. If `Operator` or `OperatorEntity` cannot be resolved, that operation fails with `ValidationException`. If a resolved value is longer than 256 characters or contains characters that are not allowed, it fails with `AccessDeniedException`.

## Contents
<a name="API_SessionContextMapping_Contents"></a>

 ** Operator **   <a name="CODA-Type-SessionContextMapping-Operator"></a>
The value expression for the operator, which sets `aws:CodaOperator`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+`
Required: Yes

 ** OperatorEntity **   <a name="CODA-Type-SessionContextMapping-OperatorEntity"></a>
The value expression for the operator entity, which sets `aws:CodaOperatorEntity`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+`
Required: Yes

 ** OperatorDepartment **   <a name="CODA-Type-SessionContextMapping-OperatorDepartment"></a>
The value expression for the operator department, which sets `aws:CodaOperatorDepartment`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+`
Required: No

 ** OperatorTeam **   <a name="CODA-Type-SessionContextMapping-OperatorTeam"></a>
The value expression for the operator team, which sets `aws:CodaOperatorTeam`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@${},']+`
Required: No

## See Also
<a name="API_SessionContextMapping_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/SessionContextMapping)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/SessionContextMapping)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/SessionContextMapping)
