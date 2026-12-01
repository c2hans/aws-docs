---
source_url: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-aws-emulator.html
---

# Locally deploy and test AWS CDK applications with the AWS Emulator

The [AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html) emulates AWS service APIs locally, so you can deploy applications defined with the AWS Cloud Development Kit (AWS CDK) without an AWS account. Use it for building and testing, not for production or security testing.

## Deploy a CDK application to the AWS Emulator
<a name="testing-locally-aws-emulator-deploy"></a>

To deploy a CDK application to the AWS Emulator, complete the following steps:

1. Start the emulator. For instructions on starting the emulator, see [Getting started](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started.html) in the * AWS Emulator User Guide*. On macOS and Windows, see [Getting started with Docker](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started-docker.html).

1. Set the environment variables described in [Pointing your AWS SDK at AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/point-sdk-to-emulator.html). The CDK CLI reads the same variables as the AWS SDKs, including `AWS_ENDPOINT_URL`. The CLI trusts the emulator’s certificate through `AWS_CA_BUNDLE` or the `ca_bundle` setting of the active profile. You can also pass the `--ca-bundle-path` option.

1. Bootstrap the emulator. Its account is always `000000000000`:

   ```bash
   $ cdk bootstrap aws://000000000000/us-east-1
   ```

1. Deploy your app:

   ```bash
   $ cdk deploy
   ```

When the deployment finishes, the CDK CLI prints the stack ARN, which contains the emulator’s account ID, `000000000000`.

The emulator keeps its state in memory only, so you must bootstrap it again every time it starts.

## Check whether your resources are supported
<a name="testing-locally-aws-emulator-support"></a>

To check whether the resources in your app are supported, see [Checking whether your project works with AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/check-project.html) in the * AWS Emulator User Guide*.
