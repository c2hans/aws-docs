---
source_url: https://docs.aws.amazon.com/amplify/hosting/userguide/encryption-in-transit.html
---

**Looking for the latest AWS Amplify?** We recommend using the latest AWS Amplify for new web app deployments. To get started, see the [AWS Amplify User Guide](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html).

# Encryption in transit

Encryption in transit refers to protecting your data from being intercepted while it moves between communication endpoints. Amplify Hosting provides encryption for data in-transit by default. All communication between customers and Amplify and between Amplify and its downstream dependencies is protected using TLS connections that are signed using the Signature Version 4 signing process. All Amplify Hosting endpoints use SHA-256 certificates that are managed by AWS Private Certificate Authority. For more information, see [Signature Version 4 signing process](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html) and [What is AWS Private Certificate Authority](https://docs.aws.amazon.com/acm-pca/latest/userguide/PcaWelcome.html).
