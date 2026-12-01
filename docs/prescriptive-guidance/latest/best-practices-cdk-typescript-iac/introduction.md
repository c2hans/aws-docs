---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/introduction.html
---

# Best practices for using the AWS CDK in TypeScript to create IaC projects

*Sandeep Gawande, Mason Cahill, Sandip Gangapadhyay, Siamak Heshmati, and RAJNEESH TYAGI, Amazon Web Services*

This guide provides recommendations and best practices for using the [AWS Cloud Development Kit (AWS CDK)](https://docs.aws.amazon.com/cdk/v2/guide/home.html) in TypeScript to build and deploy large-scale infrastructure as code (IaC) projects. The AWS CDK is a framework for defining cloud infrastructure in code and provisioning that infrastructure through AWS CloudFormation. Without a well-defined project structure, building and managing an AWS CDK codebase for large-scale projects can be challenging. To address these challenges, some organizations use anti-patterns, but these patterns can slow down your project and create other issues that affect your organization. For example, anti-patterns can complicate and slow down developer onboarding, bug fixes, and the adoption of new features.

This guide provides an alternative to using anti-patterns and shows you how to organize your code for scalability, testing, and alignment with security best practices. You can use this guide to improve code quality for your IaC projects and increase your business agility. This guide is intended for architects, technical leads, infrastructure engineers, and any other role that builds a well-architected AWS CDK project at scale.

## Objectives
<a name="objectives"></a>

This guide can help you achieve the following targeted business outcomes:
+ **Reduced costs** – You can use the [AWS Cloud Development Kit (AWS CDK)](https://docs.aws.amazon.com/cdk/v2/guide/) to design your own reusable components that meet your organization's security, compliance, and governance requirements. You can also share components across your organization, so that you can bootstrap new projects that align with your organization's standards by default.
+ **Faster time to market** – Use familiar features in the AWS CDK to accelerate your development process. These features increase deployment reusability and reduce development effort.
+ **Increased developer productivity** – Developers can use familiar programming languages to define infrastructure. Using these languages helps developers express and maintain AWS resources, which can improve efficiency and collaboration.
