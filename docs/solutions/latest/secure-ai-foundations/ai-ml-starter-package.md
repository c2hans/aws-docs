---
source_url: https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/ai-ml-starter-package.html
---

# AI/ML Starter Package

The AI/ML Starter Package establishes a comprehensive environment for developing, training, and deploying machine learning models at scale.

 **AI/ML (Basic Data Science) starter kit architecture**

![AI/ML starter kit — SageMaker Studio team environment integrated with a governed data lake.](https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/images/datascience.png)

This implementation demonstrates AWS best practices for creating an enterprise-grade data science platform. It combines data lake capabilities with SageMaker Studio to provide data scientists with the tools they need while maintaining appropriate governance and security controls.

This architecture is particularly effective when:

1. You need to enable data science teams to rapidly develop and deploy ML models.

1. Your organization requires governed access to data and model resources.

Deploy this package when you need a scalable, secure foundation that supports your organization’s machine learning and AI initiatives.

The AI/ML Starter Package provides a comprehensive environment for developing, training, and deploying machine learning models. This package is organized into three domains that work together to create a complete data science platform:

## Shared Domain Components
<a name="shared-domain-components"></a>
+  **IAM Roles** - Secure access controls for data science teams
+  **Data Lake** - S3 buckets for storing training data and model artifacts
+  **Glue Data Catalog** - KMS-encrypted metadata management
+  **Lake Formation** - Fine-grained access control for data assets
+  **Athena Workgroups** - SQL-based data exploration capabilities
+  **Audit Components** - CloudTrail integration for comprehensive governance

## DataOps Domain Components
<a name="dataops-domain-components"></a>
+  **DataOps Projects** - Shared resources for data engineering workflows
+  **Glue Crawlers** - Automated metadata discovery and schema management

## DataScience Domain Components
<a name="datascience-domain-components"></a>
+  **SageMaker Studio** - Fully managed development environment for ML
+  **Team Workspaces** - Isolated environments for data science teams
+  **Jupyter Notebooks** - Pre-configured templates for common ML tasks
+  **Model Registry** - Version control for ML models
+  **Training Pipelines** - Automated workflows for model development
+  **Deployment Infrastructure** - Endpoints for model serving

This package accelerates your AI/ML initiatives by providing a ready-to-use environment with AWS best practices built in. It’s ideal for organizations looking to establish or enhance their machine learning capabilities with a secure, scalable foundation.

## Deployment Instructions
<a name="deployment-instructions"></a>

Step-by-step guide for deploying the AI/ML Starter Package

You can deploy the AI/ML Starter Package using the Manual CLI Deploy Method.

### Manual CLI Deploy Method
<a name="manual-cli-deploy-method"></a>

#### Prerequisites
<a name="prerequisites"></a>

Before deploying the AI/ML Starter Package using the CLI method, verify you have:

1. AWS CLI configured with appropriate credentials

1. Node.js 22.x or later and npm/npx 10.x or later installed

1. AWS CDK installed (`npm install -g aws-cdk`)

1. CDK bootstrapped in your target account and region

1. A VPC with at least one subnet (required for SageMaker Studio)

#### Deployment Steps
<a name="deployment-steps"></a>

 **Step 1: Scaffold your project**

```bash
npx @aws-mdaa/cli init my_aiml_config --starter-kit basic_datascience_platform
cd my_aiml_config
```

 **Step 2: Configure your deployment**
+ Edit the `mdaa.yaml` file to set your organization name, datascience team name and VPC/subnet information:

```
organization: <your-org-name>
context:
  vpc_id: <your vpc id>
  subnet_id: <your subnet id>
  datascience_team_name: <your datascience team name>
```

 **Step 3: Deploy the solution** \* Verify you are authenticated to your target AWS account.
+ Optionally, run the following command to understand what stacks will be deployed:

```
npx @aws-mdaa/cli ls
```
+ Optionally, run the following command to review the produced templates:

```
npx @aws-mdaa/cli synth
```
+ Run the following command to deploy all modules:

```
npx @aws-mdaa/cli deploy
```

 **Step 4: Verify deployment** \* Check the AWS CloudFormation console to verify all stacks have been created successfully \* Verify the SageMaker Studio Domain, IAM roles, and other resources have been created

## Usage Instructions
<a name="usage-instructions"></a>

How to effectively use the AI/ML Starter Package after deployment

Once the Secure AI Foundations deployment is complete, follow these steps to interact with the AI/ML platform:

### Initial Setup and Data Access
<a name="initial-setup-and-data-access"></a>

1.  **Create sample data for testing**
   + Check the `DATASETS.md` file in the starter\_kits/basic\_datascience\_platform directory for instructions on creating a sample\_data folder
   + Alternatively, prepare your own data files for upload

1.  **Assume the shared-roles-data-admin role**
   + This role is configured with AssumeRole trust to the local account by default
   + It has write access to the data lake

1.  **Upload sample data to the transformed bucket**
   + Upload the sample\_data folder and contents to the transformed bucket

1.  **Run the Glue Crawler**
   + In the AWS Glue Console, trigger/run the Glue Crawler
   + Once successful, view the Crawler’s CloudWatch logs to observe that tables were created

### Using SageMaker Studio
<a name="using-sagemaker-studio"></a>

1.  **Assume the data-scientist role**
   + This role is configured with AssumeRole trust to the local account by default
   + Important: The role session name must match the userid specified in the datascience-team.yaml configuration

1.  **Access SageMaker Studio**
   + Navigate to the Amazon SageMaker console
   + Go to the Domain section and find the deployed SageMaker Studio Domain
   + Launch the user profile matching your role session name/userid
   + SageMaker Studio should launch

1.  **Work with data in Athena**
   + In the Athena Query Editor, select the Workgroup that Secure AI Foundations deployed from the dropdown list
   + The tables created by the crawler should be available for query under the Database that Secure AI Foundations created
   + Run queries to explore and analyze your data

1.  **Develop ML models**
   + Use the pre-configured Jupyter notebooks in SageMaker Studio
   + Access your data through the Athena integration
   + Train models using SageMaker’s built-in algorithms or custom code
   + Deploy models to SageMaker endpoints for inference

For more detailed information about the configuration files and their purposes, refer to the README.md file in the starter\_kits/basic\_datascience\_platform directory of the MDAA repository.
