---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_ImageScanFinding.html
---

# ImageScanFinding

Contains the details of one vulnerability found in an image, including its severity, score, affected packages, and remediation.

## Contents
<a name="API_ImageScanFinding_Contents"></a>

 ** awsAccountId **   <a name="ecrpublic-Type-ImageScanFinding-awsAccountId"></a>
The AWS account ID that's associated with the image.
Type: String
Pattern: `[0-9]{12}`
Required: No

 ** description **   <a name="ecrpublic-Type-ImageScanFinding-description"></a>
The description of the finding.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** exploitAvailable **   <a name="ecrpublic-Type-ImageScanFinding-exploitAvailable"></a>
If a finding discovered in your environment has an exploit available. This value can be `YES` or `NO`.
Type: String
Required: No

 ** findingId **   <a name="ecrpublic-Type-ImageScanFinding-findingId"></a>
The ID of the finding.
Type: String
Length Constraints: Maximum length of 100.
Required: No

 ** firstObservedAt **   <a name="ecrpublic-Type-ImageScanFinding-firstObservedAt"></a>
The date and time that the finding was first observed.
Type: Timestamp
Required: No

 ** fixAvailable **   <a name="ecrpublic-Type-ImageScanFinding-fixAvailable"></a>
Details on whether a fix is available through a version update. This value can be `YES`, `NO`, or `PARTIAL`. A `PARTIAL` fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions.
Type: String
Required: No

 ** lastObservedAt **   <a name="ecrpublic-Type-ImageScanFinding-lastObservedAt"></a>
The date and time that the finding was last observed.
Type: Timestamp
Required: No

 ** packageVulnerabilityDetails **   <a name="ecrpublic-Type-ImageScanFinding-packageVulnerabilityDetails"></a>
An object that contains the details of a package vulnerability finding.
Type: [PackageVulnerabilityDetails](API_PackageVulnerabilityDetails.md) object
Required: No

 ** remediation **   <a name="ecrpublic-Type-ImageScanFinding-remediation"></a>
An object that contains the details about how to remediate a finding.
Type: [Remediation](API_Remediation.md) object
Required: No

 ** resources **   <a name="ecrpublic-Type-ImageScanFinding-resources"></a>
Contains information about the resources involved in a finding.
Type: Array of [Resource](API_Resource.md) objects
Required: No

 ** score **   <a name="ecrpublic-Type-ImageScanFinding-score"></a>
The Amazon Inspector score that's assigned to the finding.
Type: Double
Required: No

 ** scoreDetails **   <a name="ecrpublic-Type-ImageScanFinding-scoreDetails"></a>
An object that contains the details of the Amazon Inspector score.
Type: [ScoreDetails](API_ScoreDetails.md) object
Required: No

 ** severity **   <a name="ecrpublic-Type-ImageScanFinding-severity"></a>
The severity of the finding.
Type: String
Required: No

 ** status **   <a name="ecrpublic-Type-ImageScanFinding-status"></a>
The status of the finding.
Type: String
Required: No

 ** title **   <a name="ecrpublic-Type-ImageScanFinding-title"></a>
The title of the finding.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** type **   <a name="ecrpublic-Type-ImageScanFinding-type"></a>
The type of the finding.
Type: String
Required: No

 ** updatedAt **   <a name="ecrpublic-Type-ImageScanFinding-updatedAt"></a>
The date and time the finding was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_ImageScanFinding_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/ImageScanFinding)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/ImageScanFinding)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/ImageScanFinding)
