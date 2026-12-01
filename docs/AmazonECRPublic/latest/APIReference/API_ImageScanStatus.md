---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_ImageScanStatus.html
---

# ImageScanStatus

Contains the current status of an image scan and a description of that status.

## Contents
<a name="API_ImageScanStatus_Contents"></a>

 ** description **   <a name="ecrpublic-Type-ImageScanStatus-description"></a>
The description of the image scan status.
Type: String
Required: No

 ** status **   <a name="ecrpublic-Type-ImageScanStatus-status"></a>
The current state of the image scan. Valid values:
+  `ACTIVE`: The scan is complete and the findings are available. Amazon ECR keeps the findings up to date as new vulnerabilities are published.
+  `PENDING`: The scan is in progress, and the findings aren't available yet.
+  `COMPLETE`: The scan completed successfully.
+  `FAILED`: The scan failed.
+  `UNSUPPORTED_IMAGE`: The image can't be scanned because its media type, operating system, or package manager isn't supported.
+  `FINDINGS_UNAVAILABLE`: The findings aren't available for the image.
+  `SCAN_ELIGIBILITY_EXPIRED`: The image is no longer eligible for scanning, so its findings aren't updated.
Type: String
Valid Values: `FAILED | UNSUPPORTED_IMAGE | ACTIVE | COMPLETE | PENDING | SCAN_ELIGIBILITY_EXPIRED | FINDINGS_UNAVAILABLE`
Required: No

## See Also
<a name="API_ImageScanStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/ImageScanStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/ImageScanStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/ImageScanStatus)
