---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/cli_2_imagebuilder_code_examples.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Image Builder examples using AWS CLI

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Image Builder.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

**Topics**
+ [Actions](#actions)

## Actions
<a name="actions"></a>

### `cancel-image-creation`
<a name="imagebuilder_CancelImageCreation_cli_2_topic"></a>

The following code example shows how to use `cancel-image-creation`.

**AWS CLI**
**To cancel an image build**
The following `cancel-image-creation` example cancels a build that is in progress for the specified image build version.

```
aws imagebuilder cancel-image-creation \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Create custom images with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-images.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CancelImageCreation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/cancel-image-creation.html) in *AWS CLI Command Reference*.

### `cancel-lifecycle-execution`
<a name="imagebuilder_CancelLifecycleExecution_cli_2_topic"></a>

The following code example shows how to use `cancel-lifecycle-execution`.

**AWS CLI**
**To cancel a lifecycle execution**
The following `cancel-lifecycle-execution` example cancels the scheduled resource state update associated with the specified lifecycle execution ID before it runs.

```
aws imagebuilder cancel-lifecycle-execution \
    --lifecycle-execution-id {{lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "lifecycleExecutionId": "lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [How lifecycle policy execution works](https://docs.aws.amazon.com/imagebuilder/latest/userguide/lifecycle-policy-execution.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CancelLifecycleExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/cancel-lifecycle-execution.html) in *AWS CLI Command Reference*.

### `create-component`
<a name="imagebuilder_CreateComponent_cli_2_topic"></a>

The following code example shows how to use `create-component`.

**AWS CLI**
**Example 1: To create a component from a YAML document file**
The following `create-component` example creates a build component from a YAML component document file, and passes the document content in the `--data` parameter.

```
aws imagebuilder create-component \
    --name {{my-example-component}} \
    --semantic-version {{1.0.0}} \
    --description {{"Installs the latest version of my application"}} \
    --platform {{Linux}} \
    --data {{file://component-doc.yaml}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `component-doc.yaml`:

```
name: InstallMyApp
description: Installs my application
schemaVersion: 1.0
phases:
  - name: build
    steps:
      - name: InstallApp
        action: ExecuteBash
        inputs:
          commands:
            - sudo yum -y install my-app
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0"
    }
}
```
**Example 2: To create a component from a document stored in Amazon S3**
The following `create-component` example creates a component from a YAML definition document that's stored in an Amazon S3 bucket. The definition document for this component includes an `AppVersion` parameter that recipes can set when they include the component.

```
aws imagebuilder create-component \
    --name {{my-example-parameterized-component}} \
    --semantic-version {{1.0.0}} \
    --description {{"Installs a configurable version of my application"}} \
    --platform {{Linux}} \
    --uri {{s3://amzn-s3-demo-bucket/components/install-my-app.yaml}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `install-my-app.yaml`:

```
name: InstallMyApp
description: Installs a specific version of my application
schemaVersion: 1.0
parameters:
  - AppVersion:
      type: string
      default: "1.0.0"
      description: The version of the application to install.
phases:
  - name: build
    steps:
      - name: InstallApp
        action: ExecuteBash
        inputs:
          commands:
            - sudo yum -y install my-app-{{ AppVersion }}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/1.0.0/1",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/1.0.0"
    }
}
```
For more information, see [Create a custom component with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-component.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateComponent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-component.html) in *AWS CLI Command Reference*.

### `create-container-recipe`
<a name="imagebuilder_CreateContainerRecipe_cli_2_topic"></a>

The following code example shows how to use `create-container-recipe`.

**AWS CLI**
**Example 1: To create a container recipe**
The following `create-container-recipe` example creates a Docker container recipe that applies one build component, using the latest Amazon Linux container image as the parent and an existing Amazon ECR repository as the target.

```
aws imagebuilder create-container-recipe \
    --container-type {{DOCKER}} \
    --name {{my-example-container-recipe}} \
    --semantic-version {{1.0.0}} \
    --parent-image {{amazonlinux:latest}} \
    --components {{componentArn=arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-container-component/1.0.0/1}} \
    --dockerfile-template-data {{file://dockerfile-template.txt}} \
    --target-repository {{service=ECR,repositoryName=my-example-container-repo}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `dockerfile-template.txt`:

```
FROM {{{ imagebuilder:parentImage }}}
{{{ imagebuilder:environments }}}
{{{ imagebuilder:components }}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0"
    }
}
```
**Example 2: To create a container recipe with a custom build instance configuration**
The following `create-container-recipe` example creates a container recipe that customizes the Amazon EC2 instance that builds the container image. The build instance launches from an Amazon ECS-optimized instance image and uses a 40 GiB gp3 volume.

```
aws imagebuilder create-container-recipe \
    --container-type {{DOCKER}} \
    --name {{my-example-container-recipe}} \
    --semantic-version {{1.1.0}} \
    --description {{"A container recipe that builds on an ECS-optimized instance image with a larger build volume"}} \
    --parent-image {{amazonlinux:latest}} \
    --components {{componentArn=arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-container-component/1.0.0/1}} \
    --instance-configuration {{file://instance-configuration.json}} \
    --dockerfile-template-data {{file://dockerfile-template.txt}} \
    --target-repository {{service=ECR,repositoryName=my-example-container-repo}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `instance-configuration.json`:

```
{
    "image": "ami-1234567890abcdef0",
    "blockDeviceMappings": [
        {
            "deviceName": "/dev/xvda",
            "ebs": {
                "volumeSize": 40,
                "volumeType": "gp3",
                "deleteOnTermination": true
            }
        }
    ]
}
```
Contents of `dockerfile-template.txt`:

```
FROM {{{ imagebuilder:parentImage }}}
{{{ imagebuilder:environments }}}
{{{ imagebuilder:components }}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.1.0",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.1.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.1.0"
    }
}
```
For more information, see [Create a new version of a container recipe](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-container-recipes.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateContainerRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-container-recipe.html) in *AWS CLI Command Reference*.

### `create-distribution-configuration`
<a name="imagebuilder_CreateDistributionConfiguration_cli_2_topic"></a>

The following code example shows how to use `create-distribution-configuration`.

**AWS CLI**
**Example 1: To create a distribution configuration**
The following `create-distribution-configuration` example creates a distribution configuration that distributes the output AMI to two Regions. The AMI name includes the build date, so that repeated builds create unique AMI names.

```
aws imagebuilder create-distribution-configuration \
    --name {{my-example-distribution}} \
    --description {{"Copies the output AMI to a second Region"}} \
    --distributions {{file://distribution-settings.json}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `distribution-settings.json`:

```
[
    {
        "region": "us-west-2",
        "amiDistributionConfiguration": {
            "name": "my-example-image-{{ imagebuilder:buildDate }}"
        }
    },
    {
        "region": "us-east-1",
        "amiDistributionConfiguration": {
            "name": "my-example-image-{{ imagebuilder:buildDate }}"
        }
    }
]
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution"
}
```
**Example 2: To create a distribution configuration with launch permissions and a launch template update**
The following `create-distribution-configuration` example creates a distribution configuration that distributes the output AMI to two Regions. In us-east-1, it shares the AMI with another AWS account. In us-west-2, it sets the new AMI as the default version of your launch template.

```
aws imagebuilder create-distribution-configuration \
    --name {{my-example-distribution}} \
    --description {{"Distributes the output AMI to two Regions and shares it with another account"}} \
    --distributions {{file://distributions.json}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `distributions.json`:

```
[
    {
        "region": "us-west-2",
        "amiDistributionConfiguration": {
            "name": "my-example-image-{{ imagebuilder:buildDate }}"
        },
        "launchTemplateConfigurations": [
            {
                "launchTemplateId": "lt-1234567890abcdef0",
                "setDefaultVersion": true
            }
        ]
    },
    {
        "region": "us-east-1",
        "amiDistributionConfiguration": {
            "name": "my-example-image-{{ imagebuilder:buildDate }}",
            "launchPermission": {
                "userIds": ["123456789111"]
            }
        }
    }
]
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution"
}
```
For more information, see [Create and update AMI distribution configurations](https://docs.aws.amazon.com/imagebuilder/latest/userguide/cr-upd-ami-distribution-settings.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateDistributionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-distribution-configuration.html) in *AWS CLI Command Reference*.

### `create-image-pipeline`
<a name="imagebuilder_CreateImagePipeline_cli_2_topic"></a>

The following code example shows how to use `create-image-pipeline`.

**AWS CLI**
**Example 1: To create an image pipeline**
The following `create-image-pipeline` example creates a pipeline that builds a new image version every Sunday at 9:00 AM UTC, if the base image or components have updates.

```
aws imagebuilder create-image-pipeline \
    --name {{my-example-pipeline}} \
    --description {{"Builds a new version of my image every Sunday"}} \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution}} \
    --schedule '{{scheduleExpression=cron(0 9 ? * SUN *),pipelineExecutionStartCondition=EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE}}' \
    --status {{ENABLED}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline"
}
```
**Example 2: To create an image pipeline with scanning, custom workflows, and an auto-disable policy**
The following `create-image-pipeline` example creates a pipeline that uses your custom build workflow and enables image scanning. The schedule evaluates its cron expression in the America/Los\_Angeles time zone. The auto-disable policy disables the pipeline after 3 consecutive failed scheduled builds.

```
aws imagebuilder create-image-pipeline \
    --name {{my-example-pipeline}} \
    --description {{"Builds a scanned image with my custom build workflow on Sunday mornings when dependency updates are available"}} \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.1.0}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution}} \
    --workflows {{workflowArn=arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1}} \
    --execution-role {{arn:aws:iam::123456789012:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder}} \
    --image-scanning-configuration {{imageScanningEnabled=true}} \
    --schedule {{file://schedule.json}} \
    --status {{ENABLED}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `schedule.json`:

```
{
    "scheduleExpression": "cron(0 9 ? * SUN *)",
    "timezone": "America/Los_Angeles",
    "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE",
    "autoDisablePolicy": {
        "failureCount": 3
    }
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline"
}
```
For more information, see [Create an AMI image pipeline from the AWS CLI](https://docs.aws.amazon.com/imagebuilder/latest/userguide/cli-create-image-pipeline.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateImagePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-image-pipeline.html) in *AWS CLI Command Reference*.

### `create-image-recipe`
<a name="imagebuilder_CreateImageRecipe_cli_2_topic"></a>

The following code example shows how to use `create-image-recipe`.

**AWS CLI**
**Example 1: To create an image recipe**
The following `create-image-recipe` example creates an image recipe that applies a custom component on top of the latest Amazon Linux 2023 base image.

```
aws imagebuilder create-image-recipe \
    --name {{my-example-recipe}} \
    --semantic-version {{1.0.0}} \
    --description {{"An image recipe that installs my application on Amazon Linux 2023"}} \
    --parent-image {{arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x}} \
    --components {{componentArn=arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0"
    }
}
```
**Example 2: To create an image recipe with component parameters and block device mappings**
The following `create-image-recipe` example creates an image recipe that configures its components and storage. The `AppVersion` component parameter selects the application version to install. The block device mapping increases the root volume to an encrypted 30 GiB gp3 volume.

```
aws imagebuilder create-image-recipe \
    --name {{my-example-recipe}} \
    --semantic-version {{1.1.0}} \
    --description {{"Installs a specific version of my application on Amazon Linux 2023 with a larger encrypted root volume"}} \
    --parent-image {{arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x}} \
    --components {{file://components.json}} \
    --block-device-mappings {{file://block-device-mappings.json}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `components.json`:

```
[
    {
        "componentArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-parameterized-component/1.0.0/1",
        "parameters": [
            {
                "name": "AppVersion",
                "value": ["2.5.0"]
            }
        ]
    }
]
```
Contents of `block-device-mappings.json`:

```
[
    {
        "deviceName": "/dev/xvda",
        "ebs": {
            "volumeSize": 30,
            "volumeType": "gp3",
            "encrypted": true,
            "deleteOnTermination": true
        }
    }
]
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.1.0",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.1.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.1.0"
    }
}
```
For more information, see [Create a new version of an image recipe](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-image-recipes.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateImageRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-image-recipe.html) in *AWS CLI Command Reference*.

### `create-image`
<a name="imagebuilder_CreateImage_cli_2_topic"></a>

The following code example shows how to use `create-image`.

**AWS CLI**
**Example 1: To create an image**
The following `create-image` example creates a new image from the specified image recipe and infrastructure configuration.

```
aws imagebuilder create-image \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0"
    }
}
```
**Example 2: To create an image with custom build and parallel test workflows**
The following `create-image` example creates an image that uses your custom build and test workflows. It uses the Image Builder service-linked role as the execution role. Both test workflows are in the same parallel group, so they can run at the same time after the build workflow completes.

```
aws imagebuilder create-image \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --workflows {{file://workflows.json}} \
    --execution-role {{arn:aws:iam::123456789012:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `workflows.json`:

```
[
    {
        "workflowArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1"
    },
    {
        "workflowArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/test/my-example-integration-tests/1.0.0/1",
        "parallelGroup": "post-build-tests"
    },
    {
        "workflowArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/test/my-example-compliance-tests/1.0.0/1",
        "parallelGroup": "post-build-tests"
    }
]
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0"
    }
}
```
For more information, see [Create custom images with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-images.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-image.html) in *AWS CLI Command Reference*.

### `create-infrastructure-configuration`
<a name="imagebuilder_CreateInfrastructureConfiguration_cli_2_topic"></a>

The following code example shows how to use `create-infrastructure-configuration`.

**AWS CLI**
**Example 1: To create an infrastructure configuration**
The following `create-infrastructure-configuration` example creates an infrastructure configuration that gives Image Builder a choice of two instance types for its build and test instances.

```
aws imagebuilder create-infrastructure-configuration \
    --name {{my-example-infrastructure}} \
    --description {{"An infrastructure configuration for Amazon Linux builds"}} \
    --instance-profile-name {{EC2InstanceProfileForImageBuilder}} \
    --instance-types {{t3.medium}} {{t3.large}} \
    --terminate-instance-on-failure \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure"
}
```
**Example 2: To create an infrastructure configuration with instance placement and metadata options**
The following `create-infrastructure-configuration` example creates an infrastructure configuration that places your build and test instances in a single Availability Zone and requires IMDSv2 for instance metadata requests. It also applies resource tags to the resources that Image Builder creates during the build.

```
aws imagebuilder create-infrastructure-configuration \
    --name {{my-example-infrastructure}} \
    --description {{"An infrastructure configuration that pins build instances to one Availability Zone and requires IMDSv2"}} \
    --instance-profile-name {{my-example-instance-role}} \
    --placement {{availabilityZone=us-west-2a}} \
    --instance-metadata-options {{httpTokens=required,httpPutResponseHopLimit=2}} \
    --resource-tags {{CostCenter=12345,Environment=test}} \
    --terminate-instance-on-failure \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure"
}
```
For more information, see [Create an infrastructure configuration](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-infra-config.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateInfrastructureConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-infrastructure-configuration.html) in *AWS CLI Command Reference*.

### `create-lifecycle-policy`
<a name="imagebuilder_CreateLifecyclePolicy_cli_2_topic"></a>

The following code example shows how to use `create-lifecycle-policy`.

**AWS CLI**
**Example 1: To create a lifecycle policy**
The following `create-lifecycle-policy` example creates a lifecycle policy that deletes AMI-based images six months after they were created. The policy applies to images that match the specified resource tags.

```
aws imagebuilder create-lifecycle-policy \
    --name {{my-example-lifecycle-policy}} \
    --execution-role {{arn:aws:iam::123456789012:role/my-example-lifecycle-role}} \
    --resource-type {{AMI_IMAGE}} \
    --policy-details '{{[{"action":{"type":"DELETE"},"filter":{"type":"AGE","value":6,"unit":"MONTHS"}}]}}' \
    --resource-selection '{{{"tagMap":{"Environment":"test"}}}}' \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy"
}
```
**Example 2: To create a lifecycle policy with exclusion rules**
The following `create-lifecycle-policy` example creates a lifecycle policy that deletes images created from the specified recipe version after six months. The policy excludes images whose AMIs launched an instance within the last 30 days or are tagged to be retained.

```
aws imagebuilder create-lifecycle-policy \
    --name {{my-example-lifecycle-policy}} \
    --execution-role {{arn:aws:iam::123456789012:role/my-example-lifecycle-role}} \
    --resource-type {{AMI_IMAGE}} \
    --policy-details {{file://policy-details.json}} \
    --resource-selection '{{{"recipes":[{"name":"my-example-recipe","semanticVersion":"1.0.0"}]}}}' \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `policy-details.json`:

```
[
    {
        "action": {
            "type": "DELETE"
        },
        "filter": {
            "type": "AGE",
            "value": 6,
            "unit": "MONTHS"
        },
        "exclusionRules": {
            "amis": {
                "lastLaunched": {
                    "value": 30,
                    "unit": "DAYS"
                },
                "tagMap": {
                    "Retention": "keep"
                }
            }
        }
    }
]
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy"
}
```
For more information, see [Create lifecycle policies](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-lifecycle-policies.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-lifecycle-policy.html) in *AWS CLI Command Reference*.

### `create-workflow`
<a name="imagebuilder_CreateWorkflow_cli_2_topic"></a>

The following code example shows how to use `create-workflow`.

**AWS CLI**
**To create a build workflow**
The following `create-workflow` example creates a build workflow from a YAML workflow document that defines the steps that run during the build phase of an image build.

```
aws imagebuilder create-workflow \
    --name {{my-example-workflow}} \
    --semantic-version {{1.0.0}} \
    --description {{"Workflow to build an AMI"}} \
    --type {{BUILD}} \
    --data {{file://workflow-doc.yaml}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `workflow-doc.yaml`:

```
name: my-example-workflow
description: Workflow to build an AMI
schemaVersion: 1.0
steps:
  - name: LaunchBuildInstance
    action: LaunchInstance
    onFailure: Abort
    inputs:
      waitFor: ssmAgent
  - name: ApplyBuildComponents
    action: ExecuteComponents
    onFailure: Abort
    inputs:
      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId
  - name: CreateOutputAMI
    action: CreateImage
    onFailure: Abort
    inputs:
      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId
  - name: TerminateBuildInstance
    action: TerminateInstance
    onFailure: Continue
    inputs:
      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1",
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0"
    }
}
```
For more information, see [Create an image workflow](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-workflow-create-resource.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [CreateWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/create-workflow.html) in *AWS CLI Command Reference*.

### `delete-component`
<a name="imagebuilder_DeleteComponent_cli_2_topic"></a>

The following code example shows how to use `delete-component`.

**AWS CLI**
**To delete a component build version**
The following `delete-component` example deletes the specified component build version. The ARN identifies a single build version; to remove a component entirely, delete each of its build versions.

```
aws imagebuilder delete-component \
    --component-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteComponent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-component.html) in *AWS CLI Command Reference*.

### `delete-container-recipe`
<a name="imagebuilder_DeleteContainerRecipe_cli_2_topic"></a>

The following code example shows how to use `delete-container-recipe`.

**AWS CLI**
**To delete a container recipe**
The following `delete-container-recipe` example deletes the specified container recipe version.

```
aws imagebuilder delete-container-recipe \
    --container-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteContainerRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-container-recipe.html) in *AWS CLI Command Reference*.

### `delete-distribution-configuration`
<a name="imagebuilder_DeleteDistributionConfiguration_cli_2_topic"></a>

The following code example shows how to use `delete-distribution-configuration`.

**AWS CLI**
**To delete a distribution configuration**
The following `delete-distribution-configuration` example deletes the specified distribution configuration.

```
aws imagebuilder delete-distribution-configuration \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution-configuration}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution-configuration"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteDistributionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-distribution-configuration.html) in *AWS CLI Command Reference*.

### `delete-image-pipeline`
<a name="imagebuilder_DeleteImagePipeline_cli_2_topic"></a>

The following code example shows how to use `delete-image-pipeline`.

**AWS CLI**
**To delete an image pipeline**
The following `delete-image-pipeline` example deletes the specified image pipeline. Images that the pipeline created remain in your account.

```
aws imagebuilder delete-image-pipeline \
    --image-pipeline-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteImagePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-image-pipeline.html) in *AWS CLI Command Reference*.

### `delete-image-recipe`
<a name="imagebuilder_DeleteImageRecipe_cli_2_topic"></a>

The following code example shows how to use `delete-image-recipe`.

**AWS CLI**
**To delete an image recipe**
The following `delete-image-recipe` example deletes the specified image recipe version.

```
aws imagebuilder delete-image-recipe \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteImageRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-image-recipe.html) in *AWS CLI Command Reference*.

### `delete-image`
<a name="imagebuilder_DeleteImage_cli_2_topic"></a>

The following code example shows how to use `delete-image`.

**AWS CLI**
**To delete an image build version**
The following `delete-image` example deletes the Image Builder image record for the specified build version. EC2 AMIs or ECR container images that the build created aren't removed.

```
aws imagebuilder delete-image \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-image.html) in *AWS CLI Command Reference*.

### `delete-infrastructure-configuration`
<a name="imagebuilder_DeleteInfrastructureConfiguration_cli_2_topic"></a>

The following code example shows how to use `delete-infrastructure-configuration`.

**AWS CLI**
**To delete an infrastructure configuration**
The following `delete-infrastructure-configuration` example deletes the infrastructure configuration with the specified ARN.

```
aws imagebuilder delete-infrastructure-configuration \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure"
}
```
For more information, see [Delete an infrastructure configuration](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-infra-config.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteInfrastructureConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-infrastructure-configuration.html) in *AWS CLI Command Reference*.

### `delete-lifecycle-policy`
<a name="imagebuilder_DeleteLifecyclePolicy_cli_2_topic"></a>

The following code example shows how to use `delete-lifecycle-policy`.

**AWS CLI**
**To delete a lifecycle policy**
The following `delete-lifecycle-policy` example deletes the specified lifecycle policy.

```
aws imagebuilder delete-lifecycle-policy \
    --lifecycle-policy-arn {{arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy}}
```
Output:

```
{
    "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy"
}
```
For more information, see [Manage lifecycle policies for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-lifecycles.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-lifecycle-policy.html) in *AWS CLI Command Reference*.

### `delete-workflow`
<a name="imagebuilder_DeleteWorkflow_cli_2_topic"></a>

The following code example shows how to use `delete-workflow`.

**AWS CLI**
**To delete a workflow build version**
The following `delete-workflow` example deletes the workflow build version that the ARN specifies.

```
aws imagebuilder delete-workflow \
    --workflow-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1}}
```
Output:

```
{
    "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1"
}
```
For more information, see [Delete outdated or unused Image Builder resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/delete-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DeleteWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/delete-workflow.html) in *AWS CLI Command Reference*.

### `distribute-image`
<a name="imagebuilder_DistributeImage_cli_2_topic"></a>

The following code example shows how to use `distribute-image`.

**AWS CLI**
**To distribute an existing AMI**
The following `distribute-image` example distributes an AMI that you own to the targets defined in the specified distribution configuration. It returns the ARN of a new Image Builder image resource that you can use with `get-image` to monitor distribution progress.

```
aws imagebuilder distribute-image \
    --source-image {{ami-1234567890abcdef0}} \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution-configuration}} \
    --execution-role {{arn:aws:iam::123456789012:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-source-ami/1.0.0/1"
}
```
For more information, see [Manage Image Builder distribution settings](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-distribution-settings.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [DistributeImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/distribute-image.html) in *AWS CLI Command Reference*.

### `get-component-policy`
<a name="imagebuilder_GetComponentPolicy_cli_2_topic"></a>

The following code example shows how to use `get-component-policy`.

**AWS CLI**
**To get the resource policy for a component**
The following `get-component-policy` example retrieves the resource policy that's applied to a component that the owner shared with another account. The `policy` field in the response contains the policy as a JSON text string.

```
aws imagebuilder get-component-policy \
    --component-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-shared-component/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::123456789111:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:123456789012:component/my-shared-component/1.0.0/1\"]}]}"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetComponentPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-component-policy.html) in *AWS CLI Command Reference*.

### `get-component`
<a name="imagebuilder_GetComponent_cli_2_topic"></a>

The following code example shows how to use `get-component`.

**AWS CLI**
**To get the details of a component build version**
The following `get-component` example retrieves the details of a component build version. The `data` field in the response contains the YAML document that defines the component, decrypted for the component owner.

```
aws imagebuilder get-component \
    --component-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "component": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1",
        "name": "my-example-component",
        "version": "1.0.0",
        "description": "Installs the latest version of my application",
        "changeDescription": "Initial version",
        "type": "BUILD",
        "platform": "Linux",
        "state": {
            "status": "ACTIVE"
        },
        "owner": "123456789012",
        "data": "name: InstallMyApp\ndescription: Installs my application\nschemaVersion: 1.0\nphases:\n  - name: build\n    steps:\n      - name: InstallApp\n        action: ExecuteBash\n        inputs:\n          commands:\n            - sudo yum -y install my-app\n",
        "encrypted": true,
        "dateCreated": "2026-09-09T18:31:30.404Z",
        "tags": {}
    },
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0"
    }
}
```
For more information, see [List and view component details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/component-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetComponent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-component.html) in *AWS CLI Command Reference*.

### `get-container-recipe-policy`
<a name="imagebuilder_GetContainerRecipePolicy_cli_2_topic"></a>

The following code example shows how to use `get-container-recipe-policy`.

**AWS CLI**
**To get the policy attached to a container recipe**
The following `get-container-recipe-policy` example retrieves the resource policy for a container recipe that you shared with another AWS account. The `policy` property contains the resource-based policy document as a JSON-encoded string.

```
aws imagebuilder get-container-recipe-policy \
    --container-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe-shared/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::123456789111:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetContainerRecipePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-container-recipe-policy.html) in *AWS CLI Command Reference*.

### `get-container-recipe`
<a name="imagebuilder_GetContainerRecipe_cli_2_topic"></a>

The following code example shows how to use `get-container-recipe`.

**AWS CLI**
**To get the details of a container recipe**
The following `get-container-recipe` example retrieves the details of the specified container recipe, including the components it applies, the Dockerfile template, and the target repository.

```
aws imagebuilder get-container-recipe \
    --container-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "containerRecipe": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0",
        "containerType": "DOCKER",
        "name": "my-example-container-recipe",
        "description": "A container recipe that installs my application on Amazon Linux",
        "platform": "Linux",
        "owner": "123456789012",
        "version": "1.0.0",
        "components": [
            {
                "componentArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-container-component/1.0.0/1"
            }
        ],
        "dockerfileTemplateData": "FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
        "encrypted": true,
        "parentImage": "amazonlinux:latest",
        "dateCreated": "2026-09-09T19:32:53.983Z",
        "tags": {},
        "targetRepository": {
            "service": "ECR",
            "repositoryName": "my-example-container-repo"
        }
    },
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0"
    }
}
```
For more information, see [List and view container recipe details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipe-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetContainerRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-container-recipe.html) in *AWS CLI Command Reference*.

### `get-distribution-configuration`
<a name="imagebuilder_GetDistributionConfiguration_cli_2_topic"></a>

The following code example shows how to use `get-distribution-configuration`.

**AWS CLI**
**To get the details of a distribution configuration**
The following `get-distribution-configuration` example retrieves a distribution configuration that distributes the output AMI to two Regions.

```
aws imagebuilder get-distribution-configuration \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "distributionConfiguration": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution",
        "name": "my-example-distribution",
        "description": "Copies the output AMI to a second Region",
        "distributions": [
            {
                "region": "us-west-2",
                "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                }
            },
            {
                "region": "us-east-1",
                "amiDistributionConfiguration": {
                    "name": "my-example-image-{{ imagebuilder:buildDate }}"
                }
            }
        ],
        "timeoutMinutes": 720,
        "dateCreated": "2026-09-09T19:37:37.231Z",
        "tags": {}
    }
}
```
For more information, see [List and view distribution configuration detail](https://docs.aws.amazon.com/imagebuilder/latest/userguide/distribution-settings-detail.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetDistributionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-distribution-configuration.html) in *AWS CLI Command Reference*.

### `get-image-pipeline`
<a name="imagebuilder_GetImagePipeline_cli_2_topic"></a>

The following code example shows how to use `get-image-pipeline`.

**AWS CLI**
**To get the details of an image pipeline**
The following `get-image-pipeline` example retrieves an image pipeline that builds a new image every Sunday, including the image tests configuration and schedule start condition defaults that Image Builder applied at creation.

```
aws imagebuilder get-image-pipeline \
    --image-pipeline-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imagePipeline": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline",
        "name": "my-example-pipeline",
        "description": "Builds an Amazon Linux 2023 image every Sunday",
        "platform": "Linux",
        "enhancedImageMetadataEnabled": true,
        "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0",
        "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure",
        "imageTestsConfiguration": {
            "imageTestsEnabled": true,
            "timeoutMinutes": 720
        },
        "schedule": {
            "scheduleExpression": "cron(0 0 ? * SUN *)",
            "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
        },
        "status": "ENABLED",
        "dateCreated": "2026-09-09T19:38:26.574Z",
        "dateUpdated": "2026-09-09T19:38:26.574Z",
        "tags": {}
    }
}
```
For more information, see [List and view pipeline details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/pipeline-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetImagePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-pipeline.html) in *AWS CLI Command Reference*.

### `get-image-policy`
<a name="imagebuilder_GetImagePolicy_cli_2_topic"></a>

The following code example shows how to use `get-image-policy`.

**AWS CLI**
**To retrieve the resource policy for an image**
The following `get-image-policy` example retrieves the resource policy for an image build version that was shared with account 123456789111.

```
aws imagebuilder get-image-policy \
    --image-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::123456789111:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1\"]}]}"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetImagePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-policy.html) in *AWS CLI Command Reference*.

### `get-image-recipe-policy`
<a name="imagebuilder_GetImageRecipePolicy_cli_2_topic"></a>

The following code example shows how to use `get-image-recipe-policy`.

**AWS CLI**
**To get the resource policy for an image recipe**
The following `get-image-recipe-policy` example retrieves the resource policy that's applied to the specified image recipe. The `policy` property contains the resource-based policy document as a JSON-encoded string.

```
aws imagebuilder get-image-recipe-policy \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::123456789111:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0\"}]}"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetImageRecipePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-recipe-policy.html) in *AWS CLI Command Reference*.

### `get-image-recipe`
<a name="imagebuilder_GetImageRecipe_cli_2_topic"></a>

The following code example shows how to use `get-image-recipe`.

**AWS CLI**
**To get the details of an image recipe**
The following `get-image-recipe` example retrieves the full definition of an image recipe, including the components it applies and the base image it builds on.

```
aws imagebuilder get-image-recipe \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageRecipe": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/1.0.0",
        "name": "my-example-app-recipe",
        "description": "An image recipe that installs my application on Amazon Linux 2023",
        "platform": "Linux",
        "owner": "123456789012",
        "version": "1.0.0",
        "components": [
            {
                "componentArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-app/1.0.0/1"
            }
        ],
        "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
        "dateCreated": "2026-09-09T19:30:21.183Z",
        "tags": {},
        "workingDirectory": "/tmp"
    },
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-app-recipe/1.0.0"
    }
}
```
For more information, see [List and view image recipe details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipe-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetImageRecipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image-recipe.html) in *AWS CLI Command Reference*.

### `get-image`
<a name="imagebuilder_GetImage_cli_2_topic"></a>

The following code example shows how to use `get-image`.

**AWS CLI**
**To check the status of an image build**
The following `get-image` example retrieves an image build version to check its status while the build is running. The output is shortened to show a subset of the fields that Image Builder returns.

```
aws imagebuilder get-image \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "image": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
        "type": "AMI",
        "name": "my-example-recipe",
        "version": "1.0.0/1",
        "platform": "Linux",
        "enhancedImageMetadataEnabled": true,
        "state": {
            "status": "BUILDING"
        },
        "sourcePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline",
        "dateCreated": "2026-09-03T05:44:21.121Z",
        "tags": {}
    }
}
```
For more information, see [View image resource details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/view-image-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-image.html) in *AWS CLI Command Reference*.

### `get-infrastructure-configuration`
<a name="imagebuilder_GetInfrastructureConfiguration_cli_2_topic"></a>

The following code example shows how to use `get-infrastructure-configuration`.

**AWS CLI**
**To get the details of an infrastructure configuration**
The following `get-infrastructure-configuration` example retrieves an infrastructure configuration that specifies the instance types, instance profile, and instance metadata options that Image Builder uses for build and test instances.

```
aws imagebuilder get-infrastructure-configuration \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure-configuration}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "infrastructureConfiguration": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure-configuration",
        "name": "my-example-infrastructure-configuration",
        "description": "Infrastructure configuration for my application image builds",
        "instanceTypes": [
            "m5.large",
            "m5.xlarge"
        ],
        "instanceProfileName": "EC2InstanceProfileForImageBuilder",
        "terminateInstanceOnFailure": true,
        "dateCreated": "2026-09-09T19:36:48.933Z",
        "resourceTags": {
            "CostCenter": "12345"
        },
        "instanceMetadataOptions": {
            "httpTokens": "required",
            "httpPutResponseHopLimit": 2
        },
        "tags": {
            "Environment": "test"
        }
    }
}
```
For more information, see [List and view infrastructure configuration details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/infra-config-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetInfrastructureConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-infrastructure-configuration.html) in *AWS CLI Command Reference*.

### `get-lifecycle-execution`
<a name="imagebuilder_GetLifecycleExecution_cli_2_topic"></a>

The following code example shows how to use `get-lifecycle-execution`.

**AWS CLI**
**To get the details of a lifecycle execution**
The following `get-lifecycle-execution` example retrieves the runtime status of the specified lifecycle execution. If the execution was started by `start-resource-state-update` rather than a lifecycle policy run, the response doesn't include the `lifecyclePolicyArn` field.

```
aws imagebuilder get-lifecycle-execution \
    --lifecycle-execution-id {{lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "lifecycleExecution": {
        "lifecycleExecutionId": "lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "resourcesImpactedSummary": {
            "hasImpactedResources": false
        },
        "state": {
            "status": "IN_PROGRESS"
        },
        "startTime": "2026-09-09T21:42:29.801000+00:00"
    }
}
```
For more information, see [How lifecycle policy execution works](https://docs.aws.amazon.com/imagebuilder/latest/userguide/lifecycle-policy-execution.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetLifecycleExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-lifecycle-execution.html) in *AWS CLI Command Reference*.

### `get-lifecycle-policy`
<a name="imagebuilder_GetLifecyclePolicy_cli_2_topic"></a>

The following code example shows how to use `get-lifecycle-policy`.

**AWS CLI**
**To get the details of a lifecycle policy**
The following `get-lifecycle-policy` example retrieves the full definition of the specified lifecycle policy. For a policy that has never been updated or run, the response doesn't include the `dateUpdated` and `dateLastRun` fields.

```
aws imagebuilder get-lifecycle-policy \
    --lifecycle-policy-arn {{arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy}}
```
Output:

```
{
    "lifecyclePolicy": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-lifecycle-policy",
        "name": "my-example-lifecycle-policy",
        "description": "Deletes AMIs and snapshots for builds older than six months, keeping at least the five most recent",
        "status": "ENABLED",
        "executionRole": "arn:aws:iam::123456789012:role/my-example-lifecycle-role",
        "resourceType": "AMI_IMAGE",
        "policyDetails": [
            {
                "action": {
                    "type": "DELETE",
                    "includeResources": {
                        "amis": true,
                        "snapshots": true
                    }
                },
                "filter": {
                    "type": "AGE",
                    "value": 6,
                    "unit": "MONTHS",
                    "retainAtLeast": 5
                }
            }
        ],
        "resourceSelection": {
            "tagMap": {
                "Environment": "my-example-environment"
            }
        },
        "dateCreated": "2026-09-09T19:34:38.409000+00:00",
        "tags": {}
    }
}
```
For more information, see [View lifecycle policy details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/view-lifecycle-policy.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-lifecycle-policy.html) in *AWS CLI Command Reference*.

### `get-workflow-execution`
<a name="imagebuilder_GetWorkflowExecution_cli_2_topic"></a>

The following code example shows how to use `get-workflow-execution`.

**AWS CLI**
**To get the runtime details for a workflow execution**
The following `get-workflow-execution` example retrieves runtime status and step counts for the build workflow that ran for an image build version, using the workflow execution ID that `list-workflow-executions` returns.

```
aws imagebuilder get-workflow-execution \
    --workflow-execution-id {{wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
    "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
    "type": "BUILD",
    "status": "COMPLETED",
    "totalStepCount": 7,
    "totalStepsSucceeded": 5,
    "totalStepsFailed": 0,
    "totalStepsSkipped": 2,
    "startTime": "2026-09-09T19:12:23.175Z",
    "endTime": "2026-09-09T19:19:06.158Z"
}
```
For more information, see [Manage build, test, and distribution workflows for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetWorkflowExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-workflow-execution.html) in *AWS CLI Command Reference*.

### `get-workflow-step-execution`
<a name="imagebuilder_GetWorkflowStepExecution_cli_2_topic"></a>

The following code example shows how to use `get-workflow-step-execution`.

**AWS CLI**
**To get the runtime details of a workflow step**
The following `get-workflow-step-execution` example retrieves runtime details for the step that launched the build instance during an image build, with the step's input parameters and output values returned as JSON-encoded strings.

```
aws imagebuilder get-workflow-step-execution \
    --step-execution-id {{step-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
    "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
    "name": "LaunchBuildInstance",
    "action": "LaunchInstance",
    "status": "COMPLETED",
    "inputs": "{\"waitFor\": \"ssmAgent\"}",
    "outputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
    "startTime": "2026-09-09T19:12:23.418Z",
    "endTime": "2026-09-09T19:14:50.822Z",
    "onFailure": "Abort",
    "timeoutSeconds": 4500
}
```
For more information, see [Manage build, test, and distribution workflows for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetWorkflowStepExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-workflow-step-execution.html) in *AWS CLI Command Reference*.

### `get-workflow`
<a name="imagebuilder_GetWorkflow_cli_2_topic"></a>

The following code example shows how to use `get-workflow`.

**AWS CLI**
**To get the details of a workflow build version**
The following `get-workflow` example retrieves a workflow build version, with the decrypted YAML workflow document in the `data` field and the parameter details that Image Builder extracted from that document when the workflow was created.

```
aws imagebuilder get-workflow \
    --workflow-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1}}
```
Output:

```
{
    "workflow": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1",
        "name": "my-example-workflow",
        "version": "1.0.0",
        "description": "Builds an AMI, and then waits for an external action before the workflow completes",
        "changeDescription": "Initial version",
        "type": "BUILD",
        "owner": "123456789012",
        "data": "name: my-example-workflow\ndescription: Workflow to build an AMI, then wait for an external action before it completes\nschemaVersion: 1.0\n\nparameters:\n  - name: waitForActionAtEnd\n    type: boolean\n    default: true\n\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: \"ssmAgent\"\n\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: \"$.stepOutputs.LaunchBuildInstance.instanceId\"\n\n  - name: WaitForActionAtEnd\n    action: WaitForAction\n    if:\n      booleanEquals: true\n      value: \"$.parameters.waitForActionAtEnd\"\n",
        "dateCreated": "2026-09-09T19:55:55.731Z",
        "tags": {},
        "parameters": [
            {
                "name": "waitForActionAtEnd",
                "type": "boolean",
                "defaultValue": [
                    "true"
                ]
            }
        ]
    },
    "latestVersionReferences": {
        "latestVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/x.x.x",
        "latestMajorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.x.x",
        "latestMinorVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.x",
        "latestPatchVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0"
    }
}
```
For more information, see [List image workflows](https://docs.aws.amazon.com/imagebuilder/latest/userguide/list-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-workflow.html) in *AWS CLI Command Reference*.

### `import-component`
<a name="imagebuilder_ImportComponent_cli_2_topic"></a>

The following code example shows how to use `import-component`.

**AWS CLI**
**To import a component from a shell script**
The following `import-component` example imports a plain shell script as a Linux build component. Image Builder wraps the script in a component document with a single step that runs the script.

```
aws imagebuilder import-component \
    --name {{my-example-imported-component}} \
    --semantic-version {{1.0.0}} \
    --description {{"Installs my application from an imported shell script"}} \
    --type {{BUILD}} \
    --format {{SHELL}} \
    --platform {{Linux}} \
    --data {{file://my-app-install.sh}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `my-app-install.sh`:

```
sudo yum update -y
sudo yum -y install my-app
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "componentBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-imported-component/1.0.0/1"
}
```
For more information, see [Develop custom components for your Image Builder image](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-custom-components.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ImportComponent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/import-component.html) in *AWS CLI Command Reference*.

### `import-disk-image`
<a name="imagebuilder_ImportDiskImage_cli_2_topic"></a>

The following code example shows how to use `import-disk-image`.

**AWS CLI**
**To import a Windows 11 ISO disk image**
The following `import-disk-image` example starts an image build that converts a Windows 11 ISO disk file stored in Amazon S3 into an AMI. The `imageBuildVersionArn` in the response identifies the Image Builder image resource that tracks the build, not the output AMI.

```
aws imagebuilder import-disk-image \
    --name {{my-example-imported-image}} \
    --semantic-version {{1.0.0}} \
    --platform {{Windows}} \
    --os-version {{"Microsoft Windows 11"}} \
    --uri {{s3://amzn-s3-demo-bucket/Win11_23H2_English_x64.iso}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-imported-image/1.0.0/1"
}
```
For more information, see [Import verified Windows ISO disk images with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/import-iso-disk.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ImportDiskImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/import-disk-image.html) in *AWS CLI Command Reference*.

### `import-vm-image`
<a name="imagebuilder_ImportVmImage_cli_2_topic"></a>

The following code example shows how to use `import-vm-image`.

**AWS CLI**
**To import a virtual machine as an Image Builder image**
The following `import-vm-image` example registers the output of an EC2 VM Import/Export task (import-ami) as a new Image Builder image, so the imported virtual machine can be used as a base image.

```
aws imagebuilder import-vm-image \
    --name {{my-example-imported-image}} \
    --semantic-version {{1.0.0}} \
    --platform {{Linux}} \
    --os-version {{"Amazon Linux 2"}} \
    --vm-import-task-id {{import-ami-1234567890abcdef0}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-imported-image/1.0.0/1"
}
```
For more information, see [Import and export virtual machine images with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/vm-import-export.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ImportVmImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/import-vm-image.html) in *AWS CLI Command Reference*.

### `list-component-build-versions`
<a name="imagebuilder_ListComponentBuildVersions_cli_2_topic"></a>

The following code example shows how to use `list-component-build-versions`.

**AWS CLI**
**To list the build versions of a component**
The following `list-component-build-versions` example lists the build versions that exist for version 1.0.0 of the specified component. The ARN that you specify is a component version ARN, with exactly three version nodes and no build number. The list returns the most recent build version first, with the `changeDescription` field showing what changed in each build.

```
aws imagebuilder list-component-build-versions \
    --component-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0}}
```
Output:

```
{
    "componentSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/2",
            "name": "my-example-component",
            "version": "1.0.0",
            "platform": "Linux",
            "supportedOsVersions": [
                "Amazon Linux 2023"
            ],
            "state": {
                "status": "ACTIVE"
            },
            "type": "BUILD",
            "owner": "123456789012",
            "description": "Installs the latest version of my application",
            "changeDescription": "Updated the install command to use dnf",
            "dateCreated": "2026-09-09T18:35:23.098Z",
            "tags": {
                "Environment": "Production"
            }
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1",
            "name": "my-example-component",
            "version": "1.0.0",
            "platform": "Linux",
            "supportedOsVersions": [
                "Amazon Linux 2023"
            ],
            "state": {
                "status": "ACTIVE"
            },
            "type": "BUILD",
            "owner": "123456789012",
            "description": "Installs the latest version of my application",
            "changeDescription": "Initial version",
            "dateCreated": "2026-09-09T18:35:20.731Z",
            "tags": {
                "Environment": "Production"
            }
        }
    ],
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [List and view component details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/component-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListComponentBuildVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-component-build-versions.html) in *AWS CLI Command Reference*.

### `list-components`
<a name="imagebuilder_ListComponents_cli_2_topic"></a>

The following code example shows how to use `list-components`.

**AWS CLI**
**To list the components that you own**
The following `list-components` example lists the component versions that your account owns, filtered to components for the Linux platform.

```
aws imagebuilder list-components \
    --owner {{Self}} \
    --filters {{name=platform,values=Linux}}
```
Output:

```
{
    "componentVersionList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0",
            "name": "my-example-component",
            "version": "1.0.0",
            "description": "Installs my example application",
            "platform": "Linux",
            "supportedOsVersions": [
                "Amazon Linux 2023"
            ],
            "type": "BUILD",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T18:31:49.661Z",
            "status": "ACTIVE"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-imported-component/1.0.0",
            "name": "my-example-imported-component",
            "version": "1.0.0",
            "description": "Installs my application from an imported shell script",
            "platform": "Linux",
            "type": "BUILD",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T18:31:21.941Z",
            "status": "ACTIVE"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-test-component/1.0.0",
            "name": "my-example-test-component",
            "version": "1.0.0",
            "description": "Verifies that my example application is installed",
            "platform": "Linux",
            "type": "TEST",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T18:31:52.888Z",
            "status": "ACTIVE"
        }
    ],
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [List and view component details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/component-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListComponents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-components.html) in *AWS CLI Command Reference*.

### `list-container-recipes`
<a name="imagebuilder_ListContainerRecipes_cli_2_topic"></a>

The following code example shows how to use `list-container-recipes`.

**AWS CLI**
**To list the container recipes that you own**
The following `list-container-recipes` example lists the container recipes that your account owns.

```
aws imagebuilder list-container-recipes \
    --owner {{Self}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "containerRecipeSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe/1.0.0",
            "containerType": "DOCKER",
            "name": "my-example-container-recipe",
            "platform": "Linux",
            "owner": "123456789012",
            "parentImage": "amazonlinux:latest",
            "dateCreated": "2026-09-09T19:31:26.363Z",
            "tags": {}
        }
    ]
}
```
For more information, see [List and view container recipe details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipe-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListContainerRecipes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-container-recipes.html) in *AWS CLI Command Reference*.

### `list-distribution-configurations`
<a name="imagebuilder_ListDistributionConfigurations_cli_2_topic"></a>

The following code example shows how to use `list-distribution-configurations`.

**AWS CLI**
**To list distribution configurations that match a name filter**
The following `list-distribution-configurations` example lists the distribution configurations in your account, filtered to a specific configuration by name.

```
aws imagebuilder list-distribution-configurations \
    --filters {{name=name,values=my-example-distribution-configuration}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "distributionConfigurationSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution-configuration",
            "name": "my-example-distribution-configuration",
            "description": "Distributes AMIs to us-west-2",
            "dateCreated": "2026-09-09T21:09:02.581Z",
            "tags": {},
            "regions": [
                "us-west-2"
            ]
        }
    ]
}
```
For more information, see [List and view distribution configuration detail](https://docs.aws.amazon.com/imagebuilder/latest/userguide/distribution-settings-detail.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListDistributionConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-distribution-configurations.html) in *AWS CLI Command Reference*.

### `list-image-build-versions`
<a name="imagebuilder_ListImageBuildVersions_cli_2_topic"></a>

The following code example shows how to use `list-image-build-versions`.

**AWS CLI**
**To list the build versions of an image**
The following `list-image-build-versions` example lists the build versions that exist for version 1.0.0 of the specified image, with the output AMI that the build produced.

```
aws imagebuilder list-image-build-versions \
    --image-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
            "name": "my-example-recipe",
            "type": "AMI",
            "version": "1.0.0/1",
            "platform": "Linux",
            "osVersion": "Amazon Linux 2023",
            "state": {
                "status": "AVAILABLE"
            },
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:12:18.677Z",
            "outputResources": {
                "amis": [
                    {
                        "region": "us-west-2",
                        "image": "ami-1234567890abcdef0",
                        "name": "my-example-recipe 2026-09-09T19-19-08.103311Z",
                        "accountId": "123456789012"
                    }
                ]
            },
            "tags": {},
            "buildType": "USER_INITIATED"
        }
    ]
}
```
For more information, see [List images and build versions](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-details-list.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImageBuildVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-build-versions.html) in *AWS CLI Command Reference*.

### `list-image-packages`
<a name="imagebuilder_ListImagePackages_cli_2_topic"></a>

The following code example shows how to use `list-image-packages`.

**AWS CLI**
**To list the packages in an image build version**
The following `list-image-packages` example lists the operating system packages that Image Builder detected in the specified image build version.

```
aws imagebuilder list-image-packages \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imagePackageList": [
        {
            "packageName": "passwd",
            "packageVersion": "0.80"
        },
        {
            "packageName": "dracut-config-ec2",
            "packageVersion": "3.1"
        },
        {
            "packageName": "libsolv",
            "packageVersion": "0.7.22"
        },
        {
            "packageName": "libxcrypt",
            "packageVersion": "4.4.33"
        },
        {
            "packageName": "python3-policycoreutils",
            "packageVersion": "3.4"
        }
    ]
}
```
For more information, see [View image resource details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/view-image-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImagePackages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-packages.html) in *AWS CLI Command Reference*.

### `list-image-pipeline-images`
<a name="imagebuilder_ListImagePipelineImages_cli_2_topic"></a>

The following code example shows how to use `list-image-pipeline-images`.

**AWS CLI**
**To list the images that an image pipeline created**
The following `list-image-pipeline-images` example lists the images that the specified pipeline created, including a build that is still in progress.

```
aws imagebuilder list-image-pipeline-images \
    --image-pipeline-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
            "name": "my-example-recipe",
            "type": "AMI",
            "version": "1.0.0/1",
            "platform": "Linux",
            "state": {
                "status": "BUILDING"
            },
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:39:20.458Z",
            "outputResources": {
                "amis": []
            },
            "tags": {},
            "buildType": "USER_INITIATED"
        }
    ]
}
```
For more information, see [List and view pipeline details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/pipeline-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImagePipelineImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-pipeline-images.html) in *AWS CLI Command Reference*.

### `list-image-pipelines`
<a name="imagebuilder_ListImagePipelines_cli_2_topic"></a>

The following code example shows how to use `list-image-pipelines`.

**AWS CLI**
**To list image pipelines filtered by name**
The following `list-image-pipelines` example lists the image pipelines in your account, using a filter to match a specific pipeline name.

```
aws imagebuilder list-image-pipelines \
    --filters {{name=name,values=my-example-pipeline}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imagePipelineList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline",
            "name": "my-example-pipeline",
            "description": "Builds a new version of my image every Sunday",
            "platform": "Linux",
            "enhancedImageMetadataEnabled": true,
            "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0",
            "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure",
            "imageTestsConfiguration": {
                "imageTestsEnabled": true,
                "timeoutMinutes": 720
            },
            "schedule": {
                "scheduleExpression": "cron(0 9 ? * SUN *)",
                "pipelineExecutionStartCondition": "EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE"
            },
            "status": "ENABLED",
            "dateCreated": "2026-09-09T19:52:05.146Z",
            "dateUpdated": "2026-09-09T19:52:05.146Z",
            "tags": {}
        }
    ]
}
```
For more information, see [List and view pipeline details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/pipeline-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImagePipelines](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-pipelines.html) in *AWS CLI Command Reference*.

### `list-image-recipes`
<a name="imagebuilder_ListImageRecipes_cli_2_topic"></a>

The following code example shows how to use `list-image-recipes`.

**AWS CLI**
**To list the image recipes that you own**
The following `list-image-recipes` example lists the image recipes that your account owns.

```
aws imagebuilder list-image-recipes \
    --owner {{Self}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageRecipeSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-linux-recipe/1.0.0",
            "name": "my-example-linux-recipe",
            "platform": "Linux",
            "owner": "123456789012",
            "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
            "dateCreated": "2026-09-09T19:30:33.064Z",
            "tags": {}
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-windows-recipe/1.0.0",
            "name": "my-example-windows-recipe",
            "platform": "Windows",
            "owner": "123456789012",
            "parentImage": "arn:aws:imagebuilder:us-west-2:aws:image/windows-server-2022-english-full-base-x86/x.x.x",
            "dateCreated": "2026-09-09T19:30:35.110Z",
            "tags": {}
        }
    ]
}
```
For more information, see [List and view image recipe details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipe-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImageRecipes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-recipes.html) in *AWS CLI Command Reference*.

### `list-image-scan-finding-aggregations`
<a name="imagebuilder_ListImageScanFindingAggregations_cli_2_topic"></a>

The following code example shows how to use `list-image-scan-finding-aggregations`.

**AWS CLI**
**To list image scan finding aggregations for an image pipeline**
The following `list-image-scan-finding-aggregations` example aggregates vulnerability findings for images that the specified pipeline created, with counts grouped by severity level.

```
aws imagebuilder list-image-scan-finding-aggregations \
    --filter {{name=imagePipelineArn,values=arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "aggregationType": "imagePipelineArn",
    "responses": [
        {
            "imagePipelineAggregation": {
                "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline",
                "severityCounts": {
                    "all": 25,
                    "critical": 1,
                    "high": 7,
                    "medium": 12
                }
            }
        }
    ]
}
```
For more information, see [Manage security findings for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-security-findings.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImageScanFindingAggregations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-scan-finding-aggregations.html) in *AWS CLI Command Reference*.

### `list-image-scan-findings`
<a name="imagebuilder_ListImageScanFindings_cli_2_topic"></a>

The following code example shows how to use `list-image-scan-findings`.

**AWS CLI**
**To list vulnerability findings for an image build**
The following `list-image-scan-findings` example lists the vulnerability findings that Amazon Inspector detected for the specified image build version.

```
aws imagebuilder list-image-scan-findings \
    --filters {{name=imageBuildVersionArn,values=arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "findings": [
        {
            "awsAccountId": "123456789012",
            "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1",
            "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline",
            "type": "PACKAGE_VULNERABILITY",
            "description": "In the Linux kernel, the following vulnerability has been resolved:\n\nvirtio: break and reset virtio devices on device_shutdown()",
            "title": "CVE-2025-38064 - kernel",
            "remediation": {
                "recommendation": {
                    "text": "None Provided"
                }
            },
            "severity": "HIGH",
            "firstObservedAt": "2026-01-06T20:12:57+00:00",
            "updatedAt": "2026-01-06T20:12:57+00:00",
            "inspectorScore": 7.0,
            "inspectorScoreDetails": {
                "adjustedCvss": {
                    "scoreSource": "AMAZON_CVE",
                    "cvssSource": "AMAZON_CVE",
                    "version": "3.1",
                    "score": 7.0,
                    "scoringVector": "CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H",
                    "adjustments": []
                }
            },
            "packageVulnerabilityDetails": {
                "vulnerabilityId": "CVE-2025-38064",
                "vulnerablePackages": [
                    {
                        "name": "kernel",
                        "version": "4.14.355",
                        "epoch": 0,
                        "release": "280.652.amzn2",
                        "arch": "X86_64",
                        "packageManager": "OS",
                        "fixedInVersion": "0:5.15.189-131.202.amzn2",
                        "remediation": "yum update kernel"
                    }
                ],
                "source": "AMAZON_CVE",
                "cvss": [
                    {
                        "baseScore": 7.0,
                        "scoringVector": "CVSS:3.1/AV:L/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H",
                        "version": "3.1",
                        "source": "AMAZON_CVE"
                    }
                ],
                "relatedVulnerabilities": [
                    "ALAS2-2025-2955",
                    "ALAS2023-2025-1130"
                ],
                "sourceUrl": "https://alas.aws.amazon.com/cve/json/v1/CVE-2025-38064.json",
                "vendorSeverity": "Important",
                "vendorCreatedAt": "2025-06-18T00:00:00+00:00",
                "vendorUpdatedAt": "2025-06-25T00:00:00+00:00",
                "referenceUrls": [
                    "https://alas.aws.amazon.com/AL2/ALAS2-2025-2955.html",
                    "https://alas.aws.amazon.com/AL2023/ALAS2023-2025-1130.html"
                ]
            },
            "fixAvailable": "YES"
        }
    ]
}
```
For more information, see [Manage security findings for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-security-findings.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImageScanFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-image-scan-findings.html) in *AWS CLI Command Reference*.

### `list-images`
<a name="imagebuilder_ListImages_cli_2_topic"></a>

The following code example shows how to use `list-images`.

**AWS CLI**
**To list images that you own**
The following `list-images` example lists the image versions that your account owns. With `--no-by-name`, each version of an image appears as its own entry.

```
aws imagebuilder list-images \
    --owner {{Self}} \
    --no-by-name
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageVersionList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0",
            "name": "my-example-recipe",
            "type": "AMI",
            "version": "1.0.0",
            "platform": "Linux",
            "osVersion": "Amazon Linux 2023",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:12:18.677Z",
            "buildType": "USER_INITIATED"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-windows-image/1.0.0",
            "name": "my-example-windows-image",
            "type": "AMI",
            "version": "1.0.0",
            "platform": "Windows",
            "osVersion": "Microsoft Windows Server 2025",
            "owner": "123456789012",
            "dateCreated": "2026-03-10T19:57:27.323Z",
            "buildType": "USER_INITIATED"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-windows-image/1.0.1",
            "name": "my-example-windows-image",
            "type": "AMI",
            "version": "1.0.1",
            "platform": "Windows",
            "osVersion": "Microsoft Windows Server 2025",
            "owner": "123456789012",
            "dateCreated": "2026-03-10T20:32:31.795Z",
            "buildType": "USER_INITIATED"
        }
    ]
}
```
For more information, see [List images and build versions](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-details-list.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-images.html) in *AWS CLI Command Reference*.

### `list-infrastructure-configurations`
<a name="imagebuilder_ListInfrastructureConfigurations_cli_2_topic"></a>

The following code example shows how to use `list-infrastructure-configurations`.

**AWS CLI**
**To list infrastructure configurations by name**
The following `list-infrastructure-configurations` example lists your infrastructure configurations, filtered to a specific resource name.

```
aws imagebuilder list-infrastructure-configurations \
    --filters {{name=name,values=my-example-infrastructure-configuration}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "infrastructureConfigurationSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure-configuration",
            "name": "my-example-infrastructure-configuration",
            "description": "An example infrastructure configuration for Amazon Linux builds",
            "dateCreated": "2026-09-09T19:37:17.350Z",
            "tags": {
                "Environment": "test"
            },
            "instanceTypes": [
                "m5.large",
                "m5.xlarge"
            ],
            "instanceProfileName": "EC2InstanceProfileForImageBuilder"
        }
    ]
}
```
For more information, see [List and view infrastructure configuration details](https://docs.aws.amazon.com/imagebuilder/latest/userguide/infra-config-details.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListInfrastructureConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-infrastructure-configurations.html) in *AWS CLI Command Reference*.

### `list-lifecycle-execution-resources`
<a name="imagebuilder_ListLifecycleExecutionResources_cli_2_topic"></a>

The following code example shows how to use `list-lifecycle-execution-resources`.

**AWS CLI**
**To list the resources that a lifecycle execution acted on**
The following `list-lifecycle-execution-resources` example lists the resources that the specified lifecycle execution acted on. For a scheduled resource state update that hasn't started to apply changes yet, the resources list is empty.

```
aws imagebuilder list-lifecycle-execution-resources \
    --lifecycle-execution-id {{lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "resources": [],
    "lifecycleExecutionId": "lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "lifecycleExecutionState": {
        "status": "IN_PROGRESS"
    }
}
```
For more information, see [How lifecycle policy execution works](https://docs.aws.amazon.com/imagebuilder/latest/userguide/lifecycle-policy-execution.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListLifecycleExecutionResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-lifecycle-execution-resources.html) in *AWS CLI Command Reference*.

### `list-lifecycle-executions`
<a name="imagebuilder_ListLifecycleExecutions_cli_2_topic"></a>

The following code example shows how to use `list-lifecycle-executions`.

**AWS CLI**
**To list lifecycle executions for an image build version**
The following `list-lifecycle-executions` example lists the lifecycle executions that have run against the specified image build version. The execution shown was started with `start-resource-state-update` rather than a lifecycle policy, so it has no `lifecyclePolicyArn`.

```
aws imagebuilder list-lifecycle-executions \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "lifecycleExecutions": [
        {
            "lifecycleExecutionId": "lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "resourcesImpactedSummary": {
                "hasImpactedResources": false
            },
            "state": {
                "status": "IN_PROGRESS"
            },
            "startTime": "2026-09-09T21:42:29.801000+00:00"
        }
    ]
}
```
For more information, see [How lifecycle policy execution works](https://docs.aws.amazon.com/imagebuilder/latest/userguide/lifecycle-policy-execution.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListLifecycleExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-lifecycle-executions.html) in *AWS CLI Command Reference*.

### `list-lifecycle-policies`
<a name="imagebuilder_ListLifecyclePolicies_cli_2_topic"></a>

The following code example shows how to use `list-lifecycle-policies`.

**AWS CLI**
**To list enabled lifecycle policies**
The following `list-lifecycle-policies` example lists the lifecycle policies in your account that have `ENABLED` status.

```
aws imagebuilder list-lifecycle-policies \
    --filters {{name=status,values=ENABLED}}
```
Output:

```
{
    "lifecyclePolicySummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-ami-policy",
            "name": "my-example-ami-policy",
            "description": "Deletes AMI image builds after they reach 6 months old",
            "status": "ENABLED",
            "executionRole": "arn:aws:iam::123456789012:role/my-example-lifecycle-role",
            "resourceType": "AMI_IMAGE",
            "dateCreated": "2026-09-09T19:36:17.612000+00:00",
            "tags": {}
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-container-policy",
            "name": "my-example-container-policy",
            "description": "Deletes container image builds after they reach 6 months old",
            "status": "ENABLED",
            "executionRole": "arn:aws:iam::123456789012:role/my-example-lifecycle-role",
            "resourceType": "CONTAINER_IMAGE",
            "dateCreated": "2026-09-09T19:36:19.339000+00:00",
            "tags": {}
        }
    ]
}
```
For more information, see [List lifecycle management policies for Image Builder image resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/list-lifecycle-policies.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListLifecyclePolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-lifecycle-policies.html) in *AWS CLI Command Reference*.

### `list-tags-for-resource`
<a name="imagebuilder_ListTagsForResource_cli_2_topic"></a>

The following code example shows how to use `list-tags-for-resource`.

**AWS CLI**
**To list the tags for a resource**
The following `list-tags-for-resource` example lists the tags that are assigned to an existing component build version.

```
aws imagebuilder list-tags-for-resource \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/1.0.0/1}}
```
Output:

```
{
    "tags": {
        "CostCenter": "12345",
        "Environment": "Production"
    }
}
```
For more information, see [Tag Image Builder output resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/tag-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-tags-for-resource.html) in *AWS CLI Command Reference*.

### `list-waiting-workflow-steps`
<a name="imagebuilder_ListWaitingWorkflowSteps_cli_2_topic"></a>

The following code example shows how to use `list-waiting-workflow-steps`.

**AWS CLI**
**To list workflow steps that are waiting for an action**
The following `list-waiting-workflow-steps` example lists the workflow steps in your account that are paused at a `WaitForAction` step, waiting for you to resume or stop the workflow with `send-workflow-step-action`.

```
aws imagebuilder list-waiting-workflow-steps \
    --max-results {{25}}
```
Output:

```
{
    "steps": [
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-wait-recipe/1.0.0/1",
            "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-wait-workflow/1.0.0/1",
            "name": "WaitForApproval",
            "action": "WaitForAction",
            "startTime": "2026-09-09T20:02:59.931Z"
        }
    ]
}
```
For more information, see [Supported step actions for your workflow document](https://docs.aws.amazon.com/imagebuilder/latest/userguide/wfdoc-step-actions.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListWaitingWorkflowSteps](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-waiting-workflow-steps.html) in *AWS CLI Command Reference*.

### `list-workflow-build-versions`
<a name="imagebuilder_ListWorkflowBuildVersions_cli_2_topic"></a>

The following code example shows how to use `list-workflow-build-versions`.

**AWS CLI**
**To list the build versions of a workflow**
The following `list-workflow-build-versions` example lists the build versions that exist for version 1.0.0 of the specified workflow, with the most recent build version first and the change description for each build version showing what changed.

```
aws imagebuilder list-workflow-build-versions \
    --workflow-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0}}
```
Output:

```
{
    "workflowSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/2",
            "name": "my-example-workflow",
            "version": "1.0.0",
            "description": "Workflow to build my example image",
            "changeDescription": "Added a step to collect image metadata from the build instance",
            "type": "BUILD",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:56:38.339Z"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-workflow/1.0.0/1",
            "name": "my-example-workflow",
            "version": "1.0.0",
            "description": "Workflow to build my example image",
            "changeDescription": "Initial version",
            "type": "BUILD",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:56:35.992Z"
        }
    ]
}
```
For more information, see [List image workflows](https://docs.aws.amazon.com/imagebuilder/latest/userguide/list-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListWorkflowBuildVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-workflow-build-versions.html) in *AWS CLI Command Reference*.

### `list-workflow-executions`
<a name="imagebuilder_ListWorkflowExecutions_cli_2_topic"></a>

The following code example shows how to use `list-workflow-executions`.

**AWS CLI**
**To list the workflow runtime instances for an image build version**
The following `list-workflow-executions` example lists the workflow runtime instances that ran for the specified image build version, which was built with the Image Builder default build and test workflows.

```
aws imagebuilder list-workflow-executions \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "workflowExecutions": [
        {
            "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
            "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "type": "BUILD",
            "status": "COMPLETED",
            "totalStepCount": 7,
            "totalStepsSucceeded": 5,
            "totalStepsFailed": 0,
            "totalStepsSkipped": 2,
            "startTime": "2026-09-09T19:12:23.175Z",
            "endTime": "2026-09-09T19:19:06.158Z",
            "retried": false
        },
        {
            "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/test/test-image/1.0.3/1",
            "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "type": "TEST",
            "status": "COMPLETED",
            "totalStepCount": 4,
            "totalStepsSucceeded": 2,
            "totalStepsFailed": 0,
            "totalStepsSkipped": 2,
            "startTime": "2026-09-09T19:19:11.709Z",
            "endTime": "2026-09-09T19:21:47.830Z",
            "retried": false
        }
    ],
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Manage build, test, and distribution workflows for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListWorkflowExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-workflow-executions.html) in *AWS CLI Command Reference*.

### `list-workflow-step-executions`
<a name="imagebuilder_ListWorkflowStepExecutions_cli_2_topic"></a>

The following code example shows how to use `list-workflow-step-executions`.

**AWS CLI**
**To list the steps that ran in a workflow execution**
The following `list-workflow-step-executions` example lists runtime details for each step in the specified runtime instance of a workflow, in this case the build workflow from an image build.

```
aws imagebuilder list-workflow-step-executions \
    --workflow-execution-id {{wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "steps": [
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "name": "LaunchBuildInstance",
            "action": "LaunchInstance",
            "status": "COMPLETED",
            "inputs": "{\"waitFor\": \"ssmAgent\"}",
            "outputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
            "startTime": "2026-09-09T19:12:23.418Z",
            "endTime": "2026-09-09T19:14:50.822Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "name": "ApplyBuildComponents",
            "action": "ExecuteComponents",
            "status": "SKIPPED",
            "inputs": "{\"instanceId.$\": \"$.stepOutputs.LaunchBuildInstance.instanceId\"}",
            "startTime": "2026-09-09T19:14:51.229Z",
            "endTime": "2026-09-09T19:14:51.229Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
            "name": "InventoryCollection",
            "action": "CollectImageMetadata",
            "status": "COMPLETED",
            "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
            "outputs": "{\"osVersion\": \"Amazon Linux 2023\", \"associationId\": \"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222\"}",
            "startTime": "2026-09-09T19:14:51.818Z",
            "endTime": "2026-09-09T19:16:26.267Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE99999",
            "name": "RunSanitizeScript",
            "action": "SanitizeInstance",
            "status": "COMPLETED",
            "outputs": "{\"status\": \"Success\", \"output\": \"Skipping cleanup\\n\", \"runCommandId\": \"a1b2c3d4-5678-90ab-cdef-EXAMPLE33333\"}",
            "startTime": "2026-09-09T19:16:26.742Z",
            "endTime": "2026-09-09T19:16:36.559Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
            "name": "RunSysPrepScript",
            "action": "RunSysPrep",
            "status": "SKIPPED",
            "inputs": "{\"instanceId.$\": \"$.stepOutputs.LaunchBuildInstance.instanceId\"}",
            "startTime": "2026-09-09T19:16:36.973Z",
            "endTime": "2026-09-09T19:16:36.973Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
            "name": "CreateOutputAMI",
            "action": "CreateImage",
            "status": "COMPLETED",
            "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
            "outputs": "{\"imageId\": \"ami-1234567890abcdef0\"}",
            "startTime": "2026-09-09T19:16:37.499Z",
            "endTime": "2026-09-09T19:19:02.135Z"
        },
        {
            "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
            "name": "TerminateBuildInstance",
            "action": "TerminateInstance",
            "status": "COMPLETED",
            "inputs": "{\"instanceId\": \"i-1234567890abcdef0\"}",
            "startTime": "2026-09-09T19:19:02.546Z",
            "endTime": "2026-09-09T19:19:06.132Z"
        }
    ],
    "workflowBuildVersionArn": "arn:aws:imagebuilder:us-west-2:aws:workflow/build/build-image/1.0.3/1",
    "workflowExecutionId": "wf-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Manage build, test, and distribution workflows for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListWorkflowStepExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-workflow-step-executions.html) in *AWS CLI Command Reference*.

### `list-workflows`
<a name="imagebuilder_ListWorkflows_cli_2_topic"></a>

The following code example shows how to use `list-workflows`.

**AWS CLI**
**To list workflows that you own**
The following `list-workflows` example lists the workflow versions that your account owns.

```
aws imagebuilder list-workflows \
    --owner {{Self}}
```
Output:

```
{
    "workflowVersionList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/build/my-example-build-workflow/1.0.0",
            "name": "my-example-build-workflow",
            "version": "1.0.0",
            "description": "Builds my example image",
            "type": "BUILD",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:56:09.033Z"
        },
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:workflow/test/my-example-test-workflow/1.0.0",
            "name": "my-example-test-workflow",
            "version": "1.0.0",
            "description": "Tests my example image",
            "type": "TEST",
            "owner": "123456789012",
            "dateCreated": "2026-09-09T19:56:12.440Z"
        }
    ]
}
```
For more information, see [List image workflows](https://docs.aws.amazon.com/imagebuilder/latest/userguide/list-image-workflows.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [ListWorkflows](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-workflows.html) in *AWS CLI Command Reference*.

### `put-component-policy`
<a name="imagebuilder_PutComponentPolicy_cli_2_topic"></a>

The following code example shows how to use `put-component-policy`.

**AWS CLI**
**To share a component with another AWS account**
The following `put-component-policy` example applies a resource policy to a component build version that grants another AWS account permission to view the component and use it in its own image recipes.

```
aws imagebuilder put-component-policy \
    --component-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-shared-component/1.0.0/1}} \
    --policy {{file://component-policy.json}}
```
Contents of `component-policy.json`:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789111:root"
            },
            "Action": [
                "imagebuilder:GetComponent",
                "imagebuilder:ListComponents"
            ],
            "Resource": [
                "arn:aws:imagebuilder:us-west-2:123456789012:component/my-shared-component/1.0.0/1"
            ]
        }
    ]
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "componentArn": "arn:aws:imagebuilder:us-west-2:123456789012:component/my-shared-component/1.0.0/1"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [PutComponentPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/put-component-policy.html) in *AWS CLI Command Reference*.

### `put-container-recipe-policy`
<a name="imagebuilder_PutContainerRecipePolicy_cli_2_topic"></a>

The following code example shows how to use `put-container-recipe-policy`.

**AWS CLI**
**To share a container recipe with another account**
The following `put-container-recipe-policy` example applies a resource policy that grants another AWS account permission to view and use the specified container recipe.

```
aws imagebuilder put-container-recipe-policy \
    --container-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe-shared/1.0.0}} \
    --policy {{file://container-recipe-policy.json}}
```
Contents of `container-recipe-policy.json`:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowSharedAccountContainerRecipeAccess",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789111:root"
            },
            "Action": [
                "imagebuilder:GetContainerRecipe",
                "imagebuilder:ListContainerRecipes"
            ],
            "Resource": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe-shared/1.0.0"
        }
    ]
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "containerRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:container-recipe/my-example-container-recipe-shared/1.0.0"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [PutContainerRecipePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/put-container-recipe-policy.html) in *AWS CLI Command Reference*.

### `put-image-policy`
<a name="imagebuilder_PutImagePolicy_cli_2_topic"></a>

The following code example shows how to use `put-image-policy`.

**AWS CLI**
**To share an image with another AWS account**
The following `put-image-policy` example applies a resource policy to an image build version that grants another AWS account permission to view the image.

```
aws imagebuilder put-image-policy \
    --image-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}} \
    --policy {{file://image-policy.json}}
```
Contents of `image-policy.json`:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789111:root"
            },
            "Action": [
                "imagebuilder:GetImage",
                "imagebuilder:ListImages"
            ],
            "Resource": [
                "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
            ]
        }
    ]
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [PutImagePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/put-image-policy.html) in *AWS CLI Command Reference*.

### `put-image-recipe-policy`
<a name="imagebuilder_PutImageRecipePolicy_cli_2_topic"></a>

The following code example shows how to use `put-image-recipe-policy`.

**AWS CLI**
**To share an image recipe with another account**
The following `put-image-recipe-policy` example applies a resource policy that grants another AWS account permission to view the specified image recipe.

```
aws imagebuilder put-image-recipe-policy \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}} \
    --policy {{file://image-recipe-policy.json}}
```
Contents of `image-recipe-policy.json`:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789111:root"
            },
            "Action": [
                "imagebuilder:GetImageRecipe",
                "imagebuilder:ListImageRecipes"
            ],
            "Resource": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0"
        }
    ]
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imageRecipeArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [PutImageRecipePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/put-image-recipe-policy.html) in *AWS CLI Command Reference*.

### `retry-image`
<a name="imagebuilder_RetryImage_cli_2_topic"></a>

The following code example shows how to use `retry-image`.

**AWS CLI**
**To retry an image build**
The following `retry-image` example retries a cancelled image build, which resumes in place from the phase where it stopped.

```
aws imagebuilder retry-image \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Create custom images with Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-images.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [RetryImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/retry-image.html) in *AWS CLI Command Reference*.

### `send-workflow-step-action`
<a name="imagebuilder_SendWorkflowStepAction_cli_2_topic"></a>

The following code example shows how to use `send-workflow-step-action`.

**AWS CLI**
**To stop a workflow step that is waiting for an action**
The following `send-workflow-step-action` example sends the `STOP` action to a workflow step that has paused the image build, identified by the step execution ID that `list-waiting-workflow-steps` returns. This stops the image build.

```
aws imagebuilder send-workflow-step-action \
    --step-execution-id {{step-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --image-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-wait-recipe/1.0.0/1}} \
    --action {{STOP}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "stepExecutionId": "step-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-wait-recipe/1.0.0/1",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Supported step actions for your workflow document](https://docs.aws.amazon.com/imagebuilder/latest/userguide/wfdoc-step-actions.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [SendWorkflowStepAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/send-workflow-step-action.html) in *AWS CLI Command Reference*.

### `start-image-pipeline-execution`
<a name="imagebuilder_StartImagePipelineExecution_cli_2_topic"></a>

The following code example shows how to use `start-image-pipeline-execution`.

**AWS CLI**
**To start a pipeline build manually**
The following `start-image-pipeline-execution` example starts a build for the specified pipeline. The response returns the ARN of the new image build version.

```
aws imagebuilder start-image-pipeline-execution \
    --image-pipeline-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "clientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "imageBuildVersionArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Run an image pipeline manually](https://docs.aws.amazon.com/imagebuilder/latest/userguide/pipelines-run.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [StartImagePipelineExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/start-image-pipeline-execution.html) in *AWS CLI Command Reference*.

### `start-resource-state-update`
<a name="imagebuilder_StartResourceStateUpdate_cli_2_topic"></a>

The following code example shows how to use `start-resource-state-update`.

**AWS CLI**
**To schedule an image build version for deprecation**
The following `start-resource-state-update` example schedules the specified image build version and its AMI to move to the DEPRECATED state at the requested future time. It returns the ID of the lifecycle execution that applies the update.

```
aws imagebuilder start-resource-state-update \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1}} \
    --state '{{{"status": "DEPRECATED"}}}' \
    --execution-role {{arn:aws:iam::123456789012:role/my-example-state-update-role}} \
    --include-resources '{{{"amis": true}}}' \
    --update-at {{2026-09-11T21:20:00Z}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "lifecycleExecutionId": "lce-a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "resourceArn": "arn:aws:imagebuilder:us-west-2:123456789012:image/my-example-recipe/1.0.0/1"
}
```
For more information, see [Manage lifecycle policies for Image Builder images](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-image-lifecycles.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [StartResourceStateUpdate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/start-resource-state-update.html) in *AWS CLI Command Reference*.

### `tag-resource`
<a name="imagebuilder_TagResource_cli_2_topic"></a>

The following code example shows how to use `tag-resource`.

**AWS CLI**
**To add tags to a component**
The following `tag-resource` example adds two tags to a component build version.

```
aws imagebuilder tag-resource \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-tagged-component/1.0.0/1}} \
    --tags {{Environment=Production,CostCenter=12345}}
```
This command produces no output.
For more information, see [Tag Image Builder output resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/tag-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/tag-resource.html) in *AWS CLI Command Reference*.

### `untag-resource`
<a name="imagebuilder_UntagResource_cli_2_topic"></a>

The following code example shows how to use `untag-resource`.

**AWS CLI**
**To remove a tag from a resource**
The following `untag-resource` example removes the `CostCenter` tag key from the specified component build version.

```
aws imagebuilder untag-resource \
    --resource-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-tagged-component/1.0.0/1}} \
    --tag-keys {{CostCenter}}
```
This command produces no output.
For more information, see [Tag Image Builder output resources](https://docs.aws.amazon.com/imagebuilder/latest/userguide/tag-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/untag-resource.html) in *AWS CLI Command Reference*.

### `update-distribution-configuration`
<a name="imagebuilder_UpdateDistributionConfiguration_cli_2_topic"></a>

The following code example shows how to use `update-distribution-configuration`.

**AWS CLI**
**To update a distribution configuration**
The following `update-distribution-configuration` example replaces the distribution settings for the specified configuration with a single distribution that names the output AMI with the build date.

```
aws imagebuilder update-distribution-configuration \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution}} \
    --distributions {{file://distribution-settings.json}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `distribution-settings.json`:

```
[
    {
        "region": "us-west-2",
        "amiDistributionConfiguration": {
            "name": "my-example-image-{{ imagebuilder:buildDate }}"
        }
    }
]
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/my-example-distribution"
}
```
For more information, see [Create and update AMI distribution configurations](https://docs.aws.amazon.com/imagebuilder/latest/userguide/cr-upd-ami-distribution-settings.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [UpdateDistributionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/update-distribution-configuration.html) in *AWS CLI Command Reference*.

### `update-image-pipeline`
<a name="imagebuilder_UpdateImagePipeline_cli_2_topic"></a>

The following code example shows how to use `update-image-pipeline`.

**AWS CLI**
**To update an image pipeline**
The following `update-image-pipeline` example changes the pipeline's schedule to build every day at 6:00 AM UTC. Updates require all of the settings that the pipeline keeps, not just the ones that change.

```
aws imagebuilder update-image-pipeline \
    --image-pipeline-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline}} \
    --image-recipe-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image-recipe/my-example-recipe/1.0.0}} \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --schedule '{{scheduleExpression=cron(0 6 * * ? *),pipelineExecutionStartCondition=EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE}}' \
    --status {{ENABLED}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "imagePipelineArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/my-example-pipeline"
}
```
For more information, see [Update AMI image pipelines from the AWS CLI](https://docs.aws.amazon.com/imagebuilder/latest/userguide/cli-update-image-pipeline.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [UpdateImagePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/update-image-pipeline.html) in *AWS CLI Command Reference*.

### `update-infrastructure-configuration`
<a name="imagebuilder_UpdateInfrastructureConfiguration_cli_2_topic"></a>

The following code example shows how to use `update-infrastructure-configuration`.

**AWS CLI**
**To update an infrastructure configuration**
The following `update-infrastructure-configuration` example updates an infrastructure configuration to use larger instance types and to keep the build instance running when the image build fails.

```
aws imagebuilder update-infrastructure-configuration \
    --infrastructure-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure}} \
    --description {{"An infrastructure configuration for Amazon Linux builds"}} \
    --instance-profile-name {{EC2InstanceProfileForImageBuilder}} \
    --instance-types {{t3.large}} {{t3.xlarge}} \
    --no-terminate-instance-on-failure \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "infrastructureConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:infrastructure-configuration/my-example-infrastructure"
}
```
For more information, see [Update an infrastructure configuration](https://docs.aws.amazon.com/imagebuilder/latest/userguide/update-infra-config.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [UpdateInfrastructureConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/update-infrastructure-configuration.html) in *AWS CLI Command Reference*.

### `update-lifecycle-policy`
<a name="imagebuilder_UpdateLifecyclePolicy_cli_2_topic"></a>

The following code example shows how to use `update-lifecycle-policy`.

**AWS CLI**
**To update a lifecycle policy**
The following `update-lifecycle-policy` example updates a lifecycle policy to delete AMI images and their associated snapshots after 12 months, retaining the 3 most recent images.

```
aws imagebuilder update-lifecycle-policy \
    --lifecycle-policy-arn {{arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-policy}} \
    --description {{"Deletes AMI images and their snapshots after 12 months, retaining the 3 most recent"}} \
    --status {{ENABLED}} \
    --execution-role {{arn:aws:iam::123456789012:role/my-example-lifecycle-role}} \
    --resource-type {{AMI_IMAGE}} \
    --policy-details {{file://policy-details.json}} \
    --resource-selection '{{{"tagMap":{"environment":"production"}}}}' \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Contents of `policy-details.json`:

```
[
    {
        "action": {
            "type": "DELETE",
            "includeResources": {
                "amis": true,
                "snapshots": true
            }
        },
        "filter": {
            "type": "AGE",
            "value": 12,
            "unit": "MONTHS",
            "retainAtLeast": 3
        }
    }
]
```
Output:

```
{
    "lifecyclePolicyArn": "arn:aws:imagebuilder:us-west-2:123456789012:lifecycle-policy/my-example-policy"
}
```
For more information, see [Create lifecycle policies](https://docs.aws.amazon.com/imagebuilder/latest/userguide/create-lifecycle-policies.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [UpdateLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/update-lifecycle-policy.html) in *AWS CLI Command Reference*.
