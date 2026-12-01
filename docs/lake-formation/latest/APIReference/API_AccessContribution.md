---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_AccessContribution.html
---

# AccessContribution

A permission that contributed to a principal's access.

## Contents
<a name="API_AccessContribution_Contents"></a>

 ** Actions **   <a name="lakeformation-Type-AccessContribution-Actions"></a>
The permissions that contributed to the principal's access.
Type: Array of strings
Valid Values: `ALL | SELECT | ALTER | DROP | DELETE | INSERT | DESCRIBE | CREATE_DATABASE | CREATE_TABLE | DATA_LOCATION_ACCESS | CREATE_LF_TAG | ASSOCIATE | GRANT_WITH_LF_TAG_EXPRESSION | CREATE_LF_TAG_EXPRESSION | CREATE_CATALOG | SUPER_USER | EXECUTE`
Required: No

 ** Condition **   <a name="lakeformation-Type-AccessContribution-Condition"></a>
The condition of the permission.
Type: [Condition](API_Condition.md) object
Required: No

 ** IssuingSource **   <a name="lakeformation-Type-AccessContribution-IssuingSource"></a>
How the permission applies to the principal, for example `Explicitly Granted` or `Data Lake Administrator`.
Type: String
Required: No

 ** Principal **   <a name="lakeformation-Type-AccessContribution-Principal"></a>
The principal that the permission was granted to.
Type: [DataLakePrincipal](API_DataLakePrincipal.md) object
Required: No

 ** Resource **   <a name="lakeformation-Type-AccessContribution-Resource"></a>
The resource that the permission was granted on.
Type: [Resource](API_Resource.md) object
Required: No

## See Also
<a name="API_AccessContribution_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/AccessContribution)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/AccessContribution)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/AccessContribution)
