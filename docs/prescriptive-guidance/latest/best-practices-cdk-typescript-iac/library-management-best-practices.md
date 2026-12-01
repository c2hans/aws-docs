---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/library-management-best-practices.html
---

# Enforce library version management

Lifecycle management is a significant challenge when you're maintaining AWS CDK code bases. For example, assume that you start an AWS CDK project with version 1.97 and then version 1.169 becomes available later. Version 1.169 offers new features and bug fixes, but you have deployed your infrastructure by using the old version. Now, updating the constructs becomes challenging as this gap increases because of the breaking changes that could be introduced in new versions. This can be a challenge if you have many resources in your environment. The pattern introduced in this section can help you manage your AWS CDK library version by using automation. Here's the workflow of this pattern:

1. When you launch a new AWS Service Catalog product, the `package.json` file stores the AWS CDK library version and its dependencies.

1. You deploy a common pipeline that keeps track of all the repositories so that you can apply automatic upgrades to them if there are no breaking changes.

1. An AWS CodeBuild stage checks for the dependency tree and looks for the breaking changes.

1. The pipeline creates a feature branch and then runs `cdk synth` with the new version to confirm there are no errors.

1. The pipeline deploys the new version in the test environment and then runs an integration test to confirm that the deployment is healthy.

1. You can use two Amazon Simple Queue Service (Amazon SQS) queues to keep track of the stacks. You can review the stacks manually in the exception queue and address breaking changes. You can merge and release items that pass the integration test.
