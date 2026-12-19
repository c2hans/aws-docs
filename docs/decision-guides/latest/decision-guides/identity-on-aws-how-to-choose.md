---
source_url: https://docs.aws.amazon.com/decision-guides/latest/decision-guides/identity-on-aws-how-to-choose.html
---

# Choosing an AWS identity service

**Taking the first step**

|  |  |
| --- |--- |
| **Time to read** |  10 minutes  |
| **Purpose** | Help determine which AWS identity service is the best fit for your organization. |
| **Last updated** | December 18, 2026 |
| **Services covered** |  +  [AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) <br />+  [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html) <br />+  [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) <br />+  [AWS Directory Service](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html) <br />+  [IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html) <br />+  [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html) <br />+  [Amazon Verified Permissions](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html) <br />+  [Amazon Bedrock AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html)   |

## Introduction
<a name="intro"></a>

 Identity and access management helps ensure that only authenticated and authorized users can access only the cloud resources that they need to perform their tasks, and that they can do it in a secure and compliant way.

![Diagram showing identity, authentication, and authorization.](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/understand-identity-services.png)

As shown in the preceding diagram, identity is the unique identification of an entity, authentication is the process of verifying the identity, and authorization is the process of determining what the authenticated entity is allowed to do.

AWS offers several services that help you manage access to your resources on AWS. Though there are similarities between some of them, these services address different scenarios. If you are a cloud or identity administrator or developer, this decision guide helps you get started and choose the right AWS identity service for your use case. For the full set of services this guide covers, see the preceding At a glance table.

 Though there are similarities between some identity services, these services address different scenarios.

## Understand AWS identity and access management
<a name="understand"></a>

 Understanding the foundations of IAM can help you meet your needs.

Principals, including human users, workloads, federated users, and assumed roles, access AWS services by using APIs. All AWS compute environments deliver credentials that applications use to sign their API calls and request access to AWS services. API requests are authenticated and authorized by a system of identities (such as IAM roles), actions (IAM policies), and resources that are defined in IAM. Every AWS customer configures these to use AWS APIs. IAM roles are identities with temporary and conditional permissions to perform scoped actions on AWS resources. IAM policies define the actions that IAM roles can perform on specific AWS resources.

By carefully crafting IAM policies, you can ensure that the permissions available to an IAM role allow access only to the resources needed to fulfill a task: a concept known as *least privilege*.

When AWS denies a request, the access-denied message can include the type and Amazon Resource Name (ARN) of the policy responsible for the denial. This helps you find the source of the denial. For more information, see [Troubleshoot access denied error messages](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html). IAM also provides [Access Troubleshooter (Preview)](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied-authorization-id.html), which gives you the full authorization context behind a denied request.

### How AWS identity services fit together
<a name="how-identity-services-fit-together"></a>

Many of these services work together in a single access flow, rather than being alternatives to one another:
+ **Workforce access to data:** Your external identity provider connects to IAM Identity Center, which can propagate your users' identities to AWS analytics and data services through trusted identity propagation. Those services then authorize access to your data based on each user's directory identity.
+ **Application access:** Amazon Cognito (or another identity provider) authenticates your users and issues tokens. OAuth 2.0 scopes give coarse-grained access. Amazon Verified Permissions (Verified Permissions) then makes fine-grained, resource-level authorization decisions for your application, using the Cedar policy language.
+ **Agent access:** Amazon Bedrock AgentCore Identity manages the identities and credentials your AI agents use, authenticating callers to your agents and supplying credentials to reach downstream services. It can also issue an agent a token to act on behalf of a user. Amazon Bedrock AgentCore uses the Cedar policy language to control which tools an agent can invoke at the AgentCore Gateway. Your agents use IAM roles to access AWS resources, and Verified Permissions can provide fine-grained authorization at the resource level, including non-AWS resources.

[![AWS Videos](https://img.youtube.com/vi/oshxAJGrwMU/0.jpg)](https://www.youtube.com/watch?v=oshxAJGrwMU&t=515s)

The preceding video is from a re:Inforce 2024 session by Lucas Wagner, a senior applied science manager at AWS, and Sean McLaughlin, a principal applied scientist at AWS. They provide a quick overview of AWS authorization and how AWS Identity and Access Management works, in a roughly four-minute excerpt (08:35-12:30).

## Consider criteria for choosing an AWS identity service
<a name="consider"></a>

 Choosing the right AWS services depends on your needs, and on the following considerations:
+ **Who needs access** – you and your workforce, a machine or your workloads, the applications you build, or the AI agents you build.
+ **What they need to access** – AWS accounts, AWS applications and services and their data, or data in the applications you build.
+ **Where they need to access it from** – from within AWS, from your on-premises environment, from another cloud environment, or from AWS IoT devices. This also includes whether your workloads in AWS need to access services outside of AWS.

## Choose which AWS identity services to use
<a name="choose"></a>

The following table maps common objectives to AWS identity services, grouped by who needs access: your workforce, your workloads, the customer end-users of applications you build, and AI agents. A final group lists cross-cutting capabilities that complement a chosen identity service. Consider the additional services and capabilities alongside the service you choose.

**AWS recommendation for workforce access**
For workforce access, AWS recommends that you secure access with IAM Identity Center. For more information, see [Security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the IAM User Guide and [What is IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html).

<table>
<thead>
  <tr><th>I am a...</th><th>I want to...</th><th>AWS identity service</th><th>Additional services and capabilities to consider</th></tr>
</thead>
<tbody>
  <tr><td colspan="4"><b>Workforce</b></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Configure workforce access to AWS accounts and the resources in them, such as Amazon S3 buckets.</td><td>Federate your workforce with <a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html">IAM Identity Center</a> (organization instance). Then assign access with one of the following:<br />The IAM roles you create and manage, through <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html">account access manager</a>.<br />Roles that AWS provisions and maintains, through <a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html">permission sets</a>.<br />For existing per-account setups and multi-tenant SaaS that needs account isolation, keep <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html#id_roles_providers_iam">Federation with IAM</a>.</td><td><a href="https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html">AWS Control Tower</a><br /><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html">Centralize root access for member accounts</a></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Grant and audit workforce access to AWS applications, such as Amazon Q and Amazon SageMaker AI, and let data owners grant data access by workforce user or group.</td><td><a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html">IAM Identity Center</a></td><td><a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html">Trusted identity propagation in IAM Identity Center</a><br /><a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-lf.html">AWS Lake Formation</a><br /><a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-tutorial-s3.html">Amazon S3 Access Grants</a></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Use an existing Microsoft Active Directory as a workforce identity source, or run Active Directory dependent workloads in AWS.</td><td><a href="https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_microsoft_ad.html">AWS Directory Service for Microsoft Active Directory</a>, also known as AWS Managed Microsoft AD</td><td><a href="https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html">Integrations with AWS services and applications</a></td></tr>
  <tr><td colspan="4"><b>Workloads</b></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Configure the access of my workloads running in AWS to AWS resources.</td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html">IAM</a></td><td><a href="https://docs.aws.amazon.com/ram/latest/userguide/what-is.html">AWS Resource Access Manager</a></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Grant on-premises or hybrid workloads access to AWS using X.509 certificates.</td><td><a href="https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html">IAM Roles Anywhere</a> (requires PKI, the ability to issue and manage certificates)</td><td></td></tr>
  <tr><td>Developer</td><td>Grant code in another cloud or external-to-AWS environment access to AWS.</td><td><a href="https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html">AWS Security Token Service AssumeRoleWithWebIdentity</a></td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html">Temporary security credentials in IAM</a></td></tr>
  <tr><td>Developer</td><td>Let my AWS workloads access external services, other clouds, or SaaS platforms using short-lived tokens, without storing long-term secrets.</td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html">IAM outbound identity federation</a></td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html">Temporary security credentials in IAM</a></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Grant an IoT device access to AWS.</td><td><a href="https://docs.aws.amazon.com/iot/latest/developerguide/iot-thing-management.html">AWS IoT Device Management</a></td><td></td></tr>
  <tr><td>Developer</td><td>Perform service-to-service authentication and authorization in my application running solely in AWS.</td><td><a href="https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html">Amazon VPC Lattice</a></td><td><a href="https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html">Amazon API Gateway</a> with <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html">AWS Signature Version 4 authentication</a><br /><a href="https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html">AWS PrivateLink</a></td></tr>
  <tr><td>Developer</td><td>Perform service-to-service authentication and authorization in my application with components in various cloud environments.</td><td><a href="https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html">Amazon Cognito</a></td><td><a href="https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html">Amazon Verified Permissions</a></td></tr>
  <tr><td colspan="4"><b>Customer end-users (applications you build)</b></td></tr>
  <tr><td>Developer</td><td>Build sign-up, sign-in, and access control for customers into my own web or mobile application.</td><td><a href="https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html">Amazon Cognito</a></td><td></td></tr>
  <tr><td>Developer</td><td>Add fine-grained authorization to my applications.</td><td><a href="https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html">Amazon Verified Permissions</a></td><td></td></tr>
  <tr><td colspan="4"><b>AI agents</b></td></tr>
  <tr><td>Developer</td><td>Give your customers access to your AI application, and manage the identities of AI agents.</td><td><a href="https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html">Amazon Bedrock AgentCore Identity</a></td><td><a href="https://aws.amazon.com/bedrock/agentcore/">Amazon Bedrock AgentCore</a></td></tr>
  <tr><td colspan="4"><b>Cross-cutting complements</b><br />The following capabilities complement a chosen identity service rather than being alternatives to it. Use them together with the service you choose.</td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Apply account-level guardrails and governance across my organization.</td><td><a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html">AWS Organizations</a> service control policies (SCPs) and resource control policies (RCPs)</td><td><a href="https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html">AWS Control Tower</a><br /><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html">Centralize root access for member accounts</a><br /><a href="https://docs.aws.amazon.com/ram/latest/userguide/what-is.html">AWS Resource Access Manager</a></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Analyze and refine permissions toward least privilege, and verify who can access critical AWS resources.</td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html">IAM Access Analyzer</a></td><td></td></tr>
  <tr><td>Cloud/Identity administrator</td><td>Establish a data perimeter to enforce my organization's security requirements.</td><td><a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_data-perimeters.html">IAM permissions guardrails using data perimeters</a></td><td><a href="https://aws.amazon.com/identity/data-perimeters-on-aws/">Data perimeters on AWS</a></td></tr>
</tbody>
</table>

## Use AWS identity services
<a name="use"></a>

### For you and your workforce
<a name="for-your-workforce"></a>

#### IAM Identity Center
<a name="for-your-workforce-identity-center"></a>

IAM Identity Center helps you configure the single sign-on experience of your employees from your existing identity provider to user-facing AWS applications, such as Amazon Q and Amazon SageMaker AI, and to the AWS Management Console, including any AWS accounts that are assigned to your employees. With a single connection of your identity provider, you can scale your use of AWS applications as much as your business requires, and offer a continuous user experience across applications.

With IAM Identity Center, AWS applications such as Amazon Q can provide your users with personalized experiences, such as a dashboard showing what a user was working on when they last signed in. Data service owners, such as an Amazon Redshift administrator, can define permissions and audit access to data in AWS by the users in your directory. AWS data and analytics services can recognize your employees by their directory identities. For more information, see [Application access](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html) in the AWS IAM Identity Center User Guide.

An [*organization instance*](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center can help you manage your workforce access to AWS accounts as well. It lets you assign permissions to users and provision the permissions to multiple accounts from a central place. For more information, see [AWS account access](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html) in the AWS IAM Identity Center User Guide.

To assign account access, you can use the IAM roles that you create and manage through [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html). You can also use roles that AWS provisions and maintains through [permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html). You can use them on their own or together. For more information about securing workforce access, see [Security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the IAM User Guide.

You can use AWS Directory Service as an identity source for IAM Identity Center, so your workforce can sign in with their existing Microsoft Active Directory credentials.

IAM Identity Center supports multi-Region directory replication, which keeps your workforce sign-in and access available if a Region is impaired. With a multi-Region instance, trusted identity propagation also works across the Regions where you replicate the instance. A user who authenticates in one Region can then reach AWS services in other Regions for cross-Region data access. For more information, see [Deploying and managing applications across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.html).

To control the network paths used to reach IAM Identity Center, you can use Amazon VPC endpoints and network access controls.

#### Federation with IAM
<a name="federation-with-iam"></a>

You can also use IAM to federate workforce users through your identity provider to specific AWS accounts. Users assume IAM roles to perform scoped actions on the AWS resources in the account. You can federate with an identity provider that provides identity information using either OpenID Connect (OIDC) or SAML 2.0. For more information, see [Identity providers and federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html).

### For your workloads
<a name="for-your-workloads"></a>

#### IAM
<a name="for-your-workloads-iam"></a>

IAM lets your workload assume IAM roles with temporary security credentials to use AWS APIs and perform scoped actions on AWS resources. For example, they let workloads run code on compute services such as Amazon EC2 or Lambda. For more information, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide.

When a request is denied, IAM helps you diagnose the cause. The access-denied message can include the type and Amazon Resource Name (ARN) of the policy responsible for the denial, such as a service control policy. For the full authorization context behind a denied request, you can use IAM Access Troubleshooter (Preview). For more information, see [Troubleshoot access denied error messages](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html).

#### IAM Access Analyzer
<a name="for-your-workloads-access-analyzer"></a>

IAM Access Analyzer guides you to least privilege by providing features to set, verify, and refine permissions. It helps you implement your access management strategy by analyzing external, internal, and unused access, and validating that your IAM policies match your specified security standards. Use IAM Access Analyzer to do the following:
+ [Generate least-privilege policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html) based on access activity
+ [Validate that your policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-checks-validating-policies.html) match IAM best practices and your security standards
+ Verify who can access what and [detect unintended public and cross-account access](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-external)
+ [Verify internal access to critical resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-internal) by identifying which IAM roles and users within your AWS organization have access to critical resources such as Amazon S3 buckets, Amazon DynamoDB tables, and Amazon RDS snapshots.
+ Refine permissions by [identifying unused access](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-unused) in your IAM policies

The following image shows the IAM Access Analyzer dashboard with external and internal access findings.

![Dashboard showing external and internal access findings in IAM Access Analyzer](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/analyzer-findings-01.png)

The following image shows unused access findings in the IAM Access Analyzer dashboard.

![Dashboard showing unused access findings analysis with 100 active findings, including 40 unused roles, 15 unused credentials, and 45 unused permissions.](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/unused-access-analyzer-dashboard.png)

#### IAM Roles Anywhere
<a name="for-your-workloads-iam-roles-anywhere"></a>

IAM Roles Anywhere extends the capabilities of IAM to on-premises and hybrid cloud workloads. Use it to get temporary security credentials and to use the same IAM policies and IAM roles that you use for AWS workloads.

Choose IAM Roles Anywhere when your workload runs outside AWS and can present X.509 certificates from your public key infrastructure (PKI). If your workload instead presents OpenID Connect (OIDC) or SAML tokens, use AWS Security Token Service web identity federation. If your workload runs in AWS and must call an external service, another cloud, or a SaaS platform, use IAM outbound identity federation. The following section, [Federation between AWS and external environments](#for-your-workloads-federation), describes these federation directions.

#### Federation between AWS and external environments
<a name="for-your-workloads-federation"></a>

You can federate identities in two directions, depending on which way the access flows:
+ **Into AWS (inbound):** To let code in another cloud or external environment access AWS, your workload presents a token from an external identity provider. It then calls [AWS Security Token Service AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html) to assume an IAM role and receive temporary security credentials.
+ **Out of AWS (outbound):** To let your AWS workloads access external services, other clouds, or SaaS platforms, use IAM outbound identity federation. Your workload requests a short-lived, cryptographically signed JSON Web Token (JWT) that asserts its AWS identity. You don't store long-term secrets, such as API keys. The external service verifies the token and makes its own authentication and authorization decisions. You control which workloads can request tokens and the token properties with IAM policies, and CloudTrail logs token requests. For more information, see [Federating AWS identities to external services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html).

#### AWS Directory Service
<a name="for-your-workloads-ad"></a>

AWS Directory Service for Microsoft Active Directory, also known as AWS Managed Microsoft AD, is a highly available, fully managed Microsoft Active Directory (AD) service. It extends your on-premises Microsoft AD configurations to AWS so that your Microsoft Windows on-premises workloads can communicate with your AWS resources. Using AWS Managed Microsoft AD, you can join to your domain AWS resources such as Amazon EC2 instances, Amazon WorkSpaces managed desktops, and Amazon RDS for Microsoft SQL Server.

### For the applications you build
<a name="for-your-applications"></a>

#### Amazon Cognito
<a name="for-your-applications-cognito"></a>

Amazon Cognito helps your developers implement customer identity and access management (CIAM) in the web and mobile applications that they develop. It is a scalable service they can use in your applications to manage users, authenticate, and authorize their access. In addition to CIAM, Amazon Cognito supports service-to-service authentication and authorization within your applications. It scales to millions of users across devices, and processes more than 100 billion authentications per month.

Amazon Cognito supports modern sign-in experiences, including passwordless sign-in with one-time passwords and passkeys. It also offers managed login, a hosted web front end for sign-up, sign-in, and password reset. For service-to-service and application integrations, Amazon Cognito supports OAuth 2.0 flows, including token exchange, and user pool session management. For more information, see [Configure authentication methods for managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-managedlogin.html).

#### Verified Permissions
<a name="for-your-applications-verified-permissions"></a>

Amazon Verified Permissions is a fully managed authorization service, which uses the easy-to-understand [Cedar policy language](https://www.cedarpolicy.com/en) for fine-grained permissions. Authorization decisions are verified formally by using automated reasoning. With Verified Permissions, developers can externalize authorization, align it with [Zero Trust principles](https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-zero-trust-architecture/zero-trust-principles.html), and centralize policy management. Security and audit teams can better analyze and audit who has access to what within your applications.

To manage policies at scale, Verified Permissions provides [policy templates and template-linked policies](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html). With a template, you define a policy once and apply it to many principals and resources, and you can name templates for easier reference. This helps simplify policy management for multi-tenant applications. For AI agents, two complementary layers work together. Amazon Bedrock AgentCore uses the Cedar policy language to control which tools an agent can invoke at the AgentCore Gateway. It evaluates each agent-to-tool request under a default-deny model. Verified Permissions provides fine-grained, resource-level authorization for your application, evaluating one principal, an action, a resource, and context in each Cedar authorization request.

The following image shows an example of permissions policy details from Verified Permissions and to whom the policy grants access.

![An AWS policy configuration showing a permission that allows SalesTeam members to maintain customer account data.](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/customer-data-policy.png)

### For AI agents
<a name="for-ai-agents"></a>

#### Amazon Bedrock AgentCore Identity
<a name="for-ai-agents-agentcore-identity"></a>

Amazon Bedrock AgentCore Identity helps you manage authentication and authorization for AI agents and the tools they call. It provides identity-aware access and a secure token vault for storing credentials. For inbound access, it controls how callers authenticate to your agents using AWS IAM or JSON Web Tokens (JWTs) from an external identity provider. For outbound access, it manages the credentials that agents use to call downstream AWS services and external services. You can integrate it with identity providers such as Amazon Cognito. For more information, see [Amazon Bedrock AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html).

## Explore other AWS services
<a name="explore"></a>

This section suggests additional services you should consider.
+ [AWS Control Tower](https://aws.amazon.com/controltower) - Lets you set up a well-architected, multi-account AWS environment based on security and compliance best practices, and to manage it at scale.
+ [AWS Organizations](https://aws.amazon.com/organizations) - Helps you centrally manage and govern multiple AWS accounts, and apply policies across your organization.
+ [AWS Resource Access Manager](https://aws.amazon.com/ram) - Helps you share your resources across AWS accounts.
+ [Amazon VPC Lattice](https://aws.amazon.com/vpc/lattice) - Lets you connect, secure, and monitor services and resources for your application.
+ [Amazon API Gateway](https://aws.amazon.com/api-gateway) - Lets you create, publish, maintain, monitor, and secure REST, HTTP, and WebSocket APIs.
+ [AWS IoT Device Management](https://aws.amazon.com/iot-device-management) - Lets you onboard, organize, and manage Internet of Things (IoT) devices.
+ [AWS IoT Greengrass](https://aws.amazon.com/greengrass) - Lets you build, deploy, and manage IoT device software.

## Additional resources
<a name="resources"></a>

 User guides with specific deployment guidance for AWS identity services:
+ [AWS Identity and Access Management (IAM)](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
  + [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html)
  + [IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html#id_roles_providers_iam)
  + [Federating AWS identities to external services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html)
  + [AWS STS API Reference](https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html)
+ [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
  + [Trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html)
  + [Deploying and managing applications across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-application-use.html)
+ [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
  + [Policy generation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html)
  + [Policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-checks-validating-policies.html)
  + [Unused permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-unused)
  + [External access](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-external)
  + [Internal access](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html#access-analyzer-work-with-findings-internal)
+ [AWS Directory Service](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html)
+ [IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html)
+ [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html)
+ [Amazon Verified Permissions](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html)
+ [Amazon Bedrock AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html)

 AWS Security Blog posts with use case specific guidance:
+ [How to use AWS managed applications with IAM Identity Center (Amazon Q)](https://aws.amazon.com/blogs/security/how-to-use-aws-managed-applications-with-iam-identity-center/)
+ [Cloud infrastructure entitlement management in AWS](https://aws.amazon.com/blogs/security/cloud-infrastructure-entitlement-management-in-aws/)
+ [Customize the scope of IAM Access Analyzer unused access analysis](https://aws.amazon.com/blogs/security/customize-the-scope-of-iam-access-analyzer-unused-access-analysis/)
+ [Use IAM roles to connect GitHub actions to actions in AWS](https://aws.amazon.com/blogs/security/use-iam-roles-to-connect-github-actions-to-actions-in-aws/)
+ [Planning for your IAM Roles Anywhere deployment](https://aws.amazon.com/blogs/security/planning-for-your-iam-roles-anywhere-deployment/)
+ [How to monitor, optimize, and secure Amazon Cognito machine-to-machine authorization](https://aws.amazon.com/blogs/security/how-to-monitor-optimize-and-secure-amazon-cognito-machine-to-machine-authorization/)
+ [How to support OpenID AuthZEN requests with Amazon Verified Permissions](https://aws.amazon.com/blogs/security/how-to-support-openid-authzen-requests-with-amazon-verified-permissions/)
+ [Approaches for authenticating external applications in a machine-to-machine scenario](https://aws.amazon.com/blogs/security/approaches-for-authenticating-external-applications-in-a-machine-to-machine-scenario/)
+ [Blog Post Series: Establishing a Data Perimeter on AWS](https://aws.amazon.com/identity/data-perimeters-blog-post-series/)
+ [Verify internal access to critical AWS resources with new IAM Access Analyzer capabilities](https://aws.amazon.com/blogs/aws/verify-internal-access-to-critical-aws-resources-with-new-iam-access-analyzer-capabilities/)
