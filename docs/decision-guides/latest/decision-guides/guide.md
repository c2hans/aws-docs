---
source_url: https://docs.aws.amazon.com/decision-guides/latest/decision-guides/guide.html
---

# Choosing an AWS cryptography service

**Taking the first step**

|  |  |
| --- |--- |
| **Purpose** | Help determine which AWS cryptography services are the best fit for your organization. |
| **Last updated** | December 18, 2026 |
| **Covered services** |  + [AWS Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html) <br />+ [AWS CloudHSM](https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html) <br />+ [AWS Database Encryption SDK](https://docs.aws.amazon.com/database-encryption-sdk/latest/devguide/what-is-database-encryption-sdk.html) <br />+ [AWS Encryption SDK](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/introduction.html) <br />+ [AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html) <br />+ [AWS Payment Cryptography](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html) <br />+ [AWS Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html) <br />+ [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) <br />+ [AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html)   |
| **Related guides** | [ Choosing AWS security, identity, and governance services](https://docs.aws.amazon.com/decision-guides/latest/security-on-aws-how-to-choose/choosing-aws-security-services.html) |

## Introduction
<a name="introduction"></a>

 Cryptography is a cornerstone of security in cloud computing, helping to ensure data confidentiality, integrity, and authenticity. In a cloud environment, sensitive data may traverse public networks and reside on shared infrastructure, making strong cryptographic measures essential for protecting against unauthorized access or tampering.

 AWS offers a range of cryptographic services to secure data, manage encryption keys, and protect sensitive information. This guide groups these services by use case into certificate services; core cryptography and HSMs; secrets and credentials; and software development kits (SDKs). The Understand section describes what each service does and when to choose it.
+  **Certificate services** — AWS Certificate Manager (ACM) provisions and manages publicly trusted transport layer security (TLS) certificates, and AWS Private Certificate Authority (AWS Private CA) issues private X.509 certificates for your internal resources.
+  **Core cryptography and HSMs** — AWS Key Management Service (AWS KMS) provides centralized key management and performs its cryptographic operations in FIPS 140-3 Level 3 HSMs. AWS CloudHSM provides dedicated, single-tenant HSMs with traditional interfaces such as PKCS\#11. AWS Payment Cryptography provides key management and cryptographic functions for payment processing.
+  **Secrets and credentials** — AWS Secrets Manager and AWS Systems Manager Parameter Store store, manage, and retrieve sensitive information such as database credentials, API keys, and other secrets throughout their lifecycle.
+  **SDKs** — the AWS Encryption SDK and the AWS Database Encryption SDK provide client-side encryption in your own applications.

 The guide is designed to help you choose the AWS cryptography services and tools that are the best fit for your needs and your organization.

 **Start with server-side encryption.** Before you choose a cryptography service, check whether the AWS services you already use can encrypt your data for you. Many AWS services, including Amazon S3, Amazon EBS, Amazon RDS, and Amazon DynamoDB, integrate with AWS KMS to encrypt data at rest. You turn this on through service settings rather than by writing cryptographic code. For most workloads, server-side encryption with an AWS KMS key protects data at rest without requiring you to write cryptographic code. Use the services in this guide directly only when you need cryptographic operations in your own application, have payment-industry requirements, need a dedicated HSM, or manage certificates, secrets, or code signing.

[![AWS Videos](https://img.youtube.com/vi/1vqaZBgPOiE/0.jpg)](https://www.youtube.com/watch?v=1vqaZBgPOiE&t=475s)

A two-minute segment of a presentation introducing best practices for cryptography.

## Understand
<a name="understand"></a>

 The following diagram shows the AWS data protection services, grouped by use case into certificate services; core cryptography and HSMs; secrets and credentials; and software development kits (SDKs).

![AWS services sorted into four use-case groups: certificate services; core cryptography and HSMs; secrets and credentials; and SDKs.](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/data-protection-on-aws-2026.png)

 The diagram groups the services as follows:
+ **Certificate services** — AWS Certificate Manager (ACM) and AWS Private Certificate Authority (AWS Private CA).
+ **Core cryptography and HSMs** — AWS Key Management Service (AWS KMS), AWS CloudHSM, and AWS Payment Cryptography.
+ **Secrets and credentials** — AWS Secrets Manager and AWS Systems Manager Parameter Store.
+ **SDKs** — the AWS Encryption SDK and the AWS Database Encryption SDK.

 These are complementary data protection services grouped by use case, not alternatives to one another. Many workloads combine services from more than one group.

 Choosing the right AWS cryptography services depends on your specific use case, data security requirements, compliance obligations, and operational preferences as outlined in the following sections and table.

------
#### [ Certificate services  ]

 To protect data in transit, AWS Certificate Manager (ACM) simplifies the management of publicly trusted TLS certificates. Use ACM to assert the identity of your internet-facing applications and to encrypt communications between your applications, users, and AWS services. ACM renews these certificates automatically. Public certificates are valid for 198 days. You can also export ACM public certificates to use with workloads outside of AWS.

 For internal applications, use AWS Private Certificate Authority (AWS Private CA). It creates and manages your own private certificate hierarchy and issues X.509 certificates to identify internal resources, such as clients, servers, devices, and service-mesh workloads. It also lets you use mutual TLS (mTLS). AWS Private CA protects CA private keys in HSMs that are validated at FIPS 140-3 Level 3.

------
#### [ Core cryptography and HSMs  ]

 If you need to securely manage encryption keys and signing keys, consider AWS Key Management Service (AWS KMS). AWS KMS lets you create, rotate, and manage cryptographic keys, and it integrates with many AWS services. AWS KMS uses FIPS 140-3 Security Level 3 validated hardware security modules (HSMs) to help you meet compliance requirements. The validation also provides assurance that AWS KMS implements its cryptographic primitives correctly. AWS KMS is a common choice for key management on AWS.

 With server-side encryption using AWS KMS keys (SSE-KMS), integrated services such as Amazon S3, Amazon EBS, and Amazon RDS encrypt your data at rest automatically. Encryption and decryption happen transparently, without changing how your applications read or write data. When you use a customer managed key, you keep full control of the key. You govern access through key policies and IAM, you set your own rotation schedule, and you get an auditable record of every key operation in AWS CloudTrail to support compliance.

 AWS KMS supports a wide range of workloads. If you still rely on traditional HSM interfaces such as PKCS\#11, JCE, CNG, or OpenSSL and can't refactor your application, or if you have a contractual requirement for a single-tenant HSM, consider AWS CloudHSM. AWS CloudHSM gives you dedicated HSM instances and full control over your keys and operations. It provides standard interfaces such as PKCS\#11, JCE, CNG, and OpenSSL, plus exportable keys, for workloads and interoperability beyond AWS. Before you integrate an application directly with AWS CloudHSM, check whether an AWS KMS custom key store backed by AWS CloudHSM meets your needs. You keep the AWS KMS integrations and get keys in HSMs that you control.

 If you process payments, consider AWS Payment Cryptography. It provides cryptographic functions and key management used in payment processing in accordance with payment card industry (PCI) standards. Use it for operations such as PIN processing and PIN block translation, EMV transactions, card verification values, point-to-point encryption (P2PE), and protecting card data. It can exchange keys with your payment partners using the TR-31 and TR-34 standards. Because it is fully managed, you don't provision dedicated payment HSMs. AWS Payment Cryptography uses HSMs that are FIPS 140-2 Level 3 validated and PCI PIN Transaction Security (PTS) HSM v3 certified. It is assessed for PCI PIN, PCI P2PE, PCI 3-D Secure (3DS), and PCI Data Security Standard (DSS), and for Cartes Bancaires. It also supports AS2805 (Australian) standards.

 Confidential computing protects data while it is in use. It isolates data during processing so that even privileged software and operators can't access it. To process sensitive data in this kind of isolated environment, AWS Nitro Enclaves provides confidential computing on Amazon EC2 and uses cryptographic attestation with AWS KMS so that only a verified enclave can perform designated cryptographic operations.

------
#### [ Secrets and credentials  ]

 For securely storing and retrieving application secrets such as database credentials, API keys, or certificates, consider AWS Secrets Manager. It provides automated secret rotation and fine-grained access controls. AWS Systems Manager Parameter Store is a lower-cost option for managing non-sensitive configurations and can integrate with AWS Secrets Manager. The AWS Workload Credentials Provider, a feature that works across AWS Secrets Manager and AWS Certificate Manager, lets your workloads retrieve and cache secrets and exported certificates.

------
#### [ SDKs  ]

 To encrypt sensitive data such as personally identifiable information (PII) or intellectual property within your application, use the open-source AWS Encryption SDK. It enables client-side encryption for use cases such as field-level encryption or encrypting arbitrary application data. For records in databases such as Amazon DynamoDB, the AWS Database Encryption SDK encrypts individual attributes and lets you search encrypted data.

 To keep data encrypted while it is in use during multi-party collaboration, Cryptographic Computing for Clean Rooms (C3R) provides an open-source, client-side encryption tool that lets participants run queries over cryptographically protected data.

 To verify the integrity and authenticity of software artifacts, consider AWS Signer. It is a fully managed code-signing service that signs AWS Lambda deployment packages, container images, and IoT code. You use signing profiles that define the signing identity and signature settings, and consumers of your artifacts can verify that the code has not been altered since it was signed.

------

 These cryptography services work alongside AWS compliance and auditing tools. AWS KMS, AWS CloudHSM, and AWS Payment Cryptography use FIPS-validated HSMs to help you meet encryption and key-protection standards. AWS Artifact is a self-service portal that gives you on-demand access to AWS security and compliance reports, such as PCI DSS reports, ISO certifications, and SOC reports. You can also review and accept agreements such as the Business Associate Addendum (BAA). To monitor compliance and produce evidence for auditors, use AWS Config, AWS Security Hub CSPM, and CloudTrail.

 When choosing between AWS cryptography services, consider the following requirements.

|  Requirement  |  Service  |
| --- | --- |
|  Encrypt data stored in AWS services with minimal effort (start here)  |  Server-side encryption with AWS KMS  |
|  Low effort, fully managed  |  AWS KMS, AWS Payment Cryptography, or AWS Secrets Manager  |
|  Payment processing (PIN, EMV, card data) with PCI compliance  |  AWS Payment Cryptography  |
|  Require specific application interfaces (PKCS\#11, JCE, CNG, OpenSSL), cryptographic algorithms, or a single-tenant HSM not supported by AWS KMS or AWS Payment Cryptography  |  AWS CloudHSM  |
|  Encrypt or decrypt data in your own application (client-side encryption). You still protect your data keys with a wrapping key, usually an AWS KMS key.  |  AWS Encryption SDK or AWS Database Encryption SDK  |
|  Simplified public TLS certificate management  |  AWS Certificate Manager  |
|  Private certificates for internal resources, devices, and mutual TLS  |  AWS Private CA  |
|  Secrets management with automatic rotation  |  AWS Secrets Manager  |
|  Sign code and software artifacts (Lambda, container images, IoT)  |  AWS Signer  |
|  Run queries on shared data while it stays encrypted  |  Cryptographic Computing for Clean Rooms (C3R)  |

 By aligning your requirements with these options, you can implement cryptographic solutions tailored to your security and operational needs.

## Consider
<a name="consider"></a>

 Choosing a cryptography service usually comes down to a few questions about where your data lives, what you need to do with it, and which requirements you must meet. Work through the following criteria in order. Most workloads have their answer by the first or second criterion.

### Server-side encryption
<a name="consider-service-integrated-encryption"></a>

 If your data is stored in AWS services, start with their built-in encryption. Many AWS services, including Amazon S3, Amazon EBS, Amazon RDS, and Amazon DynamoDB, integrate with AWS KMS to encrypt data at rest. You turn on encryption through service settings, without writing cryptographic code.

 If you choose a customer managed key, you control who can use it through key policies and IAM, and you set the rotation schedule. AWS CloudTrail records every use of the key, so you have an audit trail. This approach requires no custom cryptographic code. Continue to the next criteria only if you need cryptography in your own application or have specialized requirements.

### Application-level cryptography
<a name="consider-application-level-cryptography"></a>

 If your application needs to encrypt, decrypt, sign, or verify data directly, use AWS KMS. AWS KMS is a managed service that helps you more easily create and control the keys used for cryptographic operations. AWS operates the HSMs for you. AWS KMS supports symmetric and asymmetric keys, HMAC keys, and digital signatures.

 To encrypt data in your application before you store or send it, pair AWS KMS with the AWS Encryption SDK. For records in databases, use the AWS Database Encryption SDK, which encrypts individual attributes. Both libraries are open source and let you encrypt data that you use outside of AWS while AWS KMS keeps central control of your keys.

### Payment processing
<a name="consider-payment-processing"></a>

 If you process card payments, use AWS Payment Cryptography. It provides the cryptographic functions and key management used in payment processing, in accordance with payment card industry (PCI) standards. Use it for operations such as PIN translation and validation, card verification values (CVV), EMV authorization cryptograms (ARQC), message authentication codes (MAC), and point-to-point encryption (P2PE).

 AWS Payment Cryptography is fully managed and elastic, so you don't procure, provision, or maintain dedicated payment HSMs. It primarily uses electronic key exchange. You can exchange keys with your payment partners using the TR-31 and TR-34 standards, and it also supports Elliptic Curve Diffie-Hellman (ECDH) key agreement.

 For partners or vendors that don't support electronic key exchange, AWS Payment Cryptography also supports [Physical Key Exchange](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-physicalkeyexchange.html). This is a paper-based key-component ceremony that AWS key custodians perform in PCI PIN and P2PE facilities. Use electronic key exchange when your partners support it, and Physical Key Exchange when they don't.

### Dedicated HSMs and traditional interfaces
<a name="consider-dedicated-hsms-and-traditional-interfaces"></a>

 Choose AWS CloudHSM if you can't refactor applications that rely on standard HSM interfaces such as PKCS\#11, JCE, CNG, or OpenSSL. Also choose it if you need cryptographic algorithms that AWS KMS doesn't support, or if a contract or regulation requires a dedicated, single-tenant HSM. With AWS CloudHSM, you manage the HSM users and cluster, and you're responsible for the availability and durability of your keys.

 When you create an AWS CloudHSM cluster, you choose FIPS mode or non-FIPS mode, and you can't change the mode later. Choose FIPS mode if your workload must use FIPS 140-3 validated cryptography. Choose non-FIPS mode if you need algorithms or key sizes that FIPS mode doesn't allow. Confirm your compliance and algorithm requirements before you create the cluster.

### Certificates, secrets, and code signing
<a name="consider-certificates-secrets-and-code-signing"></a>

 Purpose-built services handle other cryptography needs:
+  **Public TLS certificates:** Use AWS Certificate Manager (ACM) to provision and automatically renew publicly trusted certificates for internet-facing applications. You can also export ACM public certificates to use outside of AWS.
+  **Private certificates:** Use AWS Private Certificate Authority (AWS Private CA) to create your own private certificate hierarchy. You can issue X.509 certificates for internal servers, clients, devices, and mutual TLS (mTLS). AWS Private CA supports IAM condition keys to govern certificate content such as subject, subject alternative names, validity period, and key usage.
+  **Secrets:** Use AWS Secrets Manager to store, rotate, and retrieve database credentials, API keys, and other secrets. For non-sensitive configuration data, AWS Systems Manager Parameter Store is a lower-cost option.
+  **Code signing:** Use AWS Signer to sign AWS Lambda deployment packages, container images, and IoT code, so that consumers can verify the code hasn't changed since you signed it.

### Compliance requirements
<a name="consider-compliance-requirements"></a>

 If you operate in a regulated industry, make sure the service you choose aligns with the standards that apply to you, such as GDPR, PCI DSS, or HIPAA.

 For FIPS 140 validation, AWS KMS and AWS CloudHSM use HSMs that are validated at FIPS 140-3 Level 3. AWS Private CA protects CA private keys in HSMs that are validated at FIPS 140-3 Level 3.

 For payment workloads, AWS Payment Cryptography uses HSMs that are FIPS 140-2 Level 3 validated and PCI PIN Transaction Security (PTS) HSM v3 certified. It is designed to meet PCI PIN, PCI P2PE, PCI 3-D Secure (3DS), and PCI DSS requirements, and it is approved by Cartes Bancaires. It also supports the Australian AS2805 standard.

 To get compliance reports such as PCI DSS reports, SOC reports, and ISO certifications, use AWS Artifact. To monitor your own compliance, use AWS Config, AWS Security Hub CSPM, and CloudTrail.

### Post-quantum readiness
<a name="consider-post-quantum-readiness"></a>

 Post-quantum cryptography (PQC) protects your data against future quantum computers that could break the public-key algorithms in use today. The symmetric encryption that protects your data at rest, such as the 256-bit AES-GCM that AWS KMS uses, is already considered quantum-resistant. The exposure is in public-key cryptography: the key establishment and digital signatures that protect data in transit and verify authenticity.

 In a harvest-now, decrypt-later attack, an adversary records encrypted data now and decrypts it later, once quantum computers can break today's public-key algorithms. Data that must stay confidential for years is most exposed.

 Regulators in multiple jurisdictions have set deadlines for adopting post-quantum cryptography. For some covered systems, such as US National Security Systems under the NSA Commercial National Security Algorithm Suite (CNSA) 2.0, it is mandatory rather than optional. For the current regulatory landscape, see [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/).

 AWS supports two NIST-standardized post-quantum algorithms: ML-KEM (NIST FIPS 203) for key establishment, which protects confidentiality, and ML-DSA (NIST FIPS 204) for digital signatures, which protect authenticity and integrity.

 **Confidentiality (key establishment).** ML-KEM protects key establishment in two ways. For data in transit, hybrid post-quantum TLS (PQ-TLS) with ML-KEM protects your connections to service API endpoints; AWS KMS, AWS Certificate Manager (ACM), and AWS Secrets Manager support it today, and AWS continues to add support across more services. Separately, AWS KMS supports ML-KEM key encapsulation through the Encapsulate and Decapsulate API operations, which establish a shared secret you can use to protect data you store. For an example of replacing RSA-based key transport with ML-KEM in AWS KMS, see [Using ML-KEM keys in AWS KMS to replace RSA encryption](https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/) on the AWS Security Blog.

 **Authenticity and integrity (digital signatures).** ML-DSA provides post-quantum digital signatures. AWS KMS and AWS Private CA support ML-DSA for signing and for certificate authority operations, and AWS CloudHSM supports ML-DSA through the CloudHSM CLI, PKCS\#11, and JCE. For the available key specifications and usage details, see [Post-quantum keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html).

### Cost considerations
<a name="consider-cost-considerations"></a>

 Compare each service's pricing model with your expected usage:
+  **AWS KMS:** You pay a monthly fee for each key and a charge for API requests.
+  **AWS Payment Cryptography:** You pay for each API call and each active key, with no upfront commitment or minimum fee.
+  **AWS CloudHSM:** You pay an hourly fee for each HSM until you delete it. Because the hardware is dedicated to you, it typically costs more than AWS KMS. An AWS KMS custom key store requires at least two HSMs in different Availability Zones.
+  **AWS Secrets Manager:** You pay for each secret per month and for API calls.

## Choose
<a name="choose"></a>

 Use the following table to match your use case to a service. The table is organized into four groups: certificate services; core cryptography and HSMs; secrets and credentials; and SDKs. If more than one service is listed, the first is a common starting point; review the others for specific requirements.

<table>
<thead>
  <tr><th> Target use case </th><th> When would you use it? </th><th> Service to consider </th></tr>
</thead>
<tbody>
  <tr><td colspan="3"> <b>Certificate services</b> </td></tr>
  <tr><td> Secure communications </td><td> To protect data in transit and simplify management of public TLS certificates, including certificates you export to use outside of AWS. </td><td> <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html">AWS Certificate Manager</a> </td></tr>
  <tr><td> Private certificates </td><td> To issue private certificates for internal resources, devices, and mutual TLS. </td><td> <a href="https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html">AWS Private CA</a> </td></tr>
  <tr><td colspan="3"> <b>Core cryptography and HSMs</b> </td></tr>
  <tr><td> Key management </td><td> To securely create, rotate, and manage cryptographic keys used with other AWS services. AWS KMS integrates with many AWS services. </td><td> <a href="https://docs.aws.amazon.com/kms/latest/developerguide/overview.html">AWS KMS</a> </td></tr>
  <tr><td> Server-side encryption </td><td> To encrypt data you store or generate within AWS services. </td><td> <a href="https://docs.aws.amazon.com/kms/latest/developerguide/overview.html">AWS KMS</a> </td></tr>
  <tr><td> Key management (dedicated HSM) </td><td> When you need a single-tenant HSM that you control. If you want to keep AWS KMS integrations with other AWS services, use an AWS KMS custom key store backed by AWS CloudHSM. If your applications need PKCS#11, JCE, CNG, or OpenSSL, or algorithms that AWS KMS doesn't support, use AWS CloudHSM directly. </td><td> <a href="https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html">AWS CloudHSM</a> <br /> AWS KMS custom key store </td></tr>
  <tr><td> Key management (payments) </td><td> To manage payment keys, such as PIN, card verification, and EMV keys, and to exchange keys with your payment partners using the TR-31 and TR-34 standards. </td><td> <a href="https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html">AWS Payment Cryptography</a> </td></tr>
  <tr><td> Data encryption (payments) </td><td> To encrypt and protect card data, use point-to-point encryption (P2PE), and translate data between payment networks in accordance with PCI standards. </td><td> <a href="https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html">AWS Payment Cryptography</a> </td></tr>
  <tr><td> Payment cryptography </td><td> To perform payment-processing cryptography such as PIN translation, EMV transactions, point-to-point encryption (P2PE), and card-data flows in accordance with PCI standards. </td><td> <a href="https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html">AWS Payment Cryptography</a> </td></tr>
  <tr><td colspan="3"> <b>Secrets and credentials</b> </td></tr>
  <tr><td> Secrets and credential management </td><td> To securely store and retrieve application secrets such as database credentials, API keys, or certificates. With AWS Secrets Manager managed external secrets, you can store and automatically rotate credentials from integration partners. With the AWS Workload Credentials Provider, which works across AWS Secrets Manager and AWS Certificate Manager, your workloads can retrieve and cache secrets and exported certificates. </td><td> <a href="https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html">AWS Secrets Manager</a> <br /> <a href="https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html">AWS Systems Manager Parameter Store</a> </td></tr>
  <tr><td colspan="3"> <b>SDKs</b> </td></tr>
  <tr><td> Data encryption (client-side) </td><td> To encrypt data client-side in your own application to protect sensitive data such as customer details or intellectual property. </td><td> <a href="https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/introduction.html">AWS Encryption SDK</a> <br /> <a href="https://docs.aws.amazon.com/database-encryption-sdk/latest/devguide/what-is-database-encryption-sdk.html">AWS Database Encryption SDK</a> </td></tr>
  <tr><td> Cryptographic computing (data in use) </td><td> To run queries on shared data while it stays encrypted during multi-party collaboration. </td><td> <a href="https://docs.aws.amazon.com/clean-rooms/latest/userguide/what-is.html">Cryptographic Computing for Clean Rooms (C3R)</a> </td></tr>
  <tr><td> Signing code and software artifacts </td><td> To ensure the integrity and authenticity of code such as AWS Lambda packages, container images, and IoT code. </td><td> <a href="https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html">AWS Signer</a> </td></tr>
</tbody>
</table>

## Use
<a name="use"></a>

 You should now have a clear understanding of what each AWS cryptography service does, and which ones might be right for you.

 The following sections provide links to in-depth documentation, hands-on tutorials, and other resources for each AWS cryptography service, so you can explore how it works and get started.

------
#### [ AWS Certificate Manager  ]
+  **Get started with AWS Certificate Manager **

   Start using AWS Certificate Manager, including working with both public and private certificates.

   [Get started](https://docs.aws.amazon.com/acm/latest/userguide/setup.html)
+  **Best practices for AWS Certificate Manager **

   Review recommendations that can help you use AWS Certificate Manager more effectively.

   [Review best practices](https://docs.aws.amazon.com/acm/latest/userguide/acm-bestpractices.html)
+  **AWS Certificate Manager FAQ **

   Review the AWS Certificate Manager (ACM) FAQ page for detailed answers to common questions about ACM's features, capabilities, and usage. It covers topics such as the types of certificates ACM manages, integration with other AWS services, and guidance on provisioning and managing SSL/TLS certificates.

   [Read the FAQs](https://aws.amazon.com/certificate-manager/faqs/)

------
#### [ AWS CloudHSM  ]
+  **Get started with AWS CloudHSM **

   Learn how to create, initialize, and activate a cluster in AWS CloudHSM. After you complete these procedures, you are ready to manage users, manage clusters, and use the included software libraries to perform cryptographic operations.

   [Get started](https://docs.aws.amazon.com/cloudhsm/latest/userguide/getting-started.html)
+  **Best practices for AWS CloudHSM **

   Explore best practices for managing and monitoring your AWS CloudHSM cluster.

   [Review best practices](https://docs.aws.amazon.com/cloudhsm/latest/userguide/best-practices.html)
+  **AWS CloudHSM pricing **

   Review the pricing page to learn about AWS CloudHSM pricing. There are no upfront costs to use AWS CloudHSM. With AWS CloudHSM, you pay an hourly fee for each HSM you launch until you delete it. The pricing page lists the hourly rate for each AWS Region.

   [View pricing](https://aws.amazon.com/cloudhsm/pricing/)
+ ** AWS CloudHSM FAQ **

   Review the AWS CloudHSM FAQ page for detailed answers to common questions about AWS CloudHSM, including its features, pricing, provisioning, security, compliance, performance, and integration with third-party applications.

   [Read the FAQs](https://aws.amazon.com/cloudhsm/faqs/)

------
#### [ AWS Encryption SDK  ]
+  **Get started with the AWS Encryption SDK **

   Learn how to use the AWS Encryption SDK with AWS KMS.

   [Get started](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/getting-started.html)
+  **Best practices for the AWS Encryption SDK **

   Review the AWS Encryption SDK Best Practices page for guidance on effectively using the AWS Encryption SDK to secure your data. Adhering to these best practices helps ensure the confidentiality and integrity of your encrypted data.

   [Review best practices](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/best-practices.html)
+  **AWS Encryption SDK FAQ **

   Review the AWS Encryption SDK FAQ page for answers to common questions about the AWS Encryption SDK, including its features, supported programming languages, and best practices for implementation.

   [Read the FAQs](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/faq.html)

------
#### [ AWS Database Encryption SDK  ]
+ ** Get started with the AWS Database Encryption SDK **

   Learn how to use the AWS Database Encryption SDK with AWS KMS.

   [Get started](https://docs.aws.amazon.com/database-encryption-sdk/latest/devguide/using-kms.html)
+  **Configure the AWS Database Encryption SDK **

   Learn how to configure the AWS Database Encryption SDK, including selecting a programming language and selecting wrapping keys.

   [Configure the SDK](https://docs.aws.amazon.com/database-encryption-sdk/latest/devguide/configure.html)

------
#### [ AWS KMS  ]
+  **Get started with AWS KMS **

   Learn how to create KMS keys, including symmetric and asymmetric encryption keys.

   [Get started](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html)
+  **Best practices for AWS KMS **

   Learn encryption best practices for AWS KMS.

   [Review best practices](https://docs.aws.amazon.com/prescriptive-guidance/latest/encryption-best-practices/kms.html)
+  **AWS KMS pricing **

   Review the AWS Key Management Service (KMS) Pricing page to learn about the costs associated with using AWS KMS, including charges for key storage, API requests, and optional features such as custom key stores.

   [View pricing](https://aws.amazon.com/kms/pricing/)
+  **AWS KMS FAQ **

   The AWS Key Management Service (KMS) FAQ page provides detailed answers to common questions about AWS KMS, including its features, security measures, billing practices, key management options, and integration with other AWS services.

   [Read the FAQs](https://aws.amazon.com/kms/faqs/)

------
#### [ AWS Payment Cryptography  ]
+  **Get started with AWS Payment Cryptography **

   Learn how to start using AWS Payment Cryptography, including creating keys and performing your first cryptographic operations.

   [Get started](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/getting-started.html)
+  **Learn about AWS Payment Cryptography **

   Review what AWS Payment Cryptography is and how it provides cryptographic functions and key management for payment processing in accordance with payment card industry (PCI) standards.

   [Read the overview](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html)
+  **AWS Payment Cryptography pricing **

   Review the AWS Payment Cryptography pricing page to learn about costs for keys and cryptographic operations.

   [View pricing](https://aws.amazon.com/payment-cryptography/pricing/)
+  **AWS Payment Cryptography FAQ **

   Review the AWS Payment Cryptography FAQ page for detailed answers to common questions about AWS Payment Cryptography, including its features, supported payment cryptography operations, and compliance.

   [Read the FAQs](https://aws.amazon.com/payment-cryptography/faqs/)

------
#### [ AWS Private CA  ]
+  **Best practices for AWS Private CA **

   Review recommendations that can help you use AWS Private CA effectively.

   [Review best practices](https://docs.aws.amazon.com/privateca/latest/userguide/ca-best-practices.html)
+  **Get started with AWS Private CA **

   Learn how to create and activate a root CA programmatically.

   [Get started](https://docs.aws.amazon.com/privateca/latest/userguide/JavaApi-ActivateRootCA.html)
+  **AWS Private CA pricing **

   Review costs associated with operating private CAs and issuing private certificates.

   [View pricing](https://aws.amazon.com/private-ca/pricing/)
+  **AWS Private CA FAQ **

   Get detailed answers to common questions about AWS Private CA, including its features, pricing, provisioning, security, compliance, performance, and integration with other AWS services.

   [Read the FAQs](https://aws.amazon.com/private-ca/faqs/)

------
#### [ AWS Secrets Manager  ]
+  **Get started with AWS Secrets Manager **

   Learn how to create an AWS Secrets Manager secret.

   [Get started](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_secret.html)
+  **Best practices for AWS Secrets Manager **

   Learn about best practices you should consider when using AWS Secrets Manager.

   [Review best practices](https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html)
+  **AWS Secrets Manager pricing **

   Review the AWS Secrets Manager pricing page to learn about costs associated with securely storing, managing, and retrieving secrets such as database credentials and API keys.

   [View pricing](https://aws.amazon.com/secrets-manager/pricing)
+  **AWS Secrets Manager FAQ **

   Review the AWS Secrets Manager FAQ page for detailed answers to common questions about AWS Secrets Manager, including its features, security measures, pricing, and integration capabilities.

   [Read the FAQs](https://aws.amazon.com/secrets-manager/faqs)

------
#### [ Signer  ]
+  **Get started with AWS Signer **

   Learn how to start using Signer to sign AWS Lambda deployment packages, container images, and IoT code.

   [Get started](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html)
+  **Learn about Signer **

   Review what Signer is and how signing profiles help you verify the integrity and authenticity of your software artifacts.

   [Read the overview](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html)

------

## Explore
<a name="explore"></a>
+  **Research and resources**

  Explore AWS blogs, videos and tools on cryptography.

   [ Review resources](https://aws.amazon.com/security/cryptographic-computing/)
+  **Videos**

  Watch these videos from the AWS Developers channel on YouTube to further develop and refine your cryptography strategy.

  [Explore cryptography videos](http://www.youtube.com/@awsdevelopers/search?query=cryptography)
