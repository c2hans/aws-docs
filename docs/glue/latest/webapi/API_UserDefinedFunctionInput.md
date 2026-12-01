---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_UserDefinedFunctionInput.html
---

# UserDefinedFunctionInput

A structure used to create or update a user-defined function.

## Contents
<a name="API_UserDefinedFunctionInput_Contents"></a>

 ** ArtifactLocation **   <a name="Glue-Type-UserDefinedFunctionInput-ArtifactLocation"></a>
The Amazon S3 location that contains the function's artifacts. Required when `GovernanceMode` is `LAKE_FORMATION`. You must register the location with AWS Lake Formation, and every resource URI must be under this location.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*`
Required: No

 ** ClassName **   <a name="Glue-Type-UserDefinedFunctionInput-ClassName"></a>
The Java class that contains the function code.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** FunctionName **   <a name="Glue-Type-UserDefinedFunctionInput-FunctionName"></a>
The name of the function.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** FunctionType **   <a name="Glue-Type-UserDefinedFunctionInput-FunctionType"></a>
The type of the function.
Type: String
Valid Values: `REGULAR_FUNCTION | AGGREGATE_FUNCTION | STORED_PROCEDURE`
Required: No

 ** GovernanceMode **   <a name="Glue-Type-UserDefinedFunctionInput-GovernanceMode"></a>
How access to the function is governed. Specify `LAKE_FORMATION` to manage access to the function with AWS Lake Formation permissions. If you don't specify a value, the default is `IAM_ONLY`. You can't change the governance mode after the function is created.
When `GovernanceMode` is `LAKE_FORMATION`:
+ You must be a data lake administrator or have all permissions on the Data Catalog with the grant option.
+ You must have the `DATA_LOCATION_ACCESS` permission on the `ArtifactLocation`, unless you're a data lake administrator.
+ You must specify from 1 to 10 resource URIs, each under the `ArtifactLocation`.
+ You can't rename the function.
Type: String
Valid Values: `IAM_ONLY | LAKE_FORMATION`
Required: No

 ** OwnerName **   <a name="Glue-Type-UserDefinedFunctionInput-OwnerName"></a>
The owner of the function.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** OwnerType **   <a name="Glue-Type-UserDefinedFunctionInput-OwnerType"></a>
The owner type.
Type: String
Valid Values: `USER | ROLE | GROUP`
Required: No

 ** ResourceUris **   <a name="Glue-Type-UserDefinedFunctionInput-ResourceUris"></a>
The resource URIs for the function.
Type: Array of [ResourceUri](API_ResourceUri.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: No

## See Also
<a name="API_UserDefinedFunctionInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/UserDefinedFunctionInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/UserDefinedFunctionInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/UserDefinedFunctionInput)
