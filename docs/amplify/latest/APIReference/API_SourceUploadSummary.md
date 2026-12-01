---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_SourceUploadSummary.html
---

# SourceUploadSummary

Summary information for a source upload.

## Contents
<a name="API_SourceUploadSummary_Contents"></a>

 ** CreatedAt **   <a name="amplifygen3-Type-SourceUploadSummary-CreatedAt"></a>
The time at which the source upload was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** SizeInBytes **   <a name="amplifygen3-Type-SourceUploadSummary-SizeInBytes"></a>
The size of the source upload, in bytes.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

 ** SourceUploadId **   <a name="amplifygen3-Type-SourceUploadSummary-SourceUploadId"></a>
The ID of the source upload.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9-]+`
Required: Yes

 ** UploadExpiresAt **   <a name="amplifygen3-Type-SourceUploadSummary-UploadExpiresAt"></a>
The time at which the upload expires. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

## See Also
<a name="API_SourceUploadSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/SourceUploadSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/SourceUploadSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/SourceUploadSummary)
