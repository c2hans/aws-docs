---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_RLSContribution.html
---

# RLSContribution

A row-level security policy attached to a principal.

## Contents
<a name="API_RLSContribution_Contents"></a>

 ** Condition **   <a name="lakeformation-Type-RLSContribution-Condition"></a>
The condition of the attachment.
Type: [Condition](API_Condition.md) object
Required: No

 ** IssuingSource **   <a name="lakeformation-Type-RLSContribution-IssuingSource"></a>
How the policy applies to the principal, for example `Explicitly Attached`.
Type: String
Required: No

 ** PolicyName **   <a name="lakeformation-Type-RLSContribution-PolicyName"></a>
The name of the row-level security policy.
Type: String
Required: No

 ** Principal **   <a name="lakeformation-Type-RLSContribution-Principal"></a>
The principal that the policy is attached to.
Type: [DataLakePrincipal](API_DataLakePrincipal.md) object
Required: No

 ** Resource **   <a name="lakeformation-Type-RLSContribution-Resource"></a>
The resource that the policy is attached to.
Type: [Resource](API_Resource.md) object
Required: No

## See Also
<a name="API_RLSContribution_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/RLSContribution)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/RLSContribution)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/RLSContribution)
