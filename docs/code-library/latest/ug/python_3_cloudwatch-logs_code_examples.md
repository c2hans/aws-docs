---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/python_3_cloudwatch-logs_code_examples.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# CloudWatch Logs examples using SDK for Python (Boto3)

The following code examples show you how to perform actions and implement common scenarios by using the AWS SDK for Python (Boto3) with CloudWatch Logs.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

*Scenarios* are code examples that show you how to accomplish specific tasks by calling multiple functions within a service or combined with other AWS services.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

**Topics**
+ [Get started](#get_started)
+ [Actions](#actions)
+ [Scenarios](#scenarios)

## Get started
<a name="get_started"></a>

### Hello CloudWatch Logs
<a name="cloudwatch-logs_Hello_python_3_topic"></a>

The following code example shows how to get started using CloudWatch Logs.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).

```python
def hello_cloudwatch_logs() -> None:
    """
    Verifies connectivity to CloudWatch Logs by calling DescribeLogGroups
    and displaying the first page of log groups with name, ARN, and
    creation time.
    """
    logs_client = boto3.client("logs")

    try:
        response = logs_client.describe_log_groups()
        log_groups = response.get("logGroups", list())

        if not log_groups:
            print("No log groups found in this Region for your account.")
        else:
            print(f"Found {len(log_groups)} log group(s):\n")
            for lg in log_groups:
                name = lg.get("logGroupName", "N/A")
                arn = lg.get("arn", "N/A")
                creation_ms = lg.get("creationTime", 0)
                creation_dt = datetime.fromtimestamp(
                    creation_ms / 1000, tz=timezone.utc
                )
                print(f"  Name: {name}")
                print(f"  ARN:  {arn}")
                print(f"  Created: {creation_dt.strftime('%Y-%m-%d %H:%M:%S UTC')}")
                print()

    except ClientError as error:
        logger.error(
            "Failed to describe log groups: %s",
            error.response["Error"]["Message"],
        )
        raise
```
+  For API details, see [DescribeLogGroups](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeLogGroups) in *AWS SDK for Python (Boto3) API Reference*.

## Actions
<a name="actions"></a>

### `CreateLogGroup`
<a name="cloudwatch-logs_CreateLogGroup_python_3_topic"></a>

The following code example shows how to use `CreateLogGroup`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def create_log_group(
        self,
        log_group_name: str,
        log_group_class: Optional[str] = None,
    ) -> None:
        """
        Creates a CloudWatch Logs log group.

        :param log_group_name: The name of the log group.
        :param log_group_class: The class of the log group (for example, STANDARD or ESSENTIALS).
        :raises ClientError: If the API call fails.
        """
        try:
            params = dict()
            params["logGroupName"] = log_group_name
            if log_group_class is not None:
                params["logGroupClass"] = log_group_class
            self.client.create_log_group(**params)
            logger.info("Created log group '%s'.", log_group_name)
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceAlreadyExistsException":
                logger.warning(
                    "Log group '%s' already exists. Continuing.", log_group_name
                )
            else:
                logger.error(
                    "Failed to create log group '%s': %s", log_group_name, error
                )
                raise
```
+  For API details, see [CreateLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/CreateLogGroup) in *AWS SDK for Python (Boto3) API Reference*.

### `CreateLogStream`
<a name="cloudwatch-logs_CreateLogStream_python_3_topic"></a>

The following code example shows how to use `CreateLogStream`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def create_log_stream(
        self,
        log_group_name: str,
        log_stream_name: str,
    ) -> None:
        """
        Creates a log stream within a log group.

        :param log_group_name: The name of the log group.
        :param log_stream_name: The name of the log stream.
        :raises ClientError: If the API call fails.
        """
        try:
            self.client.create_log_stream(
                logGroupName=log_group_name,
                logStreamName=log_stream_name,
            )
            logger.info(
                "Created log stream '%s' in log group '%s'.",
                log_stream_name,
                log_group_name,
            )
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceAlreadyExistsException":
                logger.warning(
                    "Log stream '%s' already exists. Continuing.", log_stream_name
                )
            else:
                logger.error(
                    "Failed to create log stream '%s': %s", log_stream_name, error
                )
                raise
```
+  For API details, see [CreateLogStream](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/CreateLogStream) in *AWS SDK for Python (Boto3) API Reference*.

### `DeleteAccountPolicy`
<a name="cloudwatch-logs_DeleteAccountPolicy_python_3_topic"></a>

The following code example shows how to use `DeleteAccountPolicy`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def delete_account_policy(
        self,
        policy_name: str,
        policy_type: str,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """
        Deletes an account-level policy or previews the impact of deletion.

        :param policy_name: The name of the policy to delete.
        :param policy_type: The type of policy to delete.
        :param dry_run: When True, previews impact without deleting.
        :return: The response from DeleteAccountPolicy.
        :raises ClientError: If the API call fails.
        """
        try:
            params = dict()
            params["policyName"] = policy_name
            params["policyType"] = policy_type
            params["dryRun"] = dry_run
            response = self.client.delete_account_policy(**params)
            if dry_run:
                logger.info(
                    "Dry run completed for deleting account policy '%s'.",
                    policy_name,
                )
            else:
                logger.info("Deleted account policy '%s'.", policy_name)
            return response
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.error(
                    "Account policy '%s' not found. It may have already been deleted.",
                    policy_name,
                )
            else:
                logger.error(
                    "Failed to delete account policy '%s': %s",
                    policy_name,
                    error,
                )
            raise
```
+  For API details, see [DeleteAccountPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteAccountPolicy) in *AWS SDK for Python (Boto3) API Reference*.

### `DeleteLogGroup`
<a name="cloudwatch-logs_DeleteLogGroup_python_3_topic"></a>

The following code example shows how to use `DeleteLogGroup`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def delete_log_group(self, log_group_name: str) -> None:
        """
        Deletes a log group and permanently deletes all archived log events.

        :param log_group_name: The name of the log group to delete.
        :raises ClientError: If the API call fails.
        """
        try:
            self.client.delete_log_group(logGroupName=log_group_name)
            logger.info("Deleted log group '%s'.", log_group_name)
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.info(
                    "Log group '%s' not found. It may have already been deleted.",
                    log_group_name,
                )
            else:
                logger.error(
                    "Failed to delete log group '%s': %s", log_group_name, error
                )
                raise
```
+  For API details, see [DeleteLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteLogGroup) in *AWS SDK for Python (Boto3) API Reference*.

### `DeleteSyslogConfiguration`
<a name="cloudwatch-logs_DeleteSyslogConfiguration_python_3_topic"></a>

The following code example shows how to use `DeleteSyslogConfiguration`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).

```python
    def delete_syslog_configuration(
        self, log_group_identifier: str, vpc_endpoint_id: str
    ) -> None:
        """
        Deletes a syslog configuration for a log group. After deletion, syslog
        data is no longer ingested through the specified VPC endpoint.

        :param log_group_identifier: The name or ARN of the log group.
        :param vpc_endpoint_id: The ID of the VPC endpoint associated with the
            syslog configuration.
        :raises ClientError: If the syslog configuration does not exist (in which
            case the error is logged but not re-raised during cleanup).
        """
        try:
            self.logs_client.delete_syslog_configuration(
                logGroupIdentifier=log_group_identifier,
                vpcEndpointId=vpc_endpoint_id,
            )
            logger.info(
                "Deleted syslog configuration for log group '%s' and VPC endpoint '%s'.",
                log_group_identifier,
                vpc_endpoint_id,
            )
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.info(
                    "Syslog configuration does not exist or was already deleted: %s",
                    error.response["Error"]["Message"],
                )
            else:
                logger.error(
                    "Failed to delete syslog configuration: %s",
                    error.response["Error"]["Message"],
                )
                raise
```
+  For API details, see [DeleteSyslogConfiguration](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteSyslogConfiguration) in *AWS SDK for Python (Boto3) API Reference*.

### `DescribeAccountPolicies`
<a name="cloudwatch-logs_DescribeAccountPolicies_python_3_topic"></a>

The following code example shows how to use `DescribeAccountPolicies`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def describe_account_policies(
        self,
        policy_type: str,
        policy_name: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        """
        Returns a list of account policies filtered by policy type.

        :param policy_type: The type of policy to retrieve.
        :param policy_name: Optional filter to only the policy with this name.
        :return: A list of account policy dictionaries.
        :raises ClientError: If the API call fails.
        """
        try:
            params = dict()
            params["policyType"] = policy_type
            if policy_name is not None:
                params["policyName"] = policy_name
            response = self.client.describe_account_policies(**params)
            policies = response.get("accountPolicies", list())
            logger.info(
                "Described %d account policies of type '%s'.",
                len(policies),
                policy_type,
            )
            return policies
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.error(
                    "Account policy '%s' not found.", policy_name or policy_type
                )
            else:
                logger.error("Failed to describe account policies: %s", error)
            raise
```
+  For API details, see [DescribeAccountPolicies](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeAccountPolicies) in *AWS SDK for Python (Boto3) API Reference*.

### `DescribeLogGroups`
<a name="cloudwatch-logs_DescribeLogGroups_python_3_topic"></a>

The following code example shows how to use `DescribeLogGroups`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def describe_log_groups(
        self,
        log_group_name_prefix: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        """
        Returns information about log groups.

        :param log_group_name_prefix: Filter by prefix.
        :return: A list of log group description dictionaries.
        :raises ClientError: If the API call fails.
        """
        try:
            params = dict()
            if log_group_name_prefix is not None:
                params["logGroupNamePrefix"] = log_group_name_prefix
            log_groups = list()
            paginator = self.client.get_paginator("describe_log_groups")
            for page in paginator.paginate(**params):
                log_groups.extend(page.get("logGroups", list()))
            logger.info("Described %d log groups.", len(log_groups))
            return log_groups
        except ClientError as error:
            if error.response["Error"]["Code"] == "InvalidParameterException":
                logger.error("Invalid parameters for DescribeLogGroups: %s", error)
            else:
                logger.error("Failed to describe log groups: %s", error)
            raise
```
+  For API details, see [DescribeLogGroups](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeLogGroups) in *AWS SDK for Python (Boto3) API Reference*.

### `GetQueryResults`
<a name="cloudwatch-logs_GetQueryResults_python_3_topic"></a>

The following code example shows how to use `GetQueryResults`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs#code-examples).

```python
    def _wait_for_query_results(self, client, query_id):
        """
        Waits for the query to complete and retrieves the results.

        :param query_id: The ID of the initiated query.
        :type query_id: str
        :return: A list containing the results of the query.
        :rtype: list
        """
        while True:
            time.sleep(1)
            results = client.get_query_results(queryId=query_id)
            if results["status"] in [
                "Complete",
                "Failed",
                "Cancelled",
                "Timeout",
                "Unknown",
            ]:
                return results.get("results", [])
```
+  For API details, see [GetQueryResults](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/GetQueryResults) in *AWS SDK for Python (Boto3) API Reference*.

### `ListSyslogConfigurations`
<a name="cloudwatch-logs_ListSyslogConfigurations_python_3_topic"></a>

The following code example shows how to use `ListSyslogConfigurations`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).

```python
    def list_syslog_configurations(
        self,
        log_group_identifier: Optional[str] = None,
        vpc_endpoint_id: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        """
        Lists syslog configurations, optionally filtered by log group or VPC endpoint.

        Handles pagination by following nextToken until all results are returned.

        :param log_group_identifier: Optional log group name or ARN to filter by.
        :param vpc_endpoint_id: Optional VPC endpoint ID to filter by.
        :return: A list of syslog configuration dictionaries.
        :raises ClientError: If a filter parameter is invalid.
        """
        try:
            configurations = list()
            params = dict()
            if log_group_identifier is not None:
                params["logGroupIdentifier"] = log_group_identifier
            if vpc_endpoint_id is not None:
                params["vpcEndpointId"] = vpc_endpoint_id

            while True:
                response = self.logs_client.list_syslog_configurations(**params)
                configurations.extend(response.get("syslogConfigurations", list()))
                next_token = response.get("nextToken", None)
                if next_token is None:
                    break
                params["nextToken"] = next_token

            logger.info("Listed %d syslog configuration(s).", len(configurations))
            return configurations
        except ClientError as error:
            if error.response["Error"]["Code"] == "InvalidParameterException":
                logger.error(
                    "Invalid filter parameter: %s. Ensure the log group identifier "
                    "or VPC endpoint ID is correctly formatted.",
                    error.response["Error"]["Message"],
                )
            else:
                logger.error(
                    "Failed to list syslog configurations: %s",
                    error.response["Error"]["Message"],
                )
            raise
```
+  For API details, see [ListSyslogConfigurations](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/ListSyslogConfigurations) in *AWS SDK for Python (Boto3) API Reference*.

### `PutAccountPolicy`
<a name="cloudwatch-logs_PutAccountPolicy_python_3_topic"></a>

The following code example shows how to use `PutAccountPolicy`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def put_account_policy(
        self,
        policy_name: str,
        policy_document: str,
        policy_type: str,
        selection_criteria: Optional[str] = None,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """
        Creates or updates an account-level policy.

        :param policy_name: The name of the policy.
        :param policy_document: Policy configuration as a JSON string.
        :param policy_type: The type of policy (e.g., RETENTION_POLICY).
        :param selection_criteria: Limits the policy to a subset of log groups.
        :param dry_run: When True, previews impact without creating the policy.
        :return: The response from PutAccountPolicy.
        :raises ClientError: If the API call fails.
        """
        try:
            params = dict()
            params["policyName"] = policy_name
            params["policyDocument"] = policy_document
            params["policyType"] = policy_type
            if selection_criteria is not None:
                params["selectionCriteria"] = selection_criteria
            params["dryRun"] = dry_run
            response = self.client.put_account_policy(**params)
            if dry_run:
                logger.info("Dry run completed for account policy '%s'.", policy_name)
            else:
                logger.info("Created account policy '%s'.", policy_name)
            return response
        except ClientError as error:
            if error.response["Error"]["Code"] == "InvalidParameterException":
                logger.error("Invalid parameters for PutAccountPolicy: %s", error)
            else:
                logger.error(
                    "Failed to put account policy '%s': %s", policy_name, error
                )
            raise
```
+  For API details, see [PutAccountPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutAccountPolicy) in *AWS SDK for Python (Boto3) API Reference*.

### `PutLogEvents`
<a name="cloudwatch-logs_PutLogEvents_python_3_topic"></a>

The following code example shows how to use `PutLogEvents`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def put_log_events(
        self,
        log_group_name: str,
        log_stream_name: str,
        messages: list[str],
    ) -> dict[str, Any]:
        """
        Uploads a batch of log events to a specified log stream.

        :param log_group_name: The name of the log group.
        :param log_stream_name: The name of the log stream.
        :param messages: A list of log event messages.
        :return: The response from PutLogEvents.
        :raises ClientError: If the API call fails.
        """
        try:
            timestamp = int(time.time() * 1000)
            log_events = list()
            for i, message in enumerate(messages):
                log_events.append({"timestamp": timestamp + i, "message": message})
            response = self.client.put_log_events(
                logGroupName=log_group_name,
                logStreamName=log_stream_name,
                logEvents=log_events,
            )
            logger.info(
                "Put %d log events into '%s/%s'.",
                len(messages),
                log_group_name,
                log_stream_name,
            )
            return response
        except ClientError as error:
            if error.response["Error"]["Code"] == "InvalidParameterException":
                logger.error("Invalid parameters for PutLogEvents: %s", error)
            else:
                logger.error("Failed to put log events: %s", error)
            raise
```
+  For API details, see [PutLogEvents](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutLogEvents) in *AWS SDK for Python (Boto3) API Reference*.

### `PutResourcePolicy`
<a name="cloudwatch-logs_PutResourcePolicy_python_3_topic"></a>

The following code example shows how to use `PutResourcePolicy`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).

```python
    def put_resource_policy(
        self,
        log_group_arn: str,
        vpc_endpoint_id: str,
    ) -> dict[str, Any]:
        """
        Creates or updates a resource-scoped policy on a log group that grants
        the syslog.logs.amazonaws.com service principal permission to call
        logs:PutLogEvents and logs:CreateLogStream.

        A resource-scoped policy (one attached to a specific log group) is
        specified with resourceArn and policyDocument. The PutResourcePolicy
        API does not allow policyName to be combined with resourceArn.

        :param log_group_arn: The ARN of the log group (with trailing :*).
        :param vpc_endpoint_id: The VPC endpoint ID to scope the condition.
        :return: The resource policy response.
        """
        policy_document = json.dumps(
            {
                "Version":"2012-10-17",
                "Statement": [
                    {
                        "Sid": "SyslogIngestPermissions",
                        "Effect": "Allow",
                        "Principal": {"Service": "syslog.logs.amazonaws.com"},
                        "Action": [
                            "logs:PutLogEvents",
                            "logs:CreateLogStream",
                        ],
                        "Resource": log_group_arn,
                        "Condition": {
                            "StringEquals": {"aws:sourceVpce": vpc_endpoint_id}
                        },
                    }
                ],
            }
        )
        try:
            response = self.logs_client.put_resource_policy(
                policyDocument=policy_document,
                resourceArn=log_group_arn,
            )
            logger.info("Put resource policy on log group '%s'.", log_group_arn)
            return response
        except ClientError as error:
            logger.error(
                "Failed to put resource policy: %s",
                error.response["Error"]["Message"],
            )
            raise
```
+  For API details, see [PutResourcePolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutResourcePolicy) in *AWS SDK for Python (Boto3) API Reference*.

### `PutRetentionPolicy`
<a name="cloudwatch-logs_PutRetentionPolicy_python_3_topic"></a>

The following code example shows how to use `PutRetentionPolicy`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).

```python
    def put_retention_policy(
        self,
        log_group_name: str,
        retention_in_days: int,
    ) -> None:
        """
        Sets the retention period for a specific log group.

        :param log_group_name: The name of the log group.
        :param retention_in_days: Number of days to retain log events.
        :raises ClientError: If the API call fails.
        """
        try:
            self.client.put_retention_policy(
                logGroupName=log_group_name,
                retentionInDays=retention_in_days,
            )
            logger.info(
                "Set retention policy on '%s' to %d days.",
                log_group_name,
                retention_in_days,
            )
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.error(
                    "Log group '%s' not found. Cannot set retention policy.",
                    log_group_name,
                )
            else:
                logger.error(
                    "Failed to set retention policy on '%s': %s",
                    log_group_name,
                    error,
                )
            raise
```
+  For API details, see [PutRetentionPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutRetentionPolicy) in *AWS SDK for Python (Boto3) API Reference*.

### `PutSyslogConfiguration`
<a name="cloudwatch-logs_PutSyslogConfiguration_python_3_topic"></a>

The following code example shows how to use `PutSyslogConfiguration`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).

```python
    def put_syslog_configuration(
        self, log_group_identifier: str, vpc_endpoint_id: str
    ) -> None:
        """
        Creates or updates a syslog configuration for a log group. This enables
        ingestion of syslog data through the specified VPC endpoint.

        :param log_group_identifier: The name or ARN of the log group to associate
            with the syslog configuration.
        :param vpc_endpoint_id: The ID of the VPC endpoint to use for syslog
            ingestion.
        :raises ClientError: If the log group or VPC endpoint does not exist.
        """
        try:
            self.logs_client.put_syslog_configuration(
                logGroupIdentifier=log_group_identifier,
                vpcEndpointId=vpc_endpoint_id,
            )
            logger.info(
                "Created syslog configuration for log group '%s' with VPC endpoint '%s'.",
                log_group_identifier,
                vpc_endpoint_id,
            )
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.error(
                    "The specified log group or VPC endpoint does not exist: %s",
                    error.response["Error"]["Message"],
                )
            else:
                logger.error(
                    "Failed to put syslog configuration: %s",
                    error.response["Error"]["Message"],
                )
            raise
```
+  For API details, see [PutSyslogConfiguration](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutSyslogConfiguration) in *AWS SDK for Python (Boto3) API Reference*.

### `StartLiveTail`
<a name="cloudwatch-logs_StartLiveTail_python_3_topic"></a>

The following code example shows how to use `StartLiveTail`.

**SDK for Python (Boto3)**
Include the required files.

```python
import boto3
import time
from datetime import datetime
```
Start the Live Tail session.

```python
    # Initialize the client
    client = boto3.client('logs')

    start_time = time.time()

    try:
        response = client.start_live_tail(
            logGroupIdentifiers=log_group_identifiers,
            logStreamNames=log_streams,
            logEventFilterPattern=filter_pattern
        )
        event_stream = response['responseStream']
        # Handle the events streamed back in the response
        for event in event_stream:
            # Set a timeout to close the stream.
            # This will end the Live Tail session.
            if (time.time() - start_time >= 10):
                event_stream.close()
                break
            # Handle when session is started
            if 'sessionStart' in event:
                session_start_event = event['sessionStart']
                print(session_start_event)
            # Handle when log event is given in a session update
            elif 'sessionUpdate' in event:
                log_events = event['sessionUpdate']['sessionResults']
                for log_event in log_events:
                    print('[{date}] {log}'.format(date=datetime.fromtimestamp(log_event['timestamp']/1000),log=log_event['message']))
            else:
                # On-stream exceptions are captured here
                raise RuntimeError(str(event))
    except Exception as e:
        print(e)
```
+  For API details, see [StartLiveTail](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/StartLiveTail) in *AWS SDK for Python (Boto3) API Reference*.

### `StartQuery`
<a name="cloudwatch-logs_StartQuery_python_3_topic"></a>

The following code example shows how to use `StartQuery`.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs#code-examples).

```python
    def perform_query(self, date_range):
        """
        Performs the actual CloudWatch log query.

        :param date_range: A tuple representing the start and end datetime for the query.
        :type date_range: tuple
        :return: A list containing the query results.
        :rtype: list
        """
        client = boto3.client("logs")
        try:
            try:
                start_time = round(
                    self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[0])
                )
                end_time = round(
                    self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[1])
                )
                response = client.start_query(
                    logGroupName=self.log_group,
                    startTime=start_time,
                    endTime=end_time,
                    queryString=self.query_string,
                    limit=self.limit,
                )
                query_id = response["queryId"]
            except client.exceptions.ResourceNotFoundException as e:
                raise DateOutOfBoundsError(f"Resource not found: {e}")
            while True:
                time.sleep(1)
                results = client.get_query_results(queryId=query_id)
                if results["status"] in [
                    "Complete",
                    "Failed",
                    "Cancelled",
                    "Timeout",
                    "Unknown",
                ]:
                    return results.get("results", [])
        except DateOutOfBoundsError:
            return []

    def _initiate_query(self, client, date_range, max_logs):
        """
        Initiates the CloudWatch logs query.

        :param date_range: A tuple representing the start and end datetime for the query.
        :type date_range: tuple
        :param max_logs: The maximum number of logs to retrieve.
        :type max_logs: int
        :return: The query ID as a string.
        :rtype: str
        """
        try:
            start_time = round(
                self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[0])
            )
            end_time = round(
                self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[1])
            )
            response = client.start_query(
                logGroupName=self.log_group,
                startTime=start_time,
                endTime=end_time,
                queryString=self.query_string,
                limit=max_logs,
            )
            return response["queryId"]
        except client.exceptions.ResourceNotFoundException as e:
            raise DateOutOfBoundsError(f"Resource not found: {e}")
```
+  For API details, see [StartQuery](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/StartQuery) in *AWS SDK for Python (Boto3) API Reference*.

## Scenarios
<a name="scenarios"></a>

### Account-level retention and Essentials log class scenario
<a name="cloudwatch-logs_Scenario_AccountRetention_python_3_topic"></a>

The following code example shows how to:
+ Create log groups using Standard and Essentials log classes.
+ Set a log-group-level retention policy.
+ Use dry run to preview account-level retention policy impact.
+ Apply and verify an account-level retention policy.
+ Preview and delete the account-level retention policy.
+ Clean up all created resources.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/account_retention_essentials_log_class#code-examples).
Run an interactive scenario demonstrating account-level retention policies.

```python
class AccountRetentionScenario:
    """Runs an interactive scenario demonstrating account-level retention policies."""

    def __init__(self, wrapper: CloudWatchLogsWrapper) -> None:
        """
        Initializes the scenario with a CloudWatch Logs wrapper.

        :param wrapper: An instance of CloudWatchLogsWrapper.
        """
        self.wrapper = wrapper
        self.policy_created = False

    def run_scenario(self) -> None:
        """Runs the full account-level retention policy scenario."""
        print("-" * 88)
        print(
            "Welcome to the Amazon CloudWatch Logs Account-Level Retention"
            " Policies and Essentials Log Class scenario."
        )
        print("-" * 88)
        print(
            "The scenario creates two log groups and one account-level policy, and"
            " deletes them before it finishes. If it is interrupted and cleanup does"
            " not run, delete these resources yourself:"
        )
        print(f"  Account policy: {POLICY_NAME} (type RETENTION_POLICY)")
        print(f"  Log groups: {STANDARD_LOG_GROUP}, {ESSENTIALS_LOG_GROUP}")

        try:
            self._setup()
            self._step_1_dry_run_put_policy()
            self._step_2_create_policy()
            self._step_3_verify_policy()
            self._step_4_inspect_log_groups()
            self._step_5_dry_run_delete_policy()
            self._step_6_delete_policy()
        finally:
            self._cleanup()

        print("-" * 88)
        print("Scenario complete. Thanks for watching!")
        print("-" * 88)

    def _setup(self) -> None:
        """Creates log groups, a log stream, sample log events, and a retention policy."""
        print("\n--- Setup ---")

        # 1. Create a Standard log group.
        print(f"\nCreating Standard log group '{STANDARD_LOG_GROUP}'...")
        self.wrapper.create_log_group(STANDARD_LOG_GROUP, "STANDARD")

        # 2. Create an Essentials log group.
        print(f"Creating Essentials log group '{ESSENTIALS_LOG_GROUP}'...")
        self.wrapper.create_log_group(ESSENTIALS_LOG_GROUP, "ESSENTIALS")
        print(
            "  The Essentials log class provides lower ingestion costs for logs"
            " that do not need the full set of Standard class features."
        )

        # 3. Create a log stream and put sample log events.
        print(f"\nCreating log stream '{LOG_STREAM_NAME}' in '{STANDARD_LOG_GROUP}'...")
        self.wrapper.create_log_stream(STANDARD_LOG_GROUP, LOG_STREAM_NAME)

        print("Putting sample log events...")
        sample_messages = [
            "Sample application log event 1",
            "Sample application log event 2",
            "Sample application log event 3",
        ]
        self.wrapper.put_log_events(
            STANDARD_LOG_GROUP, LOG_STREAM_NAME, sample_messages
        )

        # 4. Set a log-group-level retention policy on the Standard log group.
        print(f"\nSetting retention policy on '{STANDARD_LOG_GROUP}' to 365 days...")
        self.wrapper.put_retention_policy(STANDARD_LOG_GROUP, 365)

        # 5. Verify the log groups were created.
        print("\nVerifying log groups...")
        log_groups = self.wrapper.describe_log_groups(
            log_group_name_prefix=LOG_GROUP_PREFIX
        )
        for lg in log_groups:
            print(
                f"  Log group: {lg['logGroupName']}, "
                f"Class: {lg.get('logGroupClass', 'STANDARD')}, "
                f"Retention: {lg.get('retentionInDays', 'Never expire')}"
            )

        q.ask("\nPress Enter to continue to Step 1...")

    def _step_1_dry_run_put_policy(self) -> None:
        """Previews account-level retention policy impact with a dry run."""
        print("\n--- Step 1: Preview Account-Level Retention Policy (Dry Run) ---")
        print(
            f"Performing a dry run of PutAccountPolicy with 90-day RETROACTIVE"
            f" retention scoped to '{LOG_GROUP_PREFIX}'..."
        )

        policy_document = json.dumps(
            {"retentionInDays": 90, "enforcementMode": "RETROACTIVE"}
        )
        response = self.wrapper.put_account_policy(
            policy_name=POLICY_NAME,
            policy_document=policy_document,
            policy_type="RETENTION_POLICY",
            selection_criteria=f'LogGroupNamePrefix="{LOG_GROUP_PREFIX}"',
            dry_run=True,
        )

        dry_run_result = response.get("dryRunResult", dict())
        self._print_dry_run_result(dry_run_result)

        q.ask("\nPress Enter to continue to Step 2...")

    def _step_2_create_policy(self) -> None:
        """Creates the account-level retention policy."""
        print("\n--- Step 2: Create the Account-Level Retention Policy ---")
        print(f"Creating policy '{POLICY_NAME}' with 90-day RETROACTIVE retention...")

        policy_document = json.dumps(
            {"retentionInDays": 90, "enforcementMode": "RETROACTIVE"}
        )
        response = self.wrapper.put_account_policy(
            policy_name=POLICY_NAME,
            policy_document=policy_document,
            policy_type="RETENTION_POLICY",
            selection_criteria=f'LogGroupNamePrefix="{LOG_GROUP_PREFIX}"',
            dry_run=False,
        )

        policy = response.get("accountPolicy", dict())
        print(f"  Policy Name: {policy.get('policyName')}")
        print(f"  Policy Type: {policy.get('policyType')}")
        print(f"  Policy Document: {policy.get('policyDocument')}")
        print(f"  Selection Criteria: {policy.get('selectionCriteria')}")
        self.policy_created = True

        print(
            "\nAn account-level policy can take up to 24 hours to apply to log groups,"
            " so retention does not change during this scenario. Use the dry run to"
            " preview the impact of a policy."
        )
        print(
            "Warning: a policy that is shorter than a log group's own retention"
            " deletes the older log events. The log groups in this scenario are"
            " empty, so no data is lost."
        )

        q.ask("\nPress Enter to continue to Step 3...")

    def _step_3_verify_policy(self) -> None:
        """Verifies the account-level retention policy was created."""
        print("\n--- Step 3: Verify the Account-Level Retention Policy ---")
        print("Describing account retention policies...")

        policies = self.wrapper.describe_account_policies(
            policy_type="RETENTION_POLICY",
            policy_name=POLICY_NAME,
        )

        if policies:
            for policy in policies:
                print(f"  Policy Name: {policy.get('policyName')}")
                print(f"  Policy Document: {policy.get('policyDocument')}")
                print(f"  Selection Criteria: {policy.get('selectionCriteria')}")
        else:
            print("  No retention policies found.")

        q.ask("\nPress Enter to continue to Step 4...")

    def _step_4_inspect_log_groups(self) -> None:
        """Inspects the retention reported for each log group."""
        print("\n--- Step 4: Inspect Log Group Retention Details ---")
        print("Describing log groups...")

        log_groups = self.wrapper.describe_log_groups(
            log_group_name_prefix=LOG_GROUP_PREFIX
        )

        print(
            f"\n{'Log Group Name':<40} {'Class':<20} {'Retention (days)':<18}"
            f" {'Retention Policy':<30}"
        )
        print("-" * 110)
        for lg in log_groups:
            name = lg.get("logGroupName", "N/A")
            lg_class = lg.get("logGroupClass", "STANDARD")
            retention = lg.get("retentionInDays", "Never expire")
            policy_name = lg.get("retentionPolicyName", "-")
            print(f"  {name:<38} {lg_class:<20} {retention:<18} {policy_name:<30}")

        print(
            "\nThe Retention Policy column shows the account-level policy that applies"
            " to a log group. It stays empty until the policy takes effect, which can"
            " take up to 24 hours."
        )

        q.ask("\nPress Enter to continue to Step 5...")

    def _step_5_dry_run_delete_policy(self) -> None:
        """Previews the impact of deleting the retention policy with a dry run."""
        print(
            "\n--- Step 5: Preview Deletion of Account-Level Retention Policy"
            " (Dry Run) ---"
        )
        print(f"Performing a dry run of DeleteAccountPolicy for '{POLICY_NAME}'...")

        response = self.wrapper.delete_account_policy(
            policy_name=POLICY_NAME,
            policy_type="RETENTION_POLICY",
            dry_run=True,
        )

        dry_run_result = response.get("dryRunResult", dict())
        self._print_dry_run_result(dry_run_result)

        q.ask("\nPress Enter to continue to Step 6...")

    def _step_6_delete_policy(self) -> None:
        """Deletes the account-level retention policy."""
        print("\n--- Step 6: Delete the Account-Level Retention Policy ---")
        print(f"Deleting account policy '{POLICY_NAME}'...")

        self.wrapper.delete_account_policy(
            policy_name=POLICY_NAME,
            policy_type="RETENTION_POLICY",
            dry_run=False,
        )
        self.policy_created = False
        print(
            "  The policy was deleted before it took effect, so it did not change"
            " the retention of any log group."
        )

        # Confirm the policy was deleted.
        print("Verifying the policy was deleted...")
        try:
            policies = self.wrapper.describe_account_policies(
                policy_type="RETENTION_POLICY",
                policy_name=POLICY_NAME,
            )
            if not policies:
                print("  Confirmed: Policy has been deleted.")
            else:
                print(f"  Warning: {len(policies)} policy(ies) still found.")
        except ClientError as error:
            if error.response["Error"]["Code"] == "ResourceNotFoundException":
                print("  Confirmed: Policy has been deleted.")
            else:
                raise

    def _cleanup(self) -> None:
        """Removes all resources created during the scenario."""
        print("\n--- Cleanup ---")

        # Delete the account policy if the scenario stopped before removing it.
        if self.policy_created:
            try:
                self.wrapper.delete_account_policy(
                    policy_name=POLICY_NAME,
                    policy_type="RETENTION_POLICY",
                )
                self.policy_created = False
            except ClientError as error:
                if error.response["Error"]["Code"] != "ResourceNotFoundException":
                    # Log and continue so the log groups are still deleted.
                    logger.warning("Could not delete account policy: %s", error)

        # Delete both log groups.
        for lg_name in [STANDARD_LOG_GROUP, ESSENTIALS_LOG_GROUP]:
            print(f"Deleting log group '{lg_name}'...")
            try:
                self.wrapper.delete_log_group(lg_name)
            except ClientError as error:
                # Log and continue so every log group gets a delete attempt.
                logger.warning("Could not delete log group '%s': %s", lg_name, error)

        # Verify cleanup.
        try:
            log_groups = self.wrapper.describe_log_groups(
                log_group_name_prefix=LOG_GROUP_PREFIX
            )
        except ClientError as error:
            logger.warning("Could not verify cleanup: %s", error)
            return
        remaining = [
            lg["logGroupName"]
            for lg in log_groups
            if lg["logGroupName"] in [STANDARD_LOG_GROUP, ESSENTIALS_LOG_GROUP]
        ]
        if not remaining:
            print("  All demo log groups have been cleaned up.")
        else:
            print(f"  Warning: These log groups still exist: {remaining}")

    @staticmethod
    def _print_dry_run_result(result: dict) -> None:
        """Prints the dry run result in a human-readable format."""
        print(f"  Total matched log groups: {result.get('totalMatchedLogGroups', 0)}")
        print(
            f"  Increased retention count: "
            f"{result.get('increasedRetentionLogGroupCount', 0)}"
        )
        print(
            f"  Decreased retention count: "
            f"{result.get('decreasedRetentionLogGroupCount', 0)}"
        )
        print(
            f"  Unchanged retention count: "
            f"{result.get('unchangedRetentionLogGroupCount', 0)}"
        )
        print(f"  Failed analysis count: {result.get('failedAnalysisCount', 0)}")

        top_impacted = result.get("topLogGroupsImpacted", list())
        if top_impacted:
            print("\n  Top log groups impacted:")
            for lg_impact in top_impacted:
                print(
                    f"    - {lg_impact.get('logGroupName')}: "
                    f"current={lg_impact.get('currentRetention')}, "
                    f"proposed={lg_impact.get('proposedRetention')}, "
                    f"stored_bytes={lg_impact.get('storedBytes', 0)}"
                )
```
Create a class that wraps CloudWatch Logs operations.

```python
class CloudWatchLogsWrapper:
    """Encapsulates Amazon CloudWatch Logs operations."""

    def __init__(self, client: BaseClient) -> None:
        """
        Initializes the CloudWatchLogsWrapper with a CloudWatch Logs client.

        :param client: A Boto3 CloudWatch Logs client.
        """
        self.client = client

    @classmethod
    def from_client(cls) -> "CloudWatchLogsWrapper":
        """
        Creates a CloudWatchLogsWrapper with a default CloudWatch Logs client.

        :return: An instance of CloudWatchLogsWrapper.
        """
        client = boto3.client("logs")
        return cls(client)
```
+ For API details, see the following topics in *AWS SDK for Python (Boto3) API Reference*.
  + [CreateLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/CreateLogGroup)
  + [CreateLogStream](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/CreateLogStream)
  + [DeleteAccountPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteAccountPolicy)
  + [DeleteLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteLogGroup)
  + [DescribeAccountPolicies](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeAccountPolicies)
  + [DescribeLogGroups](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeLogGroups)
  + [PutAccountPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutAccountPolicy)
  + [PutLogEvents](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutLogEvents)
  + [PutRetentionPolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutRetentionPolicy)

### Learn syslog ingestion basics
<a name="cloudwatch-logs_Scenario_SyslogIngestion_python_3_topic"></a>

The following code example shows how to:
+ Deploy a CloudFormation stack that provisions a syslog VPC endpoint.
+ Create a log group and add a resource policy for the syslog service.
+ Create a syslog configuration with PutSyslogConfiguration.
+ List syslog configurations with and without filters.
+ Clean up by deleting the syslog configuration, log group, and stack.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/syslog_ingestion#code-examples).
Run an interactive scenario at a command prompt.

```python
class SyslogIngestionScenario:
    """Interactive scenario demonstrating CloudWatch Logs syslog ingestion."""

    STACK_NAME = "syslog-demo-stack"

    def __init__(
        self,
        cloudwatch_logs_wrapper: CloudWatchLogsWrapper,
        cf_client: boto3.client,
    ) -> None:
        """
        :param cloudwatch_logs_wrapper: A CloudWatchLogsWrapper instance.
        :param cf_client: A Boto3 CloudFormation client.
        """
        self.wrapper = cloudwatch_logs_wrapper
        self.cf_client = cf_client
        self.vpc_endpoint_id: Optional[str] = None
        self.log_group_name: Optional[str] = None
        self.log_group_arn: Optional[str] = None
        self.stack_deployed = False

    # ------------------------------------------------------------------
    # Setup phase
    # ------------------------------------------------------------------
    def deploy_cfn_stack(self) -> str:
        """
        Deploys the CloudFormation stack that provisions the VPC endpoint
        prerequisite. Waits for CREATE_COMPLETE and returns the VpcEndpointId
        output.

        :return: The VPC endpoint ID.
        """
        print("\n" + "=" * 68)
        print("Step 1: Deploy the CloudFormation prerequisite stack")
        print("=" * 68)
        print(
            f"\nDeploying stack '{self.STACK_NAME}' to create a VPC, subnet, "
            "security group, and syslog VPC endpoint.\n"
            "This can take several minutes..."
        )

        try:
            self.cf_client.create_stack(
                StackName=self.STACK_NAME,
                TemplateBody=_load_cfn_template(),
                Capabilities=["CAPABILITY_IAM"],
            )
            # Only this run's own stack should be torn down in cleanup. Mark it
            # as soon as creation is initiated so a stack that fails partway
            # (e.g. ROLLBACK) is still cleaned up.
            self.stack_deployed = True
        except ClientError as error:
            if error.response["Error"]["Code"] == "AlreadyExistsException":
                # The stack pre-existed this run. Reuse it but do NOT mark it
                # for cleanup — deleting a stack we did not create could destroy
                # infrastructure the user set up themselves.
                print(
                    f"Stack '{self.STACK_NAME}' already exists. Reusing it; it "
                    "will not be deleted during cleanup."
                )
            else:
                raise

        waiter = self.cf_client.get_waiter("stack_create_complete")
        try:
            waiter.wait(
                StackName=self.STACK_NAME,
                WaiterConfig={"Delay": 30, "MaxAttempts": 40},
            )
        except WaiterError:
            # The waiter fails both when the stack genuinely failed
            # (CREATE_FAILED, ROLLBACK_COMPLETE, ...) and, harmlessly, when the
            # stack already existed in a completed state before this run.
            # Inspect the actual status so a real failure surfaces clearly
            # instead of as a confusing "missing outputs" error later.
            status = self.cf_client.describe_stacks(StackName=self.STACK_NAME)[
                "Stacks"
            ][0]["StackStatus"]
            if status not in ("CREATE_COMPLETE", "UPDATE_COMPLETE"):
                raise RuntimeError(
                    f"CloudFormation stack '{self.STACK_NAME}' did not reach a "
                    f"successful state (status: {status}). Check the stack events "
                    "in the CloudFormation console for the failure reason."
                )

        response = self.cf_client.describe_stacks(StackName=self.STACK_NAME)
        outputs = response["Stacks"][0].get("Outputs", list())
        vpc_endpoint_id = None
        for output in outputs:
            if output["OutputKey"] == "VpcEndpointId":
                vpc_endpoint_id = output["OutputValue"]
                break

        if vpc_endpoint_id is None:
            raise RuntimeError(
                "VpcEndpointId not found in stack outputs. "
                "Check the CloudFormation stack for errors."
            )

        self.vpc_endpoint_id = vpc_endpoint_id
        print(f"\nStack deployed. VPC Endpoint ID: {vpc_endpoint_id}")
        return vpc_endpoint_id

    def create_and_verify_log_group(self) -> None:
        """
        Prompts the user for a log group name, creates it, and verifies it
        with DescribeLogGroups.
        """
        print("\n" + "=" * 68)
        print("Step 2: Create and verify a log group")
        print("=" * 68)

        name_pattern = re.compile(r"^[a-zA-Z0-9_\-/.#]{1,512}$")

        while True:
            log_group_name = q.ask(
                "\nEnter a name for the syslog log group (e.g. /syslog/demo): "
            )
            if name_pattern.match(log_group_name):
                break
            print("Invalid name. Use 1-512 characters: a-z, A-Z, 0-9, " "_, -, /, ., #")

        self.log_group_name = log_group_name
        self.wrapper.create_log_group(log_group_name)

        log_groups = self.wrapper.describe_log_groups(
            log_group_name_prefix=log_group_name
        )
        for lg in log_groups:
            if lg.get("logGroupName") == log_group_name:
                creation_ms = lg.get("creationTime", 0)
                creation_dt = datetime.fromtimestamp(
                    creation_ms / 1000, tz=timezone.utc
                )
                self.log_group_arn = lg.get("logGroupArn", "")
                print(f"\nLog group verified:")
                print(f"  Name:    {lg['logGroupName']}")
                print(f"  ARN:     {lg.get('arn', 'N/A')}")
                print(f"  Created: {creation_dt.strftime('%Y-%m-%d %H:%M:%S UTC')}")
                return

        print(f"\nWARNING: Log group '{log_group_name}' not found in describe results.")

    def add_resource_policy(self) -> None:
        """
        Adds a resource policy to the log group so the syslog service can
        write to it.
        """
        print("\n" + "=" * 68)
        print("Step 3: Add a resource policy for syslog ingestion")
        print("=" * 68)

        if self.log_group_arn is None or self.vpc_endpoint_id is None:
            print(
                "WARNING: Cannot add resource policy - missing log group ARN or VPC endpoint."
            )
            return

        self.wrapper.put_resource_policy(
            log_group_arn=self.log_group_arn,
            vpc_endpoint_id=self.vpc_endpoint_id,
        )
        print(
            "\nResource policy created. The "
            "syslog.logs.amazonaws.com service principal can now call "
            "logs:PutLogEvents and logs:CreateLogStream on the log group."
        )

    # ------------------------------------------------------------------
    # Create syslog configuration phase
    # ------------------------------------------------------------------
    def create_syslog_configuration(self) -> None:
        """
        Creates a syslog configuration that associates the VPC endpoint with
        the log group.
        """
        print("\n" + "=" * 68)
        print("Step 4: Create the syslog configuration")
        print("=" * 68)

        print(
            "\nAssociating the VPC endpoint with the log group so that syslog "
            "messages arriving at the endpoint are stored in the log group."
        )
        print(
            "CloudWatch Logs parses common syslog formats (RFC 5424, "
            "RFC 3164, Cisco FTD/ASA) and extracts fields such as "
            "facility, severity, hostname, and appName.\n"
        )

        self.wrapper.put_syslog_configuration(
            log_group_identifier=self.log_group_name,
            vpc_endpoint_id=self.vpc_endpoint_id,
        )

        print(
            f"\nSyslog ingestion is now enabled for log group "
            f"'{self.log_group_name}' through VPC endpoint "
            f"'{self.vpc_endpoint_id}'."
        )
        print("\nSupported transport options:")
        print("  - TCP with TLS on port 6514 (recommended)")
        print("  - Plaintext TCP on port 1514")
        print("  - UDP on port 514")

    # ------------------------------------------------------------------
    # List syslog configurations phase
    # ------------------------------------------------------------------
    def _display_configurations(self, configs: list) -> None:
        """Helper to display a list of syslog configurations."""
        if not configs:
            print("  (no configurations found)")
            return
        for cfg in configs:
            created_ms = cfg.get("createdAt", 0)
            created_dt = datetime.fromtimestamp(created_ms / 1000, tz=timezone.utc)
            print(f"  Log Group ARN:    {cfg.get('logGroupArn', 'N/A')}")
            print(f"  VPC Endpoint ID:  {cfg.get('vpcEndpointId', 'N/A')}")
            print(f"  Source Type:      {cfg.get('sourceType', 'N/A')}")
            print(f"  Created At:       {created_dt.strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print()

    def list_all_configurations(self) -> None:
        """Lists all syslog configurations in the account (no filter)."""
        print("\n" + "=" * 68)
        print("Step 5a: List all syslog configurations (no filter)")
        print("=" * 68)

        configs = self.wrapper.list_syslog_configurations()
        print(f"\nAll syslog configurations ({len(configs)} found):\n")
        self._display_configurations(configs)

    def list_configurations_by_log_group(self) -> None:
        """Lists syslog configurations filtered by the scenario's log group."""
        print("\n" + "=" * 68)
        print("Step 5b: List configurations filtered by log group")
        print("=" * 68)

        configs = self.wrapper.list_syslog_configurations(
            log_group_identifier=self.log_group_name,
        )
        print(
            f"\nConfigurations for log group '{self.log_group_name}' "
            f"({len(configs)} found):\n"
        )
        self._display_configurations(configs)

    def list_configurations_by_vpc_endpoint(self) -> None:
        """Lists syslog configurations filtered by VPC endpoint."""
        print("\n" + "=" * 68)
        print("Step 5c: List configurations filtered by VPC endpoint")
        print("=" * 68)

        configs = self.wrapper.list_syslog_configurations(
            vpc_endpoint_id=self.vpc_endpoint_id,
        )
        print(
            f"\nConfigurations for VPC endpoint '{self.vpc_endpoint_id}' "
            f"({len(configs)} found):\n"
        )
        self._display_configurations(configs)

    # ------------------------------------------------------------------
    # Cleanup phase
    # ------------------------------------------------------------------
    def cleanup(self, prompt: bool = True) -> None:
        """
        Cleans up the resources created during the scenario. Tolerates
        resources that were never created or are already gone, so it is safe to
        call after a partial failure.

        :param prompt: When True (the normal end-of-scenario path), ask the user
            to confirm before deleting. When False (best-effort cleanup after an
            error), skip the prompt and delete whatever was created.
        """
        print("\n" + "=" * 68)
        print("Cleanup")
        print("=" * 68)

        if prompt:
            do_cleanup = q.ask(
                "\nDo you want to delete all resources created during this "
                "scenario? (y/n) ",
                q.is_yesno,
            )
            # q.is_yesno converts the answer to a bool (True when the user
            # answered 'y'); check it directly rather than calling string methods.
            if not do_cleanup:
                print("Skipping cleanup. Resources remain in your account.")
                return
        else:
            print(
                "\nAn error occurred; attempting best-effort cleanup of any "
                "resources that were created..."
            )

        # Delete syslog configuration
        if self.log_group_name and self.vpc_endpoint_id:
            print(
                f"\nDeleting syslog configuration for log group "
                f"'{self.log_group_name}'..."
            )
            self.wrapper.delete_syslog_configuration(
                log_group_identifier=self.log_group_name,
                vpc_endpoint_id=self.vpc_endpoint_id,
            )
            print(
                "  After deletion, syslog data is no longer ingested through "
                "the VPC endpoint into this log group."
            )

            # Verify deletion
            configs = self.wrapper.list_syslog_configurations(
                log_group_identifier=self.log_group_name,
            )
            if not configs:
                print("  Verified: configuration has been removed.")
            else:
                print(
                    f"  WARNING: Still found {len(configs)} configuration(s). "
                    "They may take a moment to be fully removed."
                )

        # Delete log group
        if self.log_group_name:
            print(f"\nDeleting log group '{self.log_group_name}'...")
            self.wrapper.delete_log_group(self.log_group_name)
            print(
                "  The log group and all archived log events have been "
                "permanently deleted."
            )

        # Delete CloudFormation stack
        if self.stack_deployed:
            print(f"\nDeleting CloudFormation stack '{self.STACK_NAME}'...")
            try:
                self.cf_client.delete_stack(StackName=self.STACK_NAME)
                waiter = self.cf_client.get_waiter("stack_delete_complete")
                waiter.wait(
                    StackName=self.STACK_NAME,
                    WaiterConfig={"Delay": 30, "MaxAttempts": 40},
                )
                print("  Stack deleted successfully.")
            except (ClientError, WaiterError) as error:
                logger.warning("Stack deletion issue: %s", error)
                print(
                    f"  WARNING: Stack deletion may still be in progress. "
                    f"Check the CloudFormation console."
                )

    # ------------------------------------------------------------------
    # Run the full scenario
    # ------------------------------------------------------------------
    def run_scenario(self) -> None:
        """Runs all phases of the syslog ingestion scenario."""
        print("\n" + "=" * 68)
        print("CloudWatch Logs Syslog Ingestion Scenario")
        print("=" * 68)
        print(
            "\nThis scenario demonstrates CloudWatch Logs managed syslog "
            "ingestion, which lets you route syslog data from firewalls, "
            "routers, switches, and Linux servers directly into CloudWatch "
            "Logs through a VPC endpoint - without running a separate "
            "collection tier.\n"
        )

        succeeded = False
        try:
            # Setup
            self.deploy_cfn_stack()
            self.create_and_verify_log_group()
            self.add_resource_policy()

            # Create syslog configuration
            self.create_syslog_configuration()

            q.ask("\nPress Enter to continue to listing configurations...")

            # List syslog configurations
            self.list_all_configurations()
            self.list_configurations_by_log_group()
            self.list_configurations_by_vpc_endpoint()
            succeeded = True

            # On success, prompt before cleaning up.
            self.cleanup(prompt=True)
        finally:
            # On failure, run best-effort cleanup without prompting so that
            # partially-created resources are not left behind.
            if not succeeded:
                self.cleanup(prompt=False)

        print("\n" + "=" * 68)
        print("Scenario complete!")
        print("=" * 68)
        print(
            "\nYou have successfully demonstrated CloudWatch Logs managed "
            "syslog ingestion:\n"
            "  - Deployed a CloudFormation stack with a syslog VPC endpoint.\n"
            "  - Created a log group and authorized the syslog service.\n"
            "  - Associated a syslog configuration with PutSyslogConfiguration.\n"
            "  - Listed configurations with and without filters.\n"
            "  - Cleaned up all resources.\n"
        )
```
Create a class that wraps CloudWatch Logs operations.

```python
class CloudWatchLogsWrapper:
    """Encapsulates Amazon CloudWatch Logs actions."""

    def __init__(self, logs_client: boto3.client) -> None:
        """
        Initializes the CloudWatchLogsWrapper with a CloudWatch Logs client.

        :param logs_client: A Boto3 CloudWatch Logs client.
        """
        self.logs_client = logs_client

    @classmethod
    def from_client(cls) -> "CloudWatchLogsWrapper":
        """
        Creates a CloudWatchLogsWrapper instance with a default CloudWatch Logs client.

        :return: An instance of CloudWatchLogsWrapper.
        """
        logs_client = boto3.client("logs")
        return cls(logs_client)
```
+ For API details, see the following topics in *AWS SDK for Python (Boto3) API Reference*.
  + [CreateLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/CreateLogGroup)
  + [DeleteLogGroup](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteLogGroup)
  + [DeleteSyslogConfiguration](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DeleteSyslogConfiguration)
  + [DescribeLogGroups](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/DescribeLogGroups)
  + [ListSyslogConfigurations](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/ListSyslogConfigurations)
  + [PutResourcePolicy](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutResourcePolicy)
  + [PutSyslogConfiguration](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/PutSyslogConfiguration)

### Run a large query
<a name="cloudwatch-logs_Scenario_BigQuery_python_3_topic"></a>

The following code example shows how to use CloudWatch Logs to query more than 10,000 records.

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/cloudwatch-logs/scenarios/large-query#code-examples).
This file invokes an example module for managing CloudWatch queries exceeding 10,000 results.

```python
import logging
import os
import sys

import boto3
from botocore.config import Config

from cloudwatch_query import CloudWatchQuery
from date_utilities import DateUtilities

# Configure logging at the module level.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
)

DEFAULT_QUERY_LOG_GROUP = "/workflows/cloudwatch-logs/large-query"

class CloudWatchLogsQueryRunner:
    def __init__(self):
        """
        Initializes the CloudWatchLogsQueryRunner class by setting up date utilities
        and creating a CloudWatch Logs client with retry configuration.
        """
        self.date_utilities = DateUtilities()
        self.cloudwatch_logs_client = self.create_cloudwatch_logs_client()

    def create_cloudwatch_logs_client(self):
        """
        Creates and returns a CloudWatch Logs client with a specified retry configuration.

        :return: A CloudWatch Logs client instance.
        :rtype: boto3.client
        """
        try:
            return boto3.client("logs", config=Config(retries={"max_attempts": 10}))
        except Exception as e:
            logging.error(f"Failed to create CloudWatch Logs client: {e}")
            sys.exit(1)

    def fetch_environment_variables(self):
        """
        Fetches and validates required environment variables for query start and end dates.
        Fetches the environment variable for log group, returning the default value if it
        does not exist.

        :return: Tuple of query start date and end date as integers and the log group.
        :rtype: tuple
        :raises SystemExit: If required environment variables are missing or invalid.
        """
        try:
            query_start_date = int(os.environ["QUERY_START_DATE"])
            query_end_date = int(os.environ["QUERY_END_DATE"])
        except KeyError:
            logging.error(
                "Both QUERY_START_DATE and QUERY_END_DATE environment variables are required."
            )
            sys.exit(1)
        except ValueError as e:
            logging.error(f"Error parsing date environment variables: {e}")
            sys.exit(1)

        try:
            log_group = os.environ["QUERY_LOG_GROUP"]
        except KeyError:
            logging.warning("No QUERY_LOG_GROUP environment variable, using default value")
            log_group = DEFAULT_QUERY_LOG_GROUP

        return query_start_date, query_end_date, log_group

    def convert_dates_to_iso8601(self, start_date, end_date):
        """
        Converts UNIX timestamp dates to ISO 8601 format using DateUtilities.

        :param start_date: The start date in UNIX timestamp.
        :type start_date: int
        :param end_date: The end date in UNIX timestamp.
        :type end_date: int
        :return: Start and end dates in ISO 8601 format.
        :rtype: tuple
        """
        start_date_iso8601 = self.date_utilities.convert_unix_timestamp_to_iso8601(
            start_date
        )
        end_date_iso8601 = self.date_utilities.convert_unix_timestamp_to_iso8601(
            end_date
        )
        return start_date_iso8601, end_date_iso8601

    def execute_query(
        self,
        start_date_iso8601,
        end_date_iso8601,
        log_group="/workflows/cloudwatch-logs/large-query",
        query="fields @timestamp, @message | sort @timestamp asc"
    ):
        """
        Creates a CloudWatchQuery instance and executes the query with provided date range.

        :param start_date_iso8601: The start date in ISO 8601 format.
        :type start_date_iso8601: str
        :param end_date_iso8601: The end date in ISO 8601 format.
        :type end_date_iso8601: str
        :param log_group: Log group to search: "/workflows/cloudwatch-logs/large-query"
        :type log_group: str
        :param query: Query string to pass to the CloudWatchQuery instance
        :type query: str
        """
        cloudwatch_query = CloudWatchQuery(
            log_group=log_group,
            query_string=query
        )
        cloudwatch_query.query_logs((start_date_iso8601, end_date_iso8601))
        logging.info("Query executed successfully.")
        logging.info(
            f"Queries completed in {cloudwatch_query.query_duration} seconds. Total logs found: {len(cloudwatch_query.query_results)}"
        )

def main():
    """
    Main function to start a recursive CloudWatch logs query.
    Fetches required environment variables, converts dates, and executes the query.
    """
    logging.info("Starting a recursive CloudWatch logs query...")
    runner = CloudWatchLogsQueryRunner()
    query_start_date, query_end_date, log_group = runner.fetch_environment_variables()
    start_date_iso8601 = DateUtilities.convert_unix_timestamp_to_iso8601(
        query_start_date
    )
    end_date_iso8601 = DateUtilities.convert_unix_timestamp_to_iso8601(query_end_date)
    runner.execute_query(start_date_iso8601, end_date_iso8601, log_group=log_group)

if __name__ == "__main__":
    main()
```
This module processes CloudWatch queries exceeding 10,000 results.

```python
import logging
import time
from datetime import datetime
import threading
import boto3

from date_utilities import DateUtilities

DEFAULT_QUERY = "fields @timestamp, @message | sort @timestamp asc"
DEFAULT_LOG_GROUP = "/workflows/cloudwatch-logs/large-query"

class DateOutOfBoundsError(Exception):
    """Exception raised when the date range for a query is out of bounds."""

    pass

class CloudWatchQuery:
    """
    A class to query AWS CloudWatch logs within a specified date range.

    :vartype date_range: tuple
    :ivar limit: Maximum number of log entries to return.
    :vartype limit: int
    :log_group str: Name of the log group to query
    :query_string str: query
    """

    def __init__(self, log_group: str = DEFAULT_LOG_GROUP, query_string: str=DEFAULT_QUERY) -> None:
        self.lock = threading.Lock()
        self.log_group = log_group
        self.query_string = query_string
        self.query_results = []
        self.query_duration = None
        self.datetime_format = "%Y-%m-%d %H:%M:%S.%f"
        self.date_utilities = DateUtilities()
        self.limit = 10000

    def query_logs(self, date_range):
        """
        Executes a CloudWatch logs query for a specified date range and calculates the execution time of the query.

        :return: A batch of logs retrieved from the CloudWatch logs query.
        :rtype: list
        """
        start_time = datetime.now()

        start_date, end_date = self.date_utilities.normalize_date_range_format(
            date_range, from_format="unix_timestamp", to_format="datetime"
        )

        logging.info(
            f"Original query:"
            f"\n       START:     {start_date}"
            f"\n       END:       {end_date}"
            f"\n       LOG GROUP: {self.log_group}"
        )
        self.recursive_query((start_date, end_date))
        end_time = datetime.now()
        self.query_duration = (end_time - start_time).total_seconds()

    def recursive_query(self, date_range):
        """
        Processes logs within a given date range, fetching batches of logs recursively if necessary.

        :param date_range: The date range to fetch logs for, specified as a tuple (start_timestamp, end_timestamp).
        :type date_range: tuple
        :return: None if the recursive fetching is continued or stops when the final batch of logs is processed.
                 Although it doesn't explicitly return the query results, this method accumulates all fetched logs
                 in the `self.query_results` attribute.
        :rtype: None
        """
        batch_of_logs = self.perform_query(date_range)
        # Add the batch to the accumulated logs
        with self.lock:
            self.query_results.extend(batch_of_logs)
        if len(batch_of_logs) == self.limit:
            logging.info(f"Fetched {self.limit}, checking for more...")
            most_recent_log = self.find_most_recent_log(batch_of_logs)
            most_recent_log_timestamp = next(
                item["value"]
                for item in most_recent_log
                if item["field"] == "@timestamp"
            )
            new_range = (most_recent_log_timestamp, date_range[1])
            midpoint = self.date_utilities.find_middle_time(new_range)

            first_half_thread = threading.Thread(
                target=self.recursive_query,
                args=((most_recent_log_timestamp, midpoint),),
            )
            second_half_thread = threading.Thread(
                target=self.recursive_query, args=((midpoint, date_range[1]),)
            )

            first_half_thread.start()
            second_half_thread.start()

            first_half_thread.join()
            second_half_thread.join()

    def find_most_recent_log(self, logs):
        """
        Search a list of log items and return most recent log entry.
        :param logs: A list of logs to analyze.
        :return: log
        :type :return List containing log item details
        """
        most_recent_log = None
        most_recent_date = "1970-01-01 00:00:00.000"

        for log in logs:
            for item in log:
                if item["field"] == "@timestamp":
                    logging.debug(f"Compared: {item['value']} to {most_recent_date}")
                    if (
                        self.date_utilities.compare_dates(
                            item["value"], most_recent_date
                        )
                        == item["value"]
                    ):
                        logging.debug(f"New most recent: {item['value']}")
                        most_recent_date = item["value"]
                        most_recent_log = log
        logging.info(f"Most recent log date of batch: {most_recent_date}")
        return most_recent_log

    def perform_query(self, date_range):
        """
        Performs the actual CloudWatch log query.

        :param date_range: A tuple representing the start and end datetime for the query.
        :type date_range: tuple
        :return: A list containing the query results.
        :rtype: list
        """
        client = boto3.client("logs")
        try:
            try:
                start_time = round(
                    self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[0])
                )
                end_time = round(
                    self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[1])
                )
                response = client.start_query(
                    logGroupName=self.log_group,
                    startTime=start_time,
                    endTime=end_time,
                    queryString=self.query_string,
                    limit=self.limit,
                )
                query_id = response["queryId"]
            except client.exceptions.ResourceNotFoundException as e:
                raise DateOutOfBoundsError(f"Resource not found: {e}")
            while True:
                time.sleep(1)
                results = client.get_query_results(queryId=query_id)
                if results["status"] in [
                    "Complete",
                    "Failed",
                    "Cancelled",
                    "Timeout",
                    "Unknown",
                ]:
                    return results.get("results", [])
        except DateOutOfBoundsError:
            return []

    def _initiate_query(self, client, date_range, max_logs):
        """
        Initiates the CloudWatch logs query.

        :param date_range: A tuple representing the start and end datetime for the query.
        :type date_range: tuple
        :param max_logs: The maximum number of logs to retrieve.
        :type max_logs: int
        :return: The query ID as a string.
        :rtype: str
        """
        try:
            start_time = round(
                self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[0])
            )
            end_time = round(
                self.date_utilities.convert_iso8601_to_unix_timestamp(date_range[1])
            )
            response = client.start_query(
                logGroupName=self.log_group,
                startTime=start_time,
                endTime=end_time,
                queryString=self.query_string,
                limit=max_logs,
            )
            return response["queryId"]
        except client.exceptions.ResourceNotFoundException as e:
            raise DateOutOfBoundsError(f"Resource not found: {e}")

    def _wait_for_query_results(self, client, query_id):
        """
        Waits for the query to complete and retrieves the results.

        :param query_id: The ID of the initiated query.
        :type query_id: str
        :return: A list containing the results of the query.
        :rtype: list
        """
        while True:
            time.sleep(1)
            results = client.get_query_results(queryId=query_id)
            if results["status"] in [
                "Complete",
                "Failed",
                "Cancelled",
                "Timeout",
                "Unknown",
            ]:
                return results.get("results", [])
```
+ For API details, see the following topics in *AWS SDK for Python (Boto3) API Reference*.
  + [GetQueryResults](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/GetQueryResults)
  + [StartQuery](https://docs.aws.amazon.com/goto/boto3/logs-2014-03-28/StartQuery)

### Use scheduled events to invoke a Lambda function
<a name="cross_LambdaScheduledEvents_python_3_topic"></a>

The following code example shows how to create an AWS Lambda function invoked by an Amazon EventBridge scheduled event.

**SDK for Python (Boto3)**
 This example shows how to register an AWS Lambda function as the target of a scheduled Amazon EventBridge event. The Lambda handler writes a friendly message and the full event data to Amazon CloudWatch Logs for later retrieval.
+ Deploys a Lambda function.
+ Creates an EventBridge scheduled event and makes the Lambda function the target.
+ Grants permission to let EventBridge invoke the Lambda function.
+ Prints the latest data from CloudWatch Logs to show the result of the scheduled invocations.
+ Cleans up all resources created during the demo.
 This example is best viewed on GitHub. For complete source code and instructions on how to set up and run, see the full example on [GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/lambda#readme).

**Services used in this example**
+ CloudWatch Logs
+ DynamoDB
+ EventBridge
+ Lambda
+ Amazon SNS
