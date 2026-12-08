---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/ram_example_ram_DeleteResourceShare_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `DeleteResourceShare` with an AWS SDK or CLI

The following code examples show how to use `DeleteResourceShare`.

Action examples are code excerpts from larger programs and must be run in context. You can see this action in context in the following code example:
+  [Share documents with organizations](ram_example_ram_ShareDocuments_Scenario_section.md)

------
#### [ CLI ]

**AWS CLI**
**To delete a resource share**
The following `delete-resource-share` example deletes the specified resource share.

```
aws ram delete-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "returnValue": true
}
```
For more information, see [Deleting a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-delete.html) in the *AWS RAM User Guide*.
+  For API details, see [DeleteResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/delete-resource-share.html) in *AWS CLI Command Reference*.

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/ssm/scenarios/ssm_document_sharing#code-examples).

```python
    def delete_resource_share(self, resource_share_arn: str) -> bool:
        """
        Deletes the specified resource share.

        :param resource_share_arn: The ARN of the resource share to delete.
        :return: True if deletion was successful.
        """
        try:
            response = self.ram_client.delete_resource_share(
                resourceShareArn=resource_share_arn
            )
            success = response.get("returnValue", False)
            logger.info("Deleted resource share '%s': %s.", resource_share_arn, success)
            return success
        except ClientError as err:
            if err.response["Error"]["Code"] == "InvalidStateTransitionException":
                logger.error(
                    "Resource share '%s' is not in a valid state for deletion. "
                    "Ensure all associations are removed and the share is ACTIVE.",
                    resource_share_arn,
                )
            raise
```
+  For API details, see [DeleteResourceShare](https://docs.aws.amazon.com/goto/boto3/ram-2018-01-04/DeleteResourceShare) in *AWS SDK for Python (Boto3) API Reference*.

------
