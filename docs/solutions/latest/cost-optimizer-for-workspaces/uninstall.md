---
source_url: https://docs.aws.amazon.com/solutions/latest/cost-optimizer-for-workspaces/uninstall.html
---

# Uninstall the solution

You can uninstall Cost Optimizer for Amazon WorkSpaces from the AWS Management Console or by using the [AWS Command Line Interface](https://aws.amazon.com/cli/) (AWS CLI). Delete all the spoke account stacks and then delete the hub account stack.

## Using the AWS Management Console
<a name="using-the-aws-management-console"></a>

1. Sign in to the [AWS CloudFormation console](https://console.aws.amazon.com/cloudformation/home?) for spoke accounts.

1. Select this solution’s spoke account main stack.

1. Choose **Delete**.

1. Sign in to the CloudFormation console for the hub account.

1. Select this solution’s hub account stack.

1. Choose **Delete**.

## Using AWS Command Line Interface
<a name="using-the-aws-command-line-interface"></a>

Determine whether the (AWS CLI) is available in your environment. For installation instructions, refer to [What Is the AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html) in the *AWS CLI User Guide*. After confirming that the AWS CLI is available, run the following command.

```bash
$ aws cloudformation delete-stack --stack-name <installation-stack-name>
```

## Remove a spoke account while keeping the hub
<a name="remove-a-spoke-account"></a>

Deleting a spoke stack does not remove the spoke account from the hub account’s spoke account table. The hub skips the account on later runs and logs a warning. To remove the entry:

1. Sign in to the [AWS CloudFormation console](https://console.aws.amazon.com/cloudformation/home?) for the hub account.

1. Select this solution’s hub account stack, and on the **Resources** tab filter by **SpokeAccountTable**. Choose the link to open the table.

1. Choose **Explore table items**.

1. Select the item whose `account_id` is the removed spoke account, and choose **Actions**, then **Delete items**.

To use the AWS CLI instead, list the entries and then delete the item using the exact `account_id` and `role_name` values returned. The `role_name` attribute contains the spoke role ARN.

```bash
$ aws dynamodb scan --table-name <spoke-account-table-name> --projection-expression "account_id, role_name"
$ aws dynamodb delete-item --table-name <spoke-account-table-name> --key '{"account_id":{"S":"<account-id>"},"role_name":{"S":"<role-arn>"}}'
```

**Note**
If the spoke account’s `Workspaces-Admin-Spoke-<region>` role still exists after you delete the spoke stack, the hub continues to manage WorkSpaces in that account. Delete the role, or remove the entry from the table, to stop the hub from managing the account.
