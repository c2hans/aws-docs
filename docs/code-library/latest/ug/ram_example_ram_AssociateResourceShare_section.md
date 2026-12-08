---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/ram_example_ram_AssociateResourceShare_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `AssociateResourceShare` with an AWS SDK or CLI

The following code examples show how to use `AssociateResourceShare`.

Action examples are code excerpts from larger programs and must be run in context. You can see this action in context in the following code example:
+  [Share documents with organizations](ram_example_ram_ShareDocuments_Scenario_section.md)

------
#### [ CLI ]

**AWS CLI**
**Example 1: To associate a resource with a resource share**
The following `associate-resource-share` example adds a license configuration to the specified resource share.

```
aws ram associate-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --resource-arns {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-36be0485f5ae379cc74cf8e92EXAMPLE}}
```
Output:

```
{
    "resourceShareAssociations": [
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "associatedEntity": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-36be0485f5ae379cc74cf8e92EXAMPLE",
            "associationType": "RESOURCE",
            "status": "ASSOCIATING",
            "external": false
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
**Example 2: To associate a principal with a resource share**
The following `associate-resource-share` example grants access for the specified resource share to all accounts in the specified organizational unit.

```
aws ram associate-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --principals {{arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE}}
```
Output:

```
{
    "resourceShareAssociations": [
        {
            "status": "ASSOCIATING",
            "associationType": "PRINCIPAL",
            "associatedEntity": "arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE",
            "external": false,
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [AssociateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/associate-resource-share.html) in *AWS CLI Command Reference*.

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/ssm/scenarios/ssm_document_sharing#code-examples).

```python
    def associate_resource_share(
        self,
        resource_share_arn: str,
        resource_arns: Optional[List[str]] = None,
        principals: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Adds principals or resources to an existing resource share.

        :param resource_share_arn: The ARN of the resource share to update.
        :param resource_arns: Optional list of resource ARNs to add.
        :param principals: Optional list of principal ARNs to add.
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
            response = self.ram_client.associate_resource_share(**params)
            associations = response.get("resourceShareAssociations", list())
            logger.info(
                "Associated %d item(s) with resource share '%s'.",
                len(associations),
                resource_share_arn,
            )
            return associations
        except ClientError as err:
            if err.response["Error"]["Code"] == "OperationNotPermittedException":
                logger.error(
                    "Not permitted to associate with resource share '%s'. "
                    "Verify IAM permissions include ram:AssociateResourceShare "
                    "and that AWS Organizations integration is enabled in RAM.",
                    resource_share_arn,
                )
            raise
```
+  For API details, see [AssociateResourceShare](https://docs.aws.amazon.com/goto/boto3/ram-2018-01-04/AssociateResourceShare) in *AWS SDK for Python (Boto3) API Reference*.

------
