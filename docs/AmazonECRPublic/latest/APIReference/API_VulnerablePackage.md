---
source_url: https://docs.aws.amazon.com/AmazonECRPublic/latest/APIReference/API_VulnerablePackage.html
---

# VulnerablePackage

Contains information about a vulnerable package in the image, including its name, version, architecture, and source layer, and the version that fixes the vulnerability.

## Contents
<a name="API_VulnerablePackage_Contents"></a>

 ** arch **   <a name="ecrpublic-Type-VulnerablePackage-arch"></a>
The architecture of the vulnerable package.
Type: String
Required: No

 ** epoch **   <a name="ecrpublic-Type-VulnerablePackage-epoch"></a>
The epoch of the vulnerable package.
Type: Integer
Required: No

 ** filePath **   <a name="ecrpublic-Type-VulnerablePackage-filePath"></a>
The file path of the vulnerable package.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** fixedInVersion **   <a name="ecrpublic-Type-VulnerablePackage-fixedInVersion"></a>
The version of the package that contains the vulnerability fix.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** name **   <a name="ecrpublic-Type-VulnerablePackage-name"></a>
The name of the vulnerable package.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** packageManager **   <a name="ecrpublic-Type-VulnerablePackage-packageManager"></a>
The package manager of the vulnerable package.
Type: String
Required: No

 ** release **   <a name="ecrpublic-Type-VulnerablePackage-release"></a>
The release of the vulnerable package.
Type: String
Length Constraints: Maximum length of 1024.
Required: No

 ** sourceLayerHash **   <a name="ecrpublic-Type-VulnerablePackage-sourceLayerHash"></a>
The source layer hash of the vulnerable package.
Type: String
Length Constraints: Maximum length of 71.
Required: No

 ** version **   <a name="ecrpublic-Type-VulnerablePackage-version"></a>
The version of the vulnerable package.
Type: String
Required: No

## See Also
<a name="API_VulnerablePackage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ecr-public-2020-10-30/VulnerablePackage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ecr-public-2020-10-30/VulnerablePackage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ecr-public-2020-10-30/VulnerablePackage)
