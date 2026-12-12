---
source_url: https://docs.aws.amazon.com//solutions/secure-ai-foundations//index.html
---

---
title: 'Secure AI Foundations'
canonical_url: https://docs.aws.amazon.com/solutions/secure-ai-foundations/
source: aws-documentation
generated_on: 2026-12-10
---

# Secure AI Foundations

Rapidly deploy and manage sophisticated data and AI foundations on AWS

- **Version**: 1.11.0
- **Released**: 12/2026
- **Author**: AWS
- **Estimated cost**: [See details](/solutions/latest/secure-ai-foundations/cost.html)

## Overview

Secure AI Foundations (formerly Modern Data Architecture Accelerator) gives regulated organizations one governed AWS foundation for their data and AI workloads, including AI agents on Amazon Bedrock AgentCore. You deploy the foundation once and add workloads on top, instead of rebuilding the security and compliance groundwork for every project. This open source AWS Solution is built in three layers (security, data, and AI), so every new workload inherits the same controls and your teams can focus on business outcomes.

## Benefits

### Build once, reuse for every workload

Deploy one governed foundation and add data and AI workloads on top. Each new workload inherits the same security controls, so your teams don't rebuild the groundwork or restart security reviews for every project.

### Run AI agents securely

Run AI applications and Amazon Bedrock AgentCore agents inside your own private network, with guardrails, workload identity, and gateway tools. Only approved users and systems can reach your agents, and every call to an AI model is logged for audit.

### Give AI only governed data

Connect AI workloads to encrypted storage, a data catalog, and fine-grained access controls, so agents and applications read only the data they are approved to use.

### Accelerate compliance accreditation

Start with encryption, least-privilege IAM, and audit logging turned on by default, on infrastructure validated against NIST 800-53, HIPAA, and PCI-DSS rulesets from day one.

## How it works

You can deploy this architecture using the implementation guide and the npm-installed command line tool.

[Open implementation guide](/solutions/latest/secure-ai-foundations/solution-overview.html)

![Secure AI Foundations reference architecture](/images/solutions/secure-ai-foundations/images/secure-ai-foundations-architecture.png)

1. **Step 1**: You install Secure AI Foundations into your environment from [npm](https://www.npmjs.com/package/@aws-mdaa/cli?target=_blank). Your environment must meet prerequisites before deploying the solution (see [PREDEPLOYMENT](https://github.com/aws/modern-data-architecture-accelerator/blob/main/PREDEPLOYMENT.md) ). You define the environment in YAML configuration files, change only what you need, and leave the rest as secure defaults. The solution checks your configuration against security rulesets before it deploys, and a finding stops the deployment. No custom code is required.
1. **Step 2**: **Security layer.** Landing Zone Accelerator on AWS (LZA), which is optional, builds the accounts, network, and security baseline. This gives you a multi-account design, private networking, and identity controls that every workload runs on. You can use Secure AI Foundations without LZA, but for regulated workloads we recommend starting with both.
1. **Step 3**: **Data layer.** The solution deploys encrypted Amazon S3 storage, a data catalog with AWS Glue, and access controls with AWS Lake Formation, so AI workloads read only governed data. Amazon DataZone and Amazon SageMaker Unified Studio add row-level and column-level security, a data product catalog, and cross-account data sharing, including data mesh patterns.
1. **Step 4**: **AI layer.** The solution deploys guardrails, workload identity, gateway tools, and audit logging for AI applications and AgentCore agents. Agents run inside your own private network, only approved users and systems can reach them, and every call to an AI model is logged for audit.
1. **Step 5**: You turn on the capabilities each workload needs, such as a data lake, a chatbot, or an AI agent. Every new workload inherits the same encryption, least-privilege IAM, and audit logging, and modules are validated against NIST 800-53, HIPAA, and PCI-DSS rulesets. You can extend the foundation across multiple accounts and Regions as your needs grow.
## Deploy with confidence

- **We'll walk you through it**: Get started fast. Read the implementation guide for deployment steps, architecture details, cost information, and customization options.

[Open guide](/solutions/latest/secure-ai-foundations/solution-overview.html?target=_blank)

- **Let's make it happen**: Ready to deploy? Follow the deployment steps in the implementation guide to install the command line tool from npm, define your environment in YAML configuration files, and deploy to your AWS account.

[View deployment steps](/solutions/latest/secure-ai-foundations/deploy-the-solution.html?target=_blank)

## Deployment options

- **Download implementation guide**: Follow the implementation guide for step-by-step actions to deploy this AWS Solution.

[Download guide](/pdfs/solutions/latest/secure-ai-foundations/secure-ai-foundations.pdf?target=_blank)

- **Source code**: The source code for this AWS Solution is available in GitHub.

[Go to GitHub](https://github.com/aws/modern-data-architecture-accelerator?target=_blank)

- **Hands-on workshop**: Learn how to deploy and use Secure AI Foundations with a guided, hands-on workshop.

[Go to workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/6e7289c7-5662-494d-8b56-b8706412c3a6/en-US?target=_blank)

- **Sample configurations**: Get a head start with ready-to-use sample configurations. Explore, adapt, and deploy proven patterns to accelerate your Secure AI Foundations implementation.

[Browse sample configurations](https://github.com/aws-samples/sample-config-modern-data-architecture-accelerator?target=_blank)

---

## AWS Support

- [Get support for this AWS Solution](/solutions/latest/secure-ai-foundations/contact-aws-support.html)

## RSS Feed

- [Subscribe now to get updates on the latest release.](https://solutions-reference.s3.us-east-1.amazonaws.com/modern-data-architecture-accelerator/latest/rss.xml)
