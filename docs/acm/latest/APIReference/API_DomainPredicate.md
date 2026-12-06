---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_DomainPredicate.html
---

# DomainPredicate

A domain name and how to match it. An asterisk is always matched literally.

## Contents
<a name="API_DomainPredicate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Match **   <a name="ACM-Type-DomainPredicate-Match"></a>
How to match the domain name.
Type: String
Valid Values: `EQUALS | IN_DOMAIN | CONTAINS`
Required: Yes

 ** Value **   <a name="ACM-Type-DomainPredicate-Value"></a>
The domain name, 1 to 253 characters. For `CONTAINS`, part of a name, 3 to 253 characters: letters, digits, hyphens, and dots, optionally after a leading `*.`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Required: Yes

## See Also
<a name="API_DomainPredicate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/DomainPredicate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/DomainPredicate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/DomainPredicate)
