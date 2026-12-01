---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_EntitledImageDetail.html
---

# EntitledImageDetail

An object that describes an image in a premium repository that you're entitled to. It's returned by a `DescribeEntitledImages` operation.

## Contents
<a name="API_EntitledImageDetail_Contents"></a>

 ** artifactMediaType **   <a name="ecrpublic-Type-EntitledImageDetail-artifactMediaType"></a>
The artifact media type of the image.
Type: String
Required: No

 ** imageDigest **   <a name="ecrpublic-Type-EntitledImageDetail-imageDigest"></a>
The `sha256` digest of the image manifest.
Type: String
Required: No

 ** imageManifestMediaType **   <a name="ecrpublic-Type-EntitledImageDetail-imageManifestMediaType"></a>
The media type of the image manifest.
Type: String
Required: No

 ** imagePushedAt **   <a name="ecrpublic-Type-EntitledImageDetail-imagePushedAt"></a>
The date and time that the image was pushed to the repository.
Type: Timestamp
Required: No

 ** imageSizeInBytes **   <a name="ecrpublic-Type-EntitledImageDetail-imageSizeInBytes"></a>
The size, in bytes, of the image in the repository. If the image is a manifest list, this is the max size of all manifests in the list.
Type: Long
Required: No

 ** imageStatus **   <a name="ecrpublic-Type-EntitledImageDetail-imageStatus"></a>
The status of the image. Valid values:
+  `ACTIVE`: The image isn't scheduled for deletion.
+  `DEPRECATED`: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted.
Type: String
Valid Values: `ACTIVE | DEPRECATED`
Required: No

 ** imageTags **   <a name="ecrpublic-Type-EntitledImageDetail-imageTags"></a>
The list of tags that's associated with this image.
Type: Array of strings
Length Constraints: Minimum length of 1. Maximum length of 300.
Required: No

 ** repositoryName **   <a name="ecrpublic-Type-EntitledImageDetail-repositoryName"></a>
The name of the premium repository where this image belongs.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 205.
Pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`
Required: No

 ** scheduledDeletionAt **   <a name="ecrpublic-Type-EntitledImageDetail-scheduledDeletionAt"></a>
The date and time that the deprecated image is scheduled for deletion. This is the time of the `SetImageStatus` request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is `DEPRECATED`.
Type: Timestamp
Required: No

## See Also
<a name="API_EntitledImageDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/EntitledImageDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/EntitledImageDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/EntitledImageDetail)
