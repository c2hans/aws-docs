---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/ram_example_ram_DisassociateResourceShare_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `DisassociateResourceShare` with an AWS SDK or CLI

The following code examples show how to use `DisassociateResourceShare`.

Action examples are code excerpts from larger programs and must be run in context. You can see this action in context in the following code example:
+  [Share documents with organizations](ram_example_ram_ShareDocuments_Scenario_section.md)

------
#### [ CLI ]

**AWS CLI**
**To remove a resource from a resource share**
The following `disassociate-resource-share` example removes the specified resource, in this case a VPC subnet, from the specified resource share. Any principals with access to the resource share can no longer perform operations on that resource.

```
aws ram disassociate-resource-share \
    --resource-arns {{arn:aws:ec2:us-west-2:123456789012:subnet/subnet-0250c25a1fEXAMPLE}} \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "resourceShareAssociations": [
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "associatedEntity": "arn:aws:ec2:us-west-2:123456789012:subnet/subnet-0250c25a1fEXAMPLE",
            "associationType": "RESOURCE",
            "status": "DISASSOCIATING",
            "external": false
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [DisassociateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/disassociate-resource-share.html) in *AWS CLI Command Reference*.

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/ssm/scenarios/ssm_document_sharing#code-examples).

```python
    def disassociate_resource_share(
        self,
        resource_share_arn: str,
        resource_arns: Optional[List[str]] = None,
        principals: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Removes principals or resources from a resource share.

        :param resource_share_arn: The ARN of the resource share to update.
        :param resource_arns: Optional list of resource ARNs to remove.
        :param principals: Optional list of principal ARNs to remove.
        :return: List of resource share association objects.
        """
        if resource_arns is None:
            resource_arns = list()
        if principals is None:
            principals = list()
        try:
            params = dict()
            params["resourceShareArn"] = resource_share_arn
            if resource_arns:
                params["resourceArns"] = resource_arns
            if principals:
                params["principals"] = principals
            response = self.ram_client.disassociate_resource_share(**params)
            associations = response.get("resourceShareAssociations", list())
            logger.info(
                "Disassociated %d item(s) from resource share '%s'.",
                len(associations),
                resource_share_arn,
            )
            return associations
        except ClientError as err:
            if err.response["Error"]["Code"] == "UnknownResourceException":
                logger.error(
                    "Resource share or principal not found. Verify the resource "
                    "share ARN '%s' exists and the principal is currently "
                    "associated.",
                    resource_share_arn,
                )
            raise
```
+  For API details, see [DisassociateResourceShare](https://docs.aws.amazon.com/goto/boto3/ram-2018-01-04/DisassociateResourceShare) in *AWS SDK for Python (Boto3) API Reference*.

------
