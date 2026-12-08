---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/ram_example_ram_CreateResourceShare_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `CreateResourceShare` with an AWS SDK or CLI

The following code examples show how to use `CreateResourceShare`.

Action examples are code excerpts from larger programs and must be run in context. You can see this action in context in the following code example:
+  [Share documents with organizations](ram_example_ram_ShareDocuments_Scenario_section.md)

------
#### [ CLI ]

**AWS CLI**
**Example 1: To create a resource share**
The following `create-resource-share` example creates an empty resource share with the specified name. You must separately add resources, principals, and permissions to the share.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": true,
        "status": "ACTIVE",
        "creationTime": 1634586271.302,
        "lastUpdatedTime": 1634586271.302
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
**Example 2: To create a resource share with AWS accounts as principals**
The following `create-resource-share` example creates a resource share and grants access to the specified AWS account (123456789111). If the specified principals are not part of the same AWS Organization, then invitations are sent and must be accepted before access is granted.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}} \
    --principals {{123456789111}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": true,
        "status": "ACTIVE",
        "creationTime": 1634586751.437,
        "lastUpdatedTime": 1634586751.437
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
**Example 3: To create a resource share restricted to your AWS Organization**
The following `create-resource-share` example creates a resource share that is restricted to accounts in the AWS Organization that your account is a member of, and adds the specified OU as a principal. All accounts in that OU can use the resources in the resource share.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}} \
    --no-allow-external-principals \
    --principals {{arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": false,
        "status": "ACTIVE",
        "creationTime": 1634587042.49,
        "lastUpdatedTime": 1634587042.49
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
+  For API details, see [CreateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/create-resource-share.html) in *AWS CLI Command Reference*.

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/ssm/scenarios/ssm_document_sharing#code-examples).

```python
    def create_resource_share(
        self,
        name: str,
        resource_arns: Optional[List[str]] = None,
        principals: Optional[List[str]] = None,
        allow_external_principals: bool = False,
        tags: Optional[List[Dict[str, str]]] = None,
    ) -> Dict[str, Any]:
        """
        Creates a resource share with specified resources and principals.

        :param name: A descriptive name for the resource share.
        :param resource_arns: List of ARNs of resources to include in the share.
        :param principals: List of principal ARNs (orgs, OUs, or accounts) to share with.
        :param allow_external_principals: Whether to allow sharing outside the org.
        :param tags: Optional list of tags to attach to the resource share. RAM tags
                     use lowercase keys, such as {"key": "Name", "value": "Demo"}.
                     SSM tags use capitalized keys, such as
                     {"Key": "Name", "Value": "Demo"}.
        :return: The resource share object from the response.
        """
        if resource_arns is None:
            resource_arns = list()
        if principals is None:
            principals = list()
        if tags is None:
            tags = list()
        try:
            params = dict()
            params["name"] = name
            # Always send this value. The RAM default is true, so leaving it out
            # would allow sharing with accounts outside your organization.
            params["allowExternalPrincipals"] = allow_external_principals
            if resource_arns:
                params["resourceArns"] = resource_arns
            if principals:
                params["principals"] = principals
            if tags:
                params["tags"] = tags
            response = self.ram_client.create_resource_share(**params)
            resource_share = response.get("resourceShare", dict())
            logger.info(
                "Created RAM resource share '%s' with status '%s'.",
                name,
                resource_share.get("status"),
            )
            return resource_share
        except ClientError as err:
            if err.response["Error"]["Code"] == "MalformedArnException":
                logger.error(
                    "Malformed ARN in request. Verify resource ARN format "
                    "(arn:aws:ssm:region:account-id:document/name) and "
                    "principal ARN format "
                    "(arn:aws:organizations::account-id:organization/o-id)."
                )
            raise
```
+  For API details, see [CreateResourceShare](https://docs.aws.amazon.com/goto/boto3/ram-2018-01-04/CreateResourceShare) in *AWS SDK for Python (Boto3) API Reference*.

------
