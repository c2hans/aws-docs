---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/dynamodb-full-table-copy-options/introduction.html
---

# Cross-account full table copy options for Amazon DynamoDB

*Ramkumar Ramanujam, Amazon Web Services*

This guide describes different ways to perform full table copies of [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) tables across multiple AWS accounts. It also lists the advantages and drawbacks of each solution and the scenarios where you can consider each one. It doesn't cover streaming-replication solutions.

This guide is intended for architects, managers, and technical leads who have a basic understanding of DynamoDB.

## Overview
<a name="overview"></a>

To improve application performance and to reduce operational costs and burdens, many organizations are switching over to DynamoDB.

A common use case when you work with DynamoDB tables is the ability to copy full table data across multiple environments. Usually, a different team owns each environment and uses a different AWS account. An example of such a use case is the promotion of code from development to staging and then to production environments. You refresh the staging environment with production data so that it closely matches production when you conduct tests before you promote code to production.

This guide gives a high-level overview of several approaches for copying a full refresh of a DynamoDB table from one account to another.

An effective way to ensure that the target table has the same data as the source table is to delete and then recreate the table. (The exception to this approach is when the difference between the source and target tables is minimal—for example, less than 10 percent.) Deleting and recreating the table avoids the costs associated with the write capacity units (WCUs) required to delete individual items from the table. Each of the solutions discussed in this guide assumes that you recreate the target table before the data refresh.
