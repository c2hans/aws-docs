---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-logs-accountpolicy.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Logs::AccountPolicy

Creates or updates an account-level data protection policy, subscription filter policy, or retention policy that applies to all log groups or a subset of log groups in the account.

 **Data protection policy**

A data protection policy can help safeguard sensitive data that's ingested by your log groups by auditing and masking the sensitive log data. Each account can have only one account-level data protection policy.

**Important**
Sensitive data is detected and masked when it is ingested into a log group. When you set a data protection policy, log events ingested into the log groups before that time are not masked.

If you create a data protection policy for your whole account, it applies to both existing log groups and all log groups that are created later in this account. The account policy is applied to existing log groups with eventual consistency. It might take up to 5 minutes before sensitive data in existing log groups begins to be masked.

By default, when a user views a log event that includes masked data, the sensitive data is replaced by asterisks. A user who has the `logs:Unmask` permission can use a [GetLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetLogEvents.html) or [FilterLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_FilterLogEvents.html) operation with the `unmask` parameter set to `true` to view the unmasked log events. Users with the `logs:Unmask` can also view unmasked data in the CloudWatch Logs console by running a CloudWatch Logs Insights query with the `unmask` query command.

For more information, including a list of types of data that can be audited and masked, see [Protect sensitive log data with masking](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html).

To create an account-level policy, you must be signed on with the `logs:PutDataProtectionPolicy` and `logs:PutAccountPolicy` permissions.

An account-level policy applies to all log groups in the account. You can also create a data protection policy that applies to just one log group. If a log group has its own data protection policy and the account also has an account-level data protection policy, then the two policies are cumulative. Any sensitive term specified in either policy is masked.

 **Subscription filter policy**

A subscription filter policy sets up a real-time feed of log events from CloudWatch Logs to other AWS services. Account-level subscription filter policies apply to both existing log groups and log groups that are created later in this account. Supported destinations are Kinesis Data Streams, Firehose, and Lambda. When log events are sent to the receiving service, they are Base64 encoded and compressed with the GZIP format.

The following destinations are supported for subscription filters:
+ An Kinesis Data Streams data stream in the same account as the subscription policy, for same-account delivery.
+ An Firehose data stream in the same account as the subscription policy, for same-account delivery.
+ A Lambda function in the same account as the subscription policy, for same-account delivery.
+ A logical destination in a different account created with [PutDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestination.html), for cross-account delivery. Kinesis Data Streams and Firehose are supported as logical destinations.

Each account can have one account-level subscription filter policy. If you are updating an existing filter, you must specify the correct name in `PolicyName`. To perform a `PutAccountPolicy` subscription filter operation for any destination except a Lambda function, you must also have the `iam:PassRole` permission.

 **Field index policy**

You can use field index policies to create indexes on fields found in log events in the log group. Creating field indexes lowers the scan volume for CloudWatch Logs Insights queries that reference those fields, because these queries attempt to skip the processing of log events that are known to not match the indexed field. Good fields to index are fields that you often need to query for. Common examples of indexes include request ID, session ID, user IDs, or instance IDs. For more information, see [Create field indexes to improve query performance and reduce costs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing.html)

For example, suppose you have created a field index for `requestId`. Then, any CloudWatch Logs Insights query on that log group that includes `requestId = value` or `requestId IN [value, value, ...]` will attempt to process only the log events where the indexed field matches the specified value.

Matches of log events to the names of indexed fields are case-sensitive. For example, an indexed field of `RequestId` won't match a log event containing `requestId`.

You can have one account-level field index policy that applies to all log groups in the account. Or you can create as many as 20 account-level field index policies that are each scoped to a subset of log groups with the `SelectionCriteria` parameter. If you have multiple account-level index policies with selection criteria, no two of them can use the same or overlapping log group name prefixes. For example, if you have one policy filtered to log groups that start with `my-log`, you can't have another field index policy filtered to `my-logpprod` or `my-logging`.

 **Transformer policy**

A *log transformer policy* transforms ingested log events into a different format, making them easier for you to process and analyze. You can also transform logs from different sources into standardized formats that contain relevant, source-specific information. After you have created a transformer, CloudWatch Logs performs this transformation at the time of log ingestion. You can then refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights or creating metric filters or subscription filters.

You can also use a transformer to copy metadata from metadata keys into the log events themselves. This metadata can include log group name, log stream name, account ID and Region.

A transformer for a log group is a series of processors, where each processor applies one type of transformation to the log events ingested into this log group. For more information about the available processors to use in a transformer, see [ Processors that you can use](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html#CloudWatch-Logs-Transformation-Processors).

Having log events in standardized format enables visibility across your applications for your log analysis, reporting, and alarming needs. CloudWatch Logs provides transformation for common log types with out-of-the-box transformation templates for major AWS log sources such as VPC flow logs, Lambda, and Amazon RDS. You can use pre-built transformation templates or create custom transformation policies.

You can create transformers only for the log groups in the Standard log class.

You can have one account-level transformer policy that applies to all log groups in the account. Or you can create as many as 20 account-level transformer policies that are each scoped to a subset of log groups with the `selectionCriteria` parameter. If you have multiple account-level transformer policies with selection criteria, no two of them can use the same or overlapping log group name prefixes. For example, if you have one policy filtered to log groups that start with `my-log`, you can't have another field index policy filtered to `my-logpprod` or `my-logging`.

You can also set up a transformer at the log-group level. For more information, see [AWS::Logs::Transformer](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-logs-transformer.html). If there is both a log-group level transformer created with `PutTransformer` and an account-level transformer that could apply to the same log group, the log group uses only the log-group level transformer. It ignores the account-level transformer.

 **Retention policy**

A retention policy sets the retention period for the log groups that it applies to. CloudWatch Logs deletes log events that are older than that retention period. A retention policy can apply to all log groups in the account, or to the log groups with names that start with a prefix that you specify in `SelectionCriteria`.

**Important**
An account-level retention policy replaces the retention period set on a log group, including when the log group's own retention period is longer. For example, if a log group is set to retain log events for 10 years and you create a retention policy that sets a 90-day retention period for that log group, CloudWatch Logs deletes the log events in that log group that are older than 90 days.

Each account can have up to 20 account-level retention policies in each Region. Account-level retention policies require a minimum retention period of 30 days. Retention policies can apply to overlapping sets of log groups. When more than one policy applies to a log group, the policy with the longest retention period is used, and a policy that specifies `NEVER_EXPIRE` is treated as the longest retention period.

A retention policy takes effect 24 hours after you create it. If you update a policy, the new retention period takes effect 24 hours after the update, and the previous retention period stays in effect until then.

To create or update an account-level retention policy, you must have the `logs:PutAccountPolicy` and `logs:PutRetentionPolicy` permissions. To delete one, you must have the `logs:DeleteAccountPolicy` and `logs:DeleteRetentionPolicy` permissions. For more information, see [Set log data retention for your account with account-level retention policies](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html#account-level-retention-policies).

## Syntax
<a name="aws-resource-logs-accountpolicy-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-logs-accountpolicy-syntax.json"></a>

```json
{
  "Type" : "AWS::Logs::AccountPolicy",
  "Properties" : {
      "[PolicyDocument](#cfn-logs-accountpolicy-policydocument)" : {{String}},
      "[PolicyName](#cfn-logs-accountpolicy-policyname)" : {{String}},
      "[PolicyType](#cfn-logs-accountpolicy-policytype)" : {{String}},
      "[Scope](#cfn-logs-accountpolicy-scope)" : {{String}},
      "[SelectionCriteria](#cfn-logs-accountpolicy-selectioncriteria)" : {{String}}
    }
}
```

### YAML
<a name="aws-resource-logs-accountpolicy-syntax.yaml"></a>

```yaml
Type: AWS::Logs::AccountPolicy
Properties:
  [PolicyDocument](#cfn-logs-accountpolicy-policydocument): {{String}}
  [PolicyName](#cfn-logs-accountpolicy-policyname): {{String}}
  [PolicyType](#cfn-logs-accountpolicy-policytype): {{String}}
  [Scope](#cfn-logs-accountpolicy-scope): {{String}}
  [SelectionCriteria](#cfn-logs-accountpolicy-selectioncriteria): {{String}}
```

## Properties
<a name="aws-resource-logs-accountpolicy-properties"></a>

`PolicyDocument`  <a name="cfn-logs-accountpolicy-policydocument"></a>
Specify the policy, in JSON.
 **Data protection policy**
A data protection policy must include two JSON blocks:
+ The first block must include both a `DataIdentifer` array and an `Operation` property with an `Audit` action. The `DataIdentifer` array lists the types of sensitive data that you want to mask. For more information about the available options, see [Types of data that you can mask](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data-types.html).

  The `Operation` property with an `Audit` action is required to find the sensitive data terms. This `Audit` action must contain a `FindingsDestination` object. You can optionally use that `FindingsDestination` object to list one or more destinations to send audit findings to. If you specify destinations such as log groups, Firehose streams, and S3 buckets, they must already exist.
+ The second block must include both a `DataIdentifer` array and an `Operation` property with an `Deidentify` action. The `DataIdentifer` array must exactly match the `DataIdentifer` array in the first block of the policy.

  The `Operation` property with the `Deidentify` action is what actually masks the data, and it must contain the ` "MaskConfig": {}` object. The ` "MaskConfig": {}` object must be empty.
The contents of the two `DataIdentifer` arrays must match exactly.
In addition to the two JSON blocks, the `policyDocument` can also include `Name`, `Description`, and `Version` fields. The `Name` is different than the operation's `policyName` parameter, and is used as a dimension when CloudWatch Logs reports audit findings metrics to CloudWatch.
The JSON specified in `policyDocument` can be up to 30,720 characters long.
 **Subscription filter policy**
A subscription filter policy can include the following attributes in a JSON block:
+ **DestinationArn** The ARN of the destination to deliver log events to. Supported destinations are:
  + An Kinesis Data Streams data stream in the same account as the subscription policy, for same-account delivery.
  + An Firehose data stream in the same account as the subscription policy, for same-account delivery.
  + A Lambda function in the same account as the subscription policy, for same-account delivery.
  + A logical destination in a different account created with [PutDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDestination.html), for cross-account delivery. Kinesis Data Streams and Firehose are supported as logical destinations.
+ **RoleArn** The ARN of an IAM role that grants CloudWatch Logs permissions to deliver ingested log events to the destination stream. You don't need to provide the ARN when you are working with a logical destination for cross-account delivery.
+ **FilterPattern** A filter pattern for subscribing to a filtered stream of log events.
+ **Distribution**The method used to distribute log data to the destination. By default, log data is grouped by log stream, but the grouping can be set to `Random` for a more even distribution. This property is only applicable when the destination is an Kinesis Data Streams data stream.
 **Field index policy**
A field index filter policy can include the following attribute in a JSON block:
+ **Fields** The array of field indexes to create.
The following is an example of an index policy document that creates two indexes, `RequestId` and `TransactionId`.
 `"policyDocument": "{ \"Fields\": [ \"RequestId\", \"TransactionId\" ] }"`
 **Transformer policy**
A transformer policy must include one JSON block with the array of processors and their configurations. For more information about available processors, see [ Processors that you can use](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html#CloudWatch-Logs-Transformation-Processors).
 **Retention policy**
A retention policy must include the following attributes in a JSON block:
+ **retentionInDays** The number of days to retain log events. Valid values are 30, 60, 90, 120, 150, 180, 365, 400, 545, 731, 1096, 1827, 2192, 2557, 2922, 3288, and 3653. To retain log events indefinitely, specify the string `NEVER_EXPIRE`.
+ **enforcementMode** Specifies which log groups the policy applies to. Specify `RETROACTIVE` to apply the policy to every log group that matches the selection criteria, including log groups that existed before you created the policy. Specify `NEW_ONLY` to apply the policy only to log groups that are created after you create the policy.
The following is an example of a retention policy document that retains log events for 90 days in all matching log groups, including existing ones.
 `"policyDocument": "{ \"retentionInDays\": 90, \"enforcementMode\": \"RETROACTIVE\" }"`
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `30720`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PolicyName`  <a name="cfn-logs-accountpolicy-policyname"></a>
A name for the policy. This must be unique within the account.
*Required*: Yes
*Type*: String
*Pattern*: `^[^:*]{1,256}$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`PolicyType`  <a name="cfn-logs-accountpolicy-policytype"></a>
The type of policy that you're creating or updating.
*Required*: Yes
*Type*: String
*Allowed values*: `DATA_PROTECTION_POLICY | SUBSCRIPTION_FILTER_POLICY | FIELD_INDEX_POLICY | TRANSFORMER_POLICY | METRIC_EXTRACTION_POLICY | RETENTION_POLICY`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Scope`  <a name="cfn-logs-accountpolicy-scope"></a>
Currently the only valid value for this parameter is `ALL`, which specifies that the policy applies to all log groups in the account. If you omit this parameter, the default of `ALL` is used. To scope down a subscription filter policy to a subset of log groups, use the `SelectionCriteria` parameter.
*Required*: No
*Type*: String
*Allowed values*: `ALL`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SelectionCriteria`  <a name="cfn-logs-accountpolicy-selectioncriteria"></a>
Use this parameter to apply the new policy to a subset of log groups in the account.
You need to specify `SelectionCriteria` only when you specify `SUBSCRIPTION_FILTER_POLICY`, `FIELD_INDEX_POLICY` or `TRANSFORMER_POLICY`for `PolicyType`.
If `PolicyType` is `SUBSCRIPTION_FILTER_POLICY`, the only supported `SelectionCriteria` filter is `LogGroupName NOT IN []`
If `PolicyType` is `FIELD_INDEX_POLICY` or `TRANSFORMER_POLICY`, the only supported `SelectionCriteria` filter is `LogGroupNamePrefix`
If `PolicyType` is `RETENTION_POLICY`, `SelectionCriteria` is optional and the only supported filter is `LogGroupNamePrefix`, for example `LogGroupNamePrefix = "/aws/lambda"`. If you omit `SelectionCriteria`, the retention policy applies to all log groups in the account.
The `SelectionCriteria` string can be up to 25KB in length. The length is determined by using its UTF-8 bytes.
Using the `SelectionCriteria` parameter with `SUBSCRIPTION_FILTER_POLICY` is useful to help prevent infinite loops. For more information, see [Log recursion prevention](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions-recursion-prevention.html).
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-logs-accountpolicy-return-values"></a>

### Fn::GetAtt
<a name="aws-resource-logs-accountpolicy-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-logs-accountpolicy-return-values-fn--getatt-fn--getatt"></a>

`AccountId`  <a name="AccountId-fn::getatt"></a>
The account ID of the account where this policy was created. For example, `123456789012`.

## Examples
<a name="aws-resource-logs-accountpolicy--examples"></a>

**Topics**
+ [Create an account-level field index policy](#aws-resource-logs-accountpolicy--examples--Create_an_account-level_field_index_policy)
+ [Create an account-level data protection policy](#aws-resource-logs-accountpolicy--examples--Create_an_account-level_data_protection_policy)
+ [Create an account-level subscription filter policy](#aws-resource-logs-accountpolicy--examples--Create_an_account-level_subscription_filter_policy)
+ [Create an account-level retention policy](#aws-resource-logs-accountpolicy--examples--Create_an_account-level_retention_policy)

### Create an account-level field index policy
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_field_index_policy"></a>

The following example creates an account-level field index policy that creates an index on the `RequestId` and `TransactionId` fields for log groups with names with the `/aws/` prefix.

#### JSON
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_field_index_policy--json"></a>

```json
"IndexingAccountPolicy": {
    "Type": "AWS::Logs::AccountPolicy",
    "Properties": {
        "PolicyName": "test-fieldindexing-policy",
        "PolicyDocument": "{\"Fields\": [\"RequestId\", \"TransactionId\"]}",
        "SelectionCriteria": "LogGroupNamePrefix=\"/aws/\"",
        "PolicyType": "FIELD_INDEX_POLICY",
        "Scope": "ALL"
      }
 }
```

#### YAML
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_field_index_policy--yaml"></a>

```yaml
IndexingAccountPolicy:
  Type: AWS::Logs::AccountPolicy
    Properties:
      PolicyName: "test-fieldindexing-policy"
      PolicyDocument: "{\"Fields\": [\"RequestId\", \"TransactionId\"]}"
      SelectionCriteria: "LogGroupNamePrefix = \"/aws/\""
      PolicyType: "FIELD_INDEX_POLICY"
      Scope: "ALL"
```

### Create an account-level data protection policy
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_data_protection_policy"></a>

The following example creates an account-level data protection policy that finds and masks email addresses in log events. It also sends audit findings to the `EXISTING_LOG_GROUP_NAME` log group in CloudWatch Logs.

#### JSON
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_data_protection_policy--json"></a>

```json
{
    "Resources": {
        "AccountPolicy": {
            "Type": "AWS::Logs::AccountPolicy",
            "Properties": {
                "PolicyName": "TestPolicy",
                "PolicyDocument": "{ \"Name\": \"data-protection-policy\", \"Description\": \"\", \"Version\": \"2021-06-01\", \"Statement\": [ { \"Sid\": \"audit-policy\", \"DataIdentifier\": [ \"arn:aws:dataprotection::aws:data-identifier/EmailAddress\" ], \"Operation\": { \"Audit\": { \"FindingsDestination\": { \"CloudWatchLogs\": { \"LogGroup\": \"EXISTING_LOG_GROUP_NAME\" } } } } }, { \"Sid\": \"redact-policy\", \"DataIdentifier\": [ \"arn:aws:dataprotection::aws:data-identifier/EmailAddress\" ], \"Operation\": { \"Deidentify\": { \"MaskConfig\": {} } } } ] }",
                "PolicyType": "DATA_PROTECTION_POLICY",
                "Scope": "ALL"
            }
        }
    }
}
```

#### YAML
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_data_protection_policy--yaml"></a>

```yaml
Resources:
  AccountPolicy:
    Type: AWS::Logs::AccountPolicy
    Properties:
      PolicyName: "TestPolicy"
      PolicyDocument: '{
        "Name": "data-protection-policy",
        "Description": "",
        "Version": "2021-06-01",
        "Statement": [
          {
            "Sid": "audit-policy",
            "DataIdentifier": [
              "arn:aws:dataprotection::aws:data-identifier/EmailAddress"
            ],
            "Operation": {
              "Audit": {
                "FindingsDestination": {
                  "CloudWatchLogs": {
                    "LogGroup": "EXISTING_LOG_GROUP_NAME"
                  }
                }
              }
            }
          },
          {
            "Sid": "redact-policy",
            "DataIdentifier": [
              "arn:aws:dataprotection::aws:data-identifier/EmailAddress"
            ],
            "Operation": {
              "Deidentify": {
                "MaskConfig": {}
              }
            }
          }
        ]
      }'
      PolicyType: "DATA_PROTECTION_POLICY"
      Scope: "ALL"
```

### Create an account-level subscription filter policy
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_subscription_filter_policy"></a>

The following example creates an account-level subscription filter policy that forwards the log events matching the `FilterPattern` from all the log groups in an account to the specified ak Kinesis Data Streams stream. It forwards the log events from all the log groups except the ones that are specified in the `SelectionCriteria` field.

#### JSON
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_subscription_filter_policy--json"></a>

```json
{
    "Resources": {
        "AccountPolicy": {
            "Type": "AWS::Logs::AccountPolicy",
            "Properties": {
                "PolicyName": "test-subscriptionfilter-policy",
                "PolicyDocument": {
                    "Fn::Sub": "{\"RoleArn\":\"arn:${AWS::Partition}:iam::${AWS::AccountId}:role/MyCWLtoKinesisRole\", \"DestinationArn\":\"arn:${AWS::Partition}:kinesis:${AWS::Region}:${AWS::AccountId}:stream/MyKinesisStream\", \"FilterPattern\": \"Test\", \"Distribution\": \"Random\"}"
                },
                "SelectionCriteria": {
                    "Fn::Sub": "LogGroupName NOT IN [\"MyLogGroup\", \"MyAnotherLogGroup\"]"
                },
                "PolicyType": "SUBSCRIPTION_FILTER_POLICY",
                "Scope": "ALL"
            }
        }
    }
}
```

#### YAML
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_subscription_filter_policy--yaml"></a>

```yaml
Resources:
  AccountPolicy:
    Type: AWS::Logs::AccountPolicy
    Properties:
      PolicyName: test-subscriptionfilter-policy
      PolicyDocument: !Sub "{\"RoleArn\":\"arn:${AWS::Partition}:iam::${AWS::AccountId}:role/MyCWLtoKinesisRole\", \"DestinationArn\":\"arn:${AWS::Partition}:kinesis:${AWS::Region}:${AWS::AccountId}:stream/MyKinesisStream\", \"FilterPattern\": \"Test\", \"Distribution\": \"Random\"}"
      SelectionCriteria: !Sub "LogGroupName NOT IN [\"MyLogGroup\", \"MyAnotherLogGroup\"]"
      PolicyType: "SUBSCRIPTION_FILTER_POLICY"
      Scope: "ALL"
```

### Create an account-level retention policy
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_retention_policy"></a>

The following example creates an account-level retention policy that retains log events for 90 days in every log group with a name that starts with `/aws/lambda`, including log groups that existed before the policy was created.

#### JSON
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_retention_policy--json"></a>

```json
{
    "Resources": {
        "RetentionAccountPolicy": {
            "Type": "AWS::Logs::AccountPolicy",
            "Properties": {
                "PolicyName": "LambdaRetentionPolicy",
                "PolicyDocument": "{\"retentionInDays\": 90, \"enforcementMode\": \"RETROACTIVE\"}",
                "SelectionCriteria": "LogGroupNamePrefix = \"/aws/lambda\"",
                "PolicyType": "RETENTION_POLICY",
                "Scope": "ALL"
            }
        }
    }
}
```

#### YAML
<a name="aws-resource-logs-accountpolicy--examples--Create_an_account-level_retention_policy--yaml"></a>

```yaml
Resources:
  RetentionAccountPolicy:
    Type: AWS::Logs::AccountPolicy
    Properties:
      PolicyName: "LambdaRetentionPolicy"
      PolicyDocument: '{"retentionInDays": 90, "enforcementMode": "RETROACTIVE"}'
      SelectionCriteria: 'LogGroupNamePrefix = "/aws/lambda"'
      PolicyType: "RETENTION_POLICY"
      Scope: "ALL"
```
