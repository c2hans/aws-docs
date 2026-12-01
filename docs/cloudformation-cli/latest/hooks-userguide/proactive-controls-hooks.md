---
source_url: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.html
---

# AWS-managed proactive controls

AWS-managed proactive controls check CloudFormation stack operations before any resource changes. They help you meet security and compliance requirements and prevent common deployment mistakes. AWS provides them in two groups:
+ **Data protection and business continuity controls** check whether a stack operation deletes or replaces a resource that stores data your applications use or that your applications depend on. You enable or disable each control and set its mode in CloudFormation. For more information, see [Data protection and business continuity controls](aws-managed-proactive-controls.md).
+ **Security and compliance controls from the Control Catalog** check resource settings against security and compliance requirements. You select the controls and enable them in AWS Control Tower or in CloudFormation. For more information, see [Security and compliance controls from the Control Catalog](proactive-controls-control-catalog.md).

## Compare the two groups of AWS-managed proactive controls
<a name="proactive-controls-comparison"></a>

The following table compares the two groups of AWS-managed proactive controls.

| Feature | Data protection and business continuity controls | Security and compliance controls from the Control Catalog |
| --- | --- | --- |
| How you enable them | Enable or disable each control. | Select the controls and enable them together, in AWS Control Tower or in CloudFormation. |
| Mode | Set for each control. | One mode for the controls that you enable together. |
| Enabled by default | Data protection controls that check for resources still in use. | None. |
| Where you manage them | The proactive controls table on the Hooks page of the CloudFormation console, or the AWS CLI. | AWS Control Tower or CloudFormation. |

**Topics**
+ [Compare the two groups of AWS-managed proactive controls](#proactive-controls-comparison)
+ [Data protection and business continuity controls](aws-managed-proactive-controls.md)
+ [Security and compliance controls from the Control Catalog](proactive-controls-control-catalog.md)
