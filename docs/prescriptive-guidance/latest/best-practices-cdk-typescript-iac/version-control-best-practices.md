---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/version-control-best-practices.html
---

# Use release and version control for constructs

## Version control for the AWS CDK
<a name="version-control-for-the-9999999999999999cdk-.a7006722-6624-5223-a5bf-035e86906692"></a>

Multiple teams can create common AWS CDK constructs and share them across an organization. Typically, developers release new features or bug fixes in their common AWS CDK constructs. AWS CDK applications or any other existing AWS CDK constructs use these constructs as dependencies. For this reason, it's important that developers update and release their constructs independently with proper semantic versions. Downstream AWS CDK applications or other AWS CDK constructs can update their dependency to use the newly released AWS CDK construct version.

Semantic versioning (SemVer) is a set of rules for assigning unique version numbers to software. The version number format is as follows:
+ A MAJOR version consists of incompatible API changes or a breaking change.
+ A MINOR version consists of functionality that's added in a backwards-compatible manner.
+ A PATCH version consists of backwards-compatible bug fixes.

For more information on semantic versioning, see [Semantic Versioning Specification (SemVer)](https://semver.org/) in the Semantic Versioning documentation.

## Repository and packaging for AWS CDK constructs
<a name="repository-and-packaging-for-9999999999999999cdk--constructs.15718dcc-e597-5b67-8eac-352e54d4c210"></a>

As AWS CDK constructs are developed by different teams and are used by multiple AWS CDK applications, you can use a separate repository for each AWS CDK construct. This also can help you enforce access control. Each repository could contain all the source code related to the same AWS CDK construct along with all of its dependencies. By keeping a single application (that is, an AWS CDK construct) in a single repository, you can decrease the scope of impact of changes during deployment.

The AWS CDK not only generates CloudFormation templates for deploying infrastructure, but it also bundles runtime assets like Lambda functions and Docker images and deploys them alongside your infrastructure. You can combine the code that defines your infrastructure and the code that implements your runtime logic into a single construct, and we recommend this approach. These two kinds of code don't need to live in separate repositories or even in separate packages.

To consume packages across repository boundaries, you must have a private package repository—similar to npm, PyPI, or Maven Central, but internal to your organization. You must also have a release process that builds, tests, and publishes the package to the private package repository. You can create private repositories, such as a PyPI server, by using a local virtual machine (VM) or Amazon S3. When you design or create a private package registry, consider the availability and scalability requirements to reduce the risk of service disruption. A serverless managed service that's hosted in the cloud to store packages can help reduce the maintenance overhead. For example, you can use [AWS CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/) to host packages for many popular programming languages. You can also use CodeArtifact to set external repository connections and replicate them within CodeArtifact.

Dependencies on packages in the package repository are managed by your language's package manager (for example, npm for TypeScript or JavaScript applications). Your package manager makes sure that builds are repeatable by recording the specific versions of every package your application depends on and then lets you upgrade those dependencies in a controlled manner, as the following diagram shows.

![Dependencies](https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/images/guide-img/b7d5d887-7172-4d47-9f1f-1cf7ae181482/images/5a85d0ba-77f0-4553-be4e-711b03e14933.png)

## Construct releasing for the AWS CDK
<a name="construct-releasing-for-the-9999999999999999cdk-.f67e22c1-7f10-55bb-881a-4bc4f4d24634"></a>

We recommend that you create your own automated pipeline to build and release new AWS CDK construct versions. If you have a pull request approval process in place, when you commit and push your source code into the main branch of the repository, the pipeline can build and create a release candidate version. The pipeline can push that version to CodeArtifact for testing before you release the production-ready version. Optionally, you can test your new AWS CDK construct version locally before you merge the code into the main branch. Merging the code causes the pipeline to release the production-ready version. Test shared constructs and packages independently of the consuming application, as if you were releasing them to the public.

The following diagram shows a sample AWS CDK version release pipeline.

![Release pipeline](https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/images/guide-img/b7d5d887-7172-4d47-9f1f-1cf7ae181482/images/774bf06e-57df-424d-81fe-9ec8317aaa1f.png)

You can use the following sample commands to build, test, and publish npm packages. First, sign in to the artifact repository by running the following command.

```
aws codeartifact login --tool npm --domain <Domain Name> --domain-owner $(aws sts get-caller-identity --output text --query 'Account')  \
--repository <Repository Name> --region <AWS Region Name>
```

Then, complete the following steps:

1. Install the required packages based on the `package.json`** **file: `npm install`

1. Create the release candidate version: `npm version prerelease --preid rc`

1. Build the npm package: `npm run build`

1. Test the npm package: `npm run test`

1. Publish the npm package: `npm publish`
