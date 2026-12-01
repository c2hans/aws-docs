---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ZipUpload.html
---

# ZipUpload

The .zip file upload information for a source upload.

## Contents
<a name="API_ZipUpload_Contents"></a>

 ** Digest **   <a name="amplifygen3-Type-ZipUpload-Digest"></a>
The digest of the uploaded .zip file.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** UploadUrl **   <a name="amplifygen3-Type-ZipUpload-UploadUrl"></a>
The presigned URL to upload the .zip file to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** UrlExpiresAt **   <a name="amplifygen3-Type-ZipUpload-UrlExpiresAt"></a>
The time at which the URL expires. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

## See Also
<a name="API_ZipUpload_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ZipUpload)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ZipUpload)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ZipUpload)
