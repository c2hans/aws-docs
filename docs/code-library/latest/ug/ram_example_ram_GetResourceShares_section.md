---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/ram_example_ram_GetResourceShares_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `GetResourceShares` with an AWS SDK or CLI

The following code examples show how to use `GetResourceShares`.

Action examples are code excerpts from larger programs and must be run in context. You can see this action in context in the following code example:
+  [Share documents with organizations](ram_example_ram_ShareDocuments_Scenario_section.md)

------
#### [ CLI ]

**AWS CLI**
**Example 1: To list resource shares you own and share with others**
The following `get-resource-shares` example lists the resource shares that created and are sharing with others.

```
aws ram get-resource-shares \
    --resource-owner {{SELF}}
```
Output:

```
{
    "resourceShares": [
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "name": "my-resource-share",
            "owningAccountId": "123456789012",
            "allowExternalPrincipals": false,
            "status": "ACTIVE",
            "tags": [
                {
                    "key": "project",
                    "value": "lima"
                }
            ],
            "creationTime": 1565295733.282,
            "lastUpdatedTime": 1565295733.282
        },
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "name": "my-resource-share",
            "owningAccountId": "123456789012",
            "allowExternalPrincipals": true,
            "status": "ACTIVE",
            "creationTime": 1565295733.282,
            "lastUpdatedTime": 1565295733.282
        }
    ]
}
```
For more information, see [Viewing resource shares you created in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-view-rs.html) in the *AWS RAM User Guide*.
**Example 2: To list resource shares owned by others and shared with you**
The following `get-resource-shares` example lists the resource shares that others created and shared with you. In this example, there are none.

```
aws ram get-resource-shares \
    --resource-owner {{OTHER-ACCOUNTS}}
```
Output:

```
{
    "resourceShares": []
}
```
For more information, see [Viewing resource shares shared with you](https://docs.aws.amazon.com/ram/latest/userguide/working-with-shared-view-rs.html) in the *AWS RAM User Guide*.
+  For API details, see [GetResourceShares](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/get-resource-shares.html) in *AWS CLI Command Reference*.

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/ssm/scenarios/ssm_document_sharing#code-examples).

```python
    def get_resource_shares(
        self,
        resource_owner: str = "SELF",
        resource_share_arns: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Retrieves details about resource shares you own or that are shared
        with you. Uses a paginator, so the results include every page.

        :param resource_owner: 'SELF' for owned shares, 'OTHER-ACCOUNTS' for shares
                               received from others.
        :param resource_share_arns: Optional list of resource share ARNs to filter by.
        :return: List of resource share objects.
        """
        if resource_share_arns is None:
            resource_share_arns = list()
        try:
            params = dict()
            params["resourceOwner"] = resource_owner
            if resource_share_arns:
                params["resourceShareArns"] = resource_share_arns
            shares = list()
            paginator = self.ram_client.get_paginator("get_resource_shares")
            for page in paginator.paginate(**params):
                shares.extend(page.get("resourceShares", list()))
            logger.info("Retrieved %d resource share(s).", len(shares))
            return shares
        except ClientError as err:
            if err.response["Error"]["Code"] == "InvalidParameterException":
                logger.error(
                    "Invalid parameter. Verify resourceOwner is 'SELF' or "
                    "'OTHER-ACCOUNTS' and ARNs are properly formatted."
                )
            raise
```
+  For API details, see [GetResourceShares](https://docs.aws.amazon.com/goto/boto3/ram-2018-01-04/GetResourceShares) in *AWS SDK for Python (Boto3) API Reference*.

------
