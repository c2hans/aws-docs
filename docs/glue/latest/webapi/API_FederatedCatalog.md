---
source_url: https://docs.aws.amazon.com/glue/latest/webapi/API_FederatedCatalog.html
---

# FederatedCatalog

A catalog that points to an entity outside the AWS Glue Data Catalog.

## Contents
<a name="API_FederatedCatalog_Contents"></a>

 ** ConnectionName **   <a name="Glue-Type-FederatedCatalog-ConnectionName"></a>
The name of the connection to an external data source, for example a Redshift-federated catalog.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** ConnectionType **   <a name="Glue-Type-FederatedCatalog-ConnectionType"></a>
The type of connection used to access the federated catalog, specifying the protocol or method for connection to the external data source.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** Identifier **   <a name="Glue-Type-FederatedCatalog-Identifier"></a>
A unique identifier for the federated catalog.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*`
Required: No

 ** SyncConfiguration **   <a name="Glue-Type-FederatedCatalog-SyncConfiguration"></a>
Configuration for synchronizing assets and lineage from the external data source into the federated catalog.
Type: [SyncConfiguration](API_SyncConfiguration.md) object
Required: No

## See Also
<a name="API_FederatedCatalog_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/glue-2017-03-31/FederatedCatalog)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/glue-2017-03-31/FederatedCatalog)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/glue-2017-03-31/FederatedCatalog)
