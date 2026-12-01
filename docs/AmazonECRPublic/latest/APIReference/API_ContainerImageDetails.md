---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_ContainerImageDetails.html
---

# ContainerImageDetails

An object that contains details about the container image involved in a finding.

## Contents
<a name="API_ContainerImageDetails_Contents"></a>

 ** architecture **   <a name="ecrpublic-Type-ContainerImageDetails-architecture"></a>
The architecture of the image.
Type: String
Required: No

 ** author **   <a name="ecrpublic-Type-ContainerImageDetails-author"></a>
The image author.
Type: String
Required: No

 ** imageHash **   <a name="ecrpublic-Type-ContainerImageDetails-imageHash"></a>
The digest of the image.
Type: String
Required: No

 ** imageTags **   <a name="ecrpublic-Type-ContainerImageDetails-imageTags"></a>
The image tags that are associated with the image.
Type: Array of strings
Length Constraints: Minimum length of 1. Maximum length of 300.
Required: No

 ** platform **   <a name="ecrpublic-Type-ContainerImageDetails-platform"></a>
The platform of the image.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** pushedAt **   <a name="ecrpublic-Type-ContainerImageDetails-pushedAt"></a>
The date and time the image was pushed.
Type: Timestamp
Required: No

 ** registry **   <a name="ecrpublic-Type-ContainerImageDetails-registry"></a>
The registry that the image is in.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** repositoryName **   <a name="ecrpublic-Type-ContainerImageDetails-repositoryName"></a>
The name of the repository that the image is in.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: No

## See Also
<a name="API_ContainerImageDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/ContainerImageDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/ContainerImageDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/ContainerImageDetails)
