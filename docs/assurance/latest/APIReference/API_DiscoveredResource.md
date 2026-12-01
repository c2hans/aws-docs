---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_DiscoveredResource.html
---

# DiscoveredResource

A resource that is in scope for an environment, project, or control, as returned by `ListDiscoveredResources` and `ListControlResources`.

## Contents
<a name="API_DiscoveredResource_Contents"></a>

 ** resourceIdentifier **   <a name="assurance-Type-DiscoveredResource-resourceIdentifier"></a>
The identifier (typically the ARN) of the resource.
Type: String
Required: Yes

 ** resourceType **   <a name="assurance-Type-DiscoveredResource-resourceType"></a>
The resource type, in lowercase `service:type` form (for example, `s3:bucket`). This is the form that `resourcetype:` filters use.
Type: String
Required: Yes

 ** accountId **   <a name="assurance-Type-DiscoveredResource-accountId"></a>
The AWS account the resource belongs to.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** region **   <a name="assurance-Type-DiscoveredResource-region"></a>
The AWS Region that the resource is in. The value is `global` for global resources such as IAM.
Type: String
Required: No

## See Also
<a name="API_DiscoveredResource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/DiscoveredResource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/DiscoveredResource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/DiscoveredResource)
