---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_CvssScoreDetails.html
---

# CvssScoreDetails

Contains the CVSS score that Amazon Inspector used for a finding, including its scoring vector, version, source, and any adjustments.

## Contents
<a name="API_CvssScoreDetails_Contents"></a>

 ** adjustments **   <a name="ecrpublic-Type-CvssScoreDetails-adjustments"></a>
An object that contains details about the adjustments to the CVSS score.
Type: Array of [CvssScoreAdjustment](API_CvssScoreAdjustment.md) objects
Required: No

 ** score **   <a name="ecrpublic-Type-CvssScoreDetails-score"></a>
The CVSS score.
Type: Double
Required: No

 ** scoreSource **   <a name="ecrpublic-Type-CvssScoreDetails-scoreSource"></a>
The source of the CVSS data.
Type: String
Required: No

 ** scoringVector **   <a name="ecrpublic-Type-CvssScoreDetails-scoringVector"></a>
The vector for the CVSS score.
Type: String
Required: No

 ** version **   <a name="ecrpublic-Type-CvssScoreDetails-version"></a>
The CVSS version that's used in scoring.
Type: String
Required: No

## See Also
<a name="API_CvssScoreDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/CvssScoreDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/CvssScoreDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/CvssScoreDetails)
