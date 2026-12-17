---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/cli_2_connect_code_examples.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Connect Customer examples using AWS CLI

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Connect Customer.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

**Topics**
+ [Actions](#actions)

## Actions
<a name="actions"></a>

### `bedrock`
<a name="connect_Bedrock_cli_2_topic"></a>

The following code example shows how to use `bedrock`.

**AWS CLI**
**Example 1: To give an app access to all Bedrock foundation models**
The following `integration connect bedrock` example registers Amazon Bedrock as an integration with no model restriction, which allows all foundation models and inference profiles in any Region. Use this when your app calls several models. To allow a single model that is only offered through an inference profile, such as a recent Anthropic Claude model, pass the profile ARN with `--arn`.
Your app gets `BEDROCK_REGION`.

```
aws amplifygen3 integration {{connect}} {{bedrock}} \
    --name {{claude}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created Bedrock integration 'claude'
Connected to preview
```
**Example 2: To allow a single foundation model**
The following `integration connect bedrock` example restricts the integration to one model. Your app also gets `BEDROCK_MODEL_ID`.

```
aws amplifygen3 integration {{connect}} {{bedrock}} \
    --name {{claude}} \
    --arn {{arn:aws:bedrock:us-west-2::foundation-model/anthropic.claude-3-sonnet-20240229-v1:0}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created Bedrock integration 'claude'
Connected to preview
```
+  For API details, see [Bedrock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/bedrock.html) in *AWS CLI Command Reference*.

### `create-user`
<a name="connect_CreateUser_cli_2_topic"></a>

The following code example shows how to use `create-user`.

**AWS CLI**
**To create a user**
The following `create-user` example adds a user with the specified attributes to the specified Amazon Connect instance.

```
aws connect create-user \
    --username {{Mary}} \
    --password {{Pass@Word1}} \
    --identity-info {{FirstName=Mary,LastName=Major}} \
    --phone-config {{PhoneType=DESK_PHONE,AutoAccept=true,AfterContactWorkTimeLimit=60,DeskPhoneNumber=+15555551212}} \
    --security-profile-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --routing-profile-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "UserArn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
}
```
For more information, see [Add Users](https://docs.aws.amazon.com/connect/latest/adminguide/user-management.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/create-user.html) in *AWS CLI Command Reference*.

### `custom`
<a name="connect_Custom_cli_2_topic"></a>

The following code example shows how to use `custom`.

**AWS CLI**
**Example 1: To pass your own variables to an app**
The following `integration connect custom` example creates an integration that holds the environment variables your app needs to reach something the other integration types do not cover, such as a queue URL or a third-party service.
A custom integration grants your app no AWS permissions.

```
aws amplifygen3 integration {{connect}} {{custom}} \
    --name {{payments-api}} \
    --integ-env-var {{PAYMENTS_URL=https://payments.example.com}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created Custom integration 'payments-api'
Connected to preview
```
**Example 2: To pass a secret variable**
The following `integration connect custom` example stores a value as a secret, so later reads mask it.

```
aws amplifygen3 integration {{connect}} {{custom}} \
    --name {{payments-api}} \
    --integ-env-var {{PAYMENTS_URL=https://payments.example.com}} \
    --integ-secret-env-var {{PAYMENTS_API_KEY}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created Custom integration 'payments-api'
Connected to preview
```
**Example 3: To record the AWS resource the variables refer to**
The following `integration connect custom` example passes `--arn` to record which AWS resource the variables describe. Omit it for an integration with no AWS resource.

```
aws amplifygen3 integration {{connect}} {{custom}} \
    --name {{order-queue}} \
    --arn {{arn:aws:sqs:us-west-2:123456789012:orders}} \
    --integ-env-var {{QUEUE_URL=https://sqs.us-west-2.amazonaws.com/123456789012/orders}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created Custom integration 'order-queue'
Connected to preview
```
+  For API details, see [Custom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/custom.html) in *AWS CLI Command Reference*.

### `delete-user`
<a name="connect_DeleteUser_cli_2_topic"></a>

The following code example shows how to use `delete-user`.

**AWS CLI**
**To delete a user**
The following `delete-user` example deletes the specified user from the specified Amazon Connect instance.

```
aws connect delete-user \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Manage Users](https://docs.aws.amazon.com/connect/latest/adminguide/manage-users.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/delete-user.html) in *AWS CLI Command Reference*.

### `describe-user-hierarchy-group`
<a name="connect_DescribeUserHierarchyGroup_cli_2_topic"></a>

The following code example shows how to use `describe-user-hierarchy-group`.

**AWS CLI**
**To display the details for a hierarchy group**
The following `describe-user-hierarchy-group` example displays the details for the specified Amazon Connect hierarchy group.

```
aws connect describe-user-hierarchy-group \
    --hierarchy-group-id {{12345678-1111-2222-800e-aaabbb555gg}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HierarchyGroup": {
        "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Name": "Example Corporation",
        "LevelId": "1",
        "HierarchyPath": {
            "LevelOne": {
                "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "Name": "Example Corporation"
            }
        }
    }
}
```
For more information, see [Set Up Agent Hierarchies](https://docs.aws.amazon.com/connect/latest/adminguide/agent-hierarchy.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUserHierarchyGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user-hierarchy-group.html) in *AWS CLI Command Reference*.

### `describe-user-hierarchy-structure`
<a name="connect_DescribeUserHierarchyStructure_cli_2_topic"></a>

The following code example shows how to use `describe-user-hierarchy-structure`.

**AWS CLI**
**To display the details for a hierarchy structure**
The following `describe-user-hierarchy-structure` example displays the details for the hierarchy structure for the specified Amazon Connect instance.

```
aws connect describe-user-hierarchy-structure \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HierarchyStructure": {
        "LevelOne": {
            "Id": "12345678-1111-2222-800e-aaabbb555gg",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/1",
            "Name": "Corporation"
        },
        "LevelTwo": {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/2",
            "Name": "Services Division"
        },
        "LevelThree": {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/3",
            "Name": "EU Site"
        }
    }
}
```
For more information, see [Set Up Agent Hierarchies](https://docs.aws.amazon.com/connect/latest/adminguide/agent-hierarchy.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUserHierarchyStructure](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user-hierarchy-structure.html) in *AWS CLI Command Reference*.

### `describe-user`
<a name="connect_DescribeUser_cli_2_topic"></a>

The following code example shows how to use `describe-user`.

**AWS CLI**
**To display the details for a user**
The following `describe-user` example displays the details for the specified Amazon Connect user.

```
aws connect describe-user \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "User": {
        "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Username": "Jane",
        "IdentityInfo": {
            "FirstName": "Jane",
            "LastName": "Doe",
            "Email": "example.com"
        },
        "PhoneConfig": {
            "PhoneType": "SOFT_PHONE",
            "AutoAccept": false,
            "AfterContactWorkTimeLimit": 0,
            "DeskPhoneNumber": ""
        },
        "DirectoryUserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "SecurityProfileIds": [
            "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
        ],
        "RoutingProfileId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        "Tags": {}
    }
}
```
For more information, see [Manage Users](https://docs.aws.amazon.com/connect/latest/adminguide/manage-users.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user.html) in *AWS CLI Command Reference*.

### `dsql`
<a name="connect_Dsql_cli_2_topic"></a>

The following code example shows how to use `dsql`.

**AWS CLI**
**Example 1: To connect an Aurora DSQL cluster to an environment**
The following `integration connect dsql` example registers an existing Aurora DSQL cluster and connects it to an app environment. The cluster must be in this account.
Your app gets `PGHOST`, `PGUSER`, `PGDATABASE`, `PGPORT`, `PGSSLMODE`, `DSQL_REGION`, and `DSQL_ADMIN_USER`, and its IAM role is allowed to connect to the cluster. The variable names are the ones the standard Postgres client libraries read, so most drivers connect with no extra configuration.

```
aws amplifygen3 integration {{connect}} {{dsql}} \
    --name {{app-db}} \
    --arn {{arn:aws:dsql:us-west-2:123456789012:cluster/abc123}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created DSQL integration 'app-db'
Connected to preview
```
**Example 2: To connect as a specific Postgres role**
The following `integration connect dsql` example connects as a role other than the default `admin` role.

```
aws amplifygen3 integration {{connect}} {{dsql}} \
    --name {{app-db}} \
    --arn {{arn:aws:dsql:us-west-2:123456789012:cluster/abc123}} \
    --app {{my-app}} \
    --env {{preview}} \
    --database-user {{app_reader}}
```
Output:

```
Created DSQL integration 'app-db'
Connected to preview
```
+  For API details, see [Dsql](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/dsql.html) in *AWS CLI Command Reference*.

### `get-contact-attributes`
<a name="connect_GetContactAttributes_cli_2_topic"></a>

The following code example shows how to use `get-contact-attributes`.

**AWS CLI**
**To retrieve the attributes for a contact**
The following `get-contact-attributes` example retrieves the attributes that were set for the specified Amazon Connect contact.

```
aws connect get-contact-attributes \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --initial-contact-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "Attributes": {
        "greetingPlayed": "true"
    }
}
```
For more information, see [Use Amazon Connect Contact Attributes](https://docs.aws.amazon.com/connect/latest/adminguide/connect-contact-attributes.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [GetContactAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/get-contact-attributes.html) in *AWS CLI Command Reference*.

### `list-contact-flows`
<a name="connect_ListContactFlows_cli_2_topic"></a>

The following code example shows how to use `list-contact-flows`.

**AWS CLI**
**To list the contact flows in an instance**
The following `list-contact-flows` example lists the contact flows in the specified Amazon Connect instance.

```
aws connect list-contact-flows \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "ContactFlowSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Default queue transfer",
            "ContactFlowType": "QUEUE_TRANSFER"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Name": "Default agent hold",
            "ContactFlowType": "AGENT_HOLD"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Name": "Default customer hold",
            "ContactFlowType": "CUSTOMER_HOLD"
        }
    ]
}
```
For more information, see [Create Amazon Connect Contact Flows](https://docs.aws.amazon.com/connect/latest/adminguide/connect-contact-flows.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListContactFlows](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-contact-flows.html) in *AWS CLI Command Reference*.

### `list-hours-of-operations`
<a name="connect_ListHoursOfOperations_cli_2_topic"></a>

The following code example shows how to use `list-hours-of-operations`.

**AWS CLI**
**To list the hours of operation in an instance**
The following `list-hours-of-operations` example lists the hours of operations for the specified Amazon Connect instance.

```
aws connect list-hours-of-operations \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HoursOfOperationSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/operating-hours/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Basic Hours"
        }
    ]
}
```
For more information, see [Set the Hours of Operation for a Queue](https://docs.aws.amazon.com/connect/latest/adminguide/set-hours-operation.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListHoursOfOperations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-hours-of-operations.html) in *AWS CLI Command Reference*.

### `list-phone-numbers`
<a name="connect_ListPhoneNumbers_cli_2_topic"></a>

The following code example shows how to use `list-phone-numbers`.

**AWS CLI**
**To list the phone numbers in an instance**
The following `list-phone-numbers` example lists the phone numbers in the specified Amazon Connect instance.

```
aws connect list-phone-numbers \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "PhoneNumberSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/phone-number/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "PhoneNumber": "+17065551212",
            "PhoneNumberType": "DID",
            "PhoneNumberCountryCode": "US"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/phone-number/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "PhoneNumber": "+18555551212",
            "PhoneNumberType": "TOLL_FREE",
            "PhoneNumberCountryCode": "US"
        }
    ]
}
```
For more information, see [Set Up Phone Numbers for Your Contact Center](https://docs.aws.amazon.com/connect/latest/adminguide/contact-center-phone-number.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListPhoneNumbers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-phone-numbers.html) in *AWS CLI Command Reference*.

### `list-queues`
<a name="connect_ListQueues_cli_2_topic"></a>

The following code example shows how to use `list-queues`.

**AWS CLI**
**To list the queues in an instance**
The following `list-queues` example lists the queues in the specified Amazon Connect instance.

```
aws connect list-queues \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "QueueSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/queue/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "QueueType": "AGENT"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/queue/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "QueueType": "AGENT"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/queue/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "QueueType": "AGENT"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/queue/a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "Name": "BasicQueue",
            "QueueType": "STANDARD"
        }
    ]
}
```
For more information, see [Create a Queue](https://docs.aws.amazon.com/connect/latest/adminguide/create-queue.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListQueues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-queues.html) in *AWS CLI Command Reference*.

### `list-routing-profiles`
<a name="connect_ListRoutingProfiles_cli_2_topic"></a>

The following code example shows how to use `list-routing-profiles`.

**AWS CLI**
**To list the routing profiles in an instance**
The following `list-routing-profiles` example lists the routing profiles in the specified Amazon Connect instance.

```
aws connect list-routing-profiles \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "RoutingProfileSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/routing-profile/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Basic Routing Profile"
        }
    ]
}
```
For more information, see [Create a Routing Profile](https://docs.aws.amazon.com/connect/latest/adminguide/routing-profiles.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListRoutingProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-routing-profiles.html) in *AWS CLI Command Reference*.

### `list-security-profiles`
<a name="connect_ListSecurityProfiles_cli_2_topic"></a>

The following code example shows how to use `list-security-profiles`.

**AWS CLI**
**To list the security profiles in an instance**
The following `list-security-profiles` example lists the security profiles in the specified Amazon Connect instance.

```
aws connect list-security-profiles \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "SecurityProfileSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/security-profile/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "CallCenterManager"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/security-profile/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Name": "QualityAnalyst"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/security-profile/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Name": "Agent"
        },
        {
            "Id": "12345678-1111-2222-800e-x2y3c4d5fzzzz",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/security-profile/12345678-1111-2222-800e-x2y3c4d5fzzzz",
            "Name": "Admin"
        }
    ]
}
```
For more information, see [Assign Permissions: Security Profiles](https://docs.aws.amazon.com/connect/latest/adminguide/connect-security-profiles.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListSecurityProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-security-profiles.html) in *AWS CLI Command Reference*.

### `list-user-hierarchy-groups`
<a name="connect_ListUserHierarchyGroups_cli_2_topic"></a>

The following code example shows how to use `list-user-hierarchy-groups`.

**AWS CLI**
**To list the user hierarchy groups in an instance**
The following `list-user-hierarchy-groups` example lists the user hierarchy groups in the specified Amazon Connect instance.

```
aws connect list-user-hierarchy-groups \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "UserHierarchyGroupSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Example Corporation"
        }
    ]
}
```
For more information, see [Set Up Agent Hierarchies](https://docs.aws.amazon.com/connect/latest/adminguide/agent-hierarchy.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListUserHierarchyGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-user-hierarchy-groups.html) in *AWS CLI Command Reference*.

### `list-users`
<a name="connect_ListUsers_cli_2_topic"></a>

The following code example shows how to use `list-users`.

**AWS CLI**
**To list the user hierarchy groups in an instance**
The following `list-users` example lists the users in the specified Amazon Connect instance.

```
aws connect list-users \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "UserSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Username": "Jane"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Username": "Paulo"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Username": "JohnD"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "Username": "JohnS"
        }
    ]
}
```
For more information, see [Add Users](https://docs.aws.amazon.com/connect/latest/adminguide/user-management.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListUsers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-users.html) in *AWS CLI Command Reference*.

### `s3`
<a name="connect_S3_cli_2_topic"></a>

The following code example shows how to use `s3`.

**AWS CLI**
**Example 1: To connect an S3 bucket to an environment**
The following `integration connect s3` example registers an existing bucket as an integration and connects it to an app environment. Your app gets `BUCKET_NAME` and `BUCKET_REGION`, and its IAM role is allowed to read, write, delete, and list the objects in the bucket.
Identify the bucket with `--id` (its name) or `--arn`; one of them is required.

```
aws amplifygen3 integration {{connect}} {{s3}} \
    --name {{uploads-bucket}} \
    --id {{amzn-s3-demo-bucket}} \
    --app {{my-app}} \
    --env {{preview}}
```
Output:

```
Created S3 integration 'uploads-bucket'
Connected to preview
```
**Example 2: To rename the variables your app receives**
The following `integration connect s3` example adds a prefix, so the app receives `UPLOADS_BUCKET_NAME` and `UPLOADS_BUCKET_REGION` instead. Use this when an app connects to more than one bucket.

```
aws amplifygen3 integration {{connect}} {{s3}} \
    --name {{uploads-bucket}} \
    --arn {{arn:aws:s3:::amzn-s3-demo-bucket}} \
    --app {{my-app}} \
    --env {{preview}} \
    --prefix {{UPLOADS}}
```
Output:

```
Created S3 integration 'uploads-bucket'
Connected to preview
```
The app receives the variables the next time the environment is deployed.
+  For API details, see [S3](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/s3.html) in *AWS CLI Command Reference*.

### `update-contact-attributes`
<a name="connect_UpdateContactAttributes_cli_2_topic"></a>

The following code example shows how to use `update-contact-attributes`.

**AWS CLI**
**To update a contact's attribute**
The following `update-contact-attributes` example updates the `greetingPlayed` attribute for the specified Amazon Connect user.

```
aws connect update-contact-attributes \
    --initial-contact-id {{11111111-2222-3333-4444-12345678910}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --attributes {{greetingPlayed=false}}
```
This command produces no output.
For more information, see [Use Amazon Connect Contact Attributes](https://docs.aws.amazon.com/connect/latest/adminguide/connect-contact-attributes.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateContactAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-contact-attributes.html) in *AWS CLI Command Reference*.

### `update-user-hierarchy`
<a name="connect_UpdateUserHierarchy_cli_2_topic"></a>

The following code example shows how to use `update-user-hierarchy`.

**AWS CLI**
**To update a user's hierarchy**
The following `update-user-hierarchy` example updates the agent hierarchy for the specified Amazon Connect user.

```
aws connect update-user-hierarchy \
    --hierarchy-group-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserHierarchy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-hierarchy.html) in *AWS CLI Command Reference*.

### `update-user-identity-info`
<a name="connect_UpdateUserIdentityInfo_cli_2_topic"></a>

The following code example shows how to use `update-user-identity-info`.

**AWS CLI**
**To update a user's identity information**
The following `update-user-identity-info` example updates the identity information for the specified Amazon Connect user.

```
aws connect update-user-identity-info \
    --identity-info {{FirstName=Mary,LastName=Major,Email=marym@example.com}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserIdentityInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-identity-info.html) in *AWS CLI Command Reference*.

### `update-user-phone-config`
<a name="connect_UpdateUserPhoneConfig_cli_2_topic"></a>

The following code example shows how to use `update-user-phone-config`.

**AWS CLI**
**To update a user's phone configuration**
The following `update-user-phone-config` example updates the phone configuration for the specified user.

```
aws connect update-user-phone-config \
    --phone-config {{PhoneType=SOFT_PHONE,AutoAccept=false,AfterContactWorkTimeLimit=60,DeskPhoneNumber=+18005551212}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserPhoneConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-phone-config.html) in *AWS CLI Command Reference*.

### `update-user-routing-profile`
<a name="connect_UpdateUserRoutingProfile_cli_2_topic"></a>

The following code example shows how to use `update-user-routing-profile`.

**AWS CLI**
**To update a user's routing profile**
The following `update-user-routing-profile` example updates the routing profile for the specified Amazon Connect user.

```
aws connect update-user-routing-profile \
    --routing-profile-id {{12345678-1111-3333-2222-4444EXAMPLE}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Configure Agent Settings](https://docs.aws.amazon.com/connect/latest/adminguide/configure-agents.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserRoutingProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-routing-profile.html) in *AWS CLI Command Reference*.

### `update-user-security-profiles`
<a name="connect_UpdateUserSecurityProfiles_cli_2_topic"></a>

The following code example shows how to use `update-user-security-profiles`.

**AWS CLI**
**To update a user's security profiles**
The following `update-user-security-profiles` example updates the security profile for the specified Amazon Connect user.

```
aws connect update-user-security-profiles \
    --security-profile-ids {{12345678-1234-1234-1234-1234567892111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Assign Permissions: Security Profiles](https://docs.aws.amazon.com/connect/latest/adminguide/connect-security-profiles.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserSecurityProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-security-profiles.html) in *AWS CLI Command Reference*.
