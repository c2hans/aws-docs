---
source_url: https://docs.aws.amazon.com/solutions/deploying-a-poc-for-amazon-fsx-for-netapp-ontap/index.html
---

---
title: 'Deploy a PoC for Amazon FSx for NetApp ONTAP'
canonical_url: https://docs.aws.amazon.com/solutions/deploying-a-poc-for-amazon-fsx-for-netapp-ontap/
source: aws-documentation
generated_on: 2026-11-27
---

# Deploy a PoC for Amazon FSx for NetApp ONTAP

## Overview

This Guidance helps you run a focused proof of concept for Amazon FSx for NetApp ONTAP so you can judge its fit for your workload across performance, scalability, integration, and functionality. Using the provided AWS CloudFormation templates and configuration guidance, you deploy a repeatable test environment in a single Availability Zone or a multi-AZ high availability pair, and choose a high-performance file system or a cost-optimized one for functional testing. A test client reached through Session Manager runs functional and performance tests with your own tools or the examples provided, and you tear the environment down in one step.

## Benefits

### Stand up a PoC fast

Deploy a complete Amazon FSx for NetApp ONTAP test environment from a single AWS CloudFormation stack, then tear it down in one step when the evaluation ends. You begin testing right away instead of manually building the network, compute, and storage, and every deployment is reproducible.

### Compare tiering and failover

Measure functional and performance behavior from a dedicated EC2 test client, and compare three capacity pool tiering policies side by side on the same file system. You validate Multi-AZ failover against your own success criteria, so sizing and durability decisions rest on real workload results.

### Test without exposing access

Reach the test client through Session Manager, a capability of AWS Systems Manager, so the private subnet needs no bastion host, public IP address, or open SSH port. You evaluate the file system inside a private network and keep the PoC's access footprint small.

## How it works

This architecture diagram illustrates how to build and operate Deploy a PoC for Amazon FSx for NetApp ONTAP on AWS. It shows the key components and their interactions. [Download the architecture diagram](downloads/deploy-a-poc-for-amazon-fsx-for-netapp-ontap.pdf)

### Single-AZ Deployment

Step 1The user signs in to the AWS Management Console and deploys this Guidance's template as an AWS CloudFormation stack. That one stack creates everything inside the Region boundary, so the environment is reproducible and can be torn down in a single step.

Step 2An Amazon Virtual Private Cloud (Amazon VPC) provides the network boundary, divided into a public and a private subnet. Both the test client and the file system sit in the private subnet.

Step 3A NAT gateway in the public subnet routes outbound traffic from the private subnet through the internet gateway, so the client can fetch operating system updates and benchmarking tools.

Step 4The user opens a shell on the test client using Session Manager, a capability of AWS Systems Manager. The instance establishes the session outbound, so the private subnet needs no bastion host, public IP address, or open SSH port.

Step 5An Amazon Elastic Compute Cloud (Amazon EC2) instance hosts the test client, from which you run functional and performance tests.

Step 6The client mounts the ONTAP volumes over Network File System (NFS) using the storage virtual machine's endpoint. Client and file system share an Availability Zone, so the path stays local.

Step 7Amazon FSx for NetApp ONTAP serves the data through one storage virtual machine (SVM) and three volumes, each set to a different capacity pool tiering policy so you can compare tiering behavior side by side during the PoC.

Step 8Applications can use an Amazon S3 access point attached to an Amazon FSx for NetApp ONTAP volume to perform S3 object operations, such as GetObject and PutObject, against the same file data

Step 9The test client can access the S3 access point through a gateway VPC endpoint for Amazon S3, without using an internet gateway or NAT device.

### Multi-AZ Deployment

Step 1The user signs in to the AWS Management Console and deploys this Guidance's template as an AWS CloudFormation stack. That one stack creates everything inside the Region boundary, so the environment is reproducible and can be torn down in a single step.

Step 2An Amazon Virtual Private Cloud (Amazon VPC) provides the network boundary, divided into public and private subnets across two Availability Zones. Both the test client and the file system sit in a private subnet.

Step 3A NAT gateway in the public subnet routes outbound traffic from both private subnets through the internet gateway, so the client can fetch operating system updates and benchmarking tools.

Step 4The user opens a shell on the test client using Session Manager, a capability of AWS Systems Manager. The instance establishes the session outbound, so the private subnet needs no bastion host, public IP address, or open SSH port.

Step 5An Amazon Elastic Compute Cloud (Amazon EC2) instance hosts the test client, from which you run functional and performance tests.

Step 6The client mounts the ONTAP volumes over Network File System (NFS) using the storage virtual machine's endpoint, which resolves to whichever file server is currently active, in this case, the one in the client's own Availability Zone.

Step 7Amazon FSx for NetApp ONTAP serves the data through one storage virtual machine (SVM) and three volumes, each set to a different capacity pool tiering policy so you can compare tiering behavior side by side during the PoC.

Step 8The two file servers form a high availability (HA) pair, one per Availability Zone, with writes replicated synchronously between them. If the active server becomes unavailable, the SVM endpoints move to its partner automatically.

## Deploy with confidence

Everything you need to launch this Guidance in your account is right here.

- **Let's make it happen**: Ready to deploy? Review the sample code on GitHub for detailed deployment instructions to deploy as-is or customize to fit your needs.

[Go to sample code](https://github.com/aws-solutions-library-samples/guidance-for-deploying-a-poc-for-amazon-fsx-for-netapp-ontap)

[Read usage guidelines](/solutions/guidance-disclaimers/)
