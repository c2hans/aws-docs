---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_ImageScanFindings.html
---

# ImageScanFindings

Contains the results of an image scan, including the findings, the counts of findings by severity, and when the scan completed.

## Contents
<a name="API_ImageScanFindings_Contents"></a>

 ** findings **   <a name="ecrpublic-Type-ImageScanFindings-findings"></a>
The findings from the image scan.
Type: Array of [ImageScanFinding](API_ImageScanFinding.md) objects
Required: No

 ** findingSeverityCounts **   <a name="ecrpublic-Type-ImageScanFindings-findingSeverityCounts"></a>
The image vulnerability counts, sorted by severity.
Type: String to integer map
Valid Keys: `INFORMATIONAL | LOW | MEDIUM | HIGH | CRITICAL | UNDEFINED`
Valid Range: Minimum value of 0.
Required: No

 ** imageScanCompletedAt **   <a name="ecrpublic-Type-ImageScanFindings-imageScanCompletedAt"></a>
The time when the last image scan was completed.
Type: Timestamp
Required: No

 ** vulnerabilitySourceUpdatedAt **   <a name="ecrpublic-Type-ImageScanFindings-vulnerabilitySourceUpdatedAt"></a>
The time when the vulnerability data was last scanned.
Type: Timestamp
Required: No

## See Also
<a name="API_ImageScanFindings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/ImageScanFindings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/ImageScanFindings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/ImageScanFindings)
