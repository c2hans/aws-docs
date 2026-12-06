---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/quick-start-migration-path.html
---

# Quick-Start: Find Your Migration Path

Use this guidance to identify your recommended starting point based on your current environment.

## By source platform
<a name="quick-start-by-source-platform"></a>

Cloudera (CDH or CDP)
Start with the [Securing your Resources on Amazon EMR](securing-resources.md) chapter (Kerberos to TIP, Ranger to Lake Formation), then [Data Migration](data-migration.md).

Hortonworks (HDP) or MapR
Start with [Data Migration](data-migration.md), then [Amazon EMR Cluster Segmentation Schemes](cluster-segmentation.md) (redesign monolithic clusters).

Custom Apache Hadoop
Start with [Gathering Requirements](gathering-requirements.md), then [Starting Your Journey](starting-your-journey.md).

## By primary workload
<a name="quick-start-by-primary-workload"></a>

Mostly Spark batch
[Data Migration](data-migration.md), then [Cost Estimation and Optimization](cost-estimation-optimization.md), then [Spark Agents](spark-agents.md) (version upgrade).

Mostly Hive or SQL analytics
[Data Catalog Migration](data-catalog-migration.md), then [Providing Ad Hoc Query Capabilities](ad-hoc-query.md), then [Incremental Data Processing](incremental-data-processing.md).

Streaming (Kafka or Flink)
[Data Migration](data-migration.md) (streaming), then [Operational Excellence](operational-excellence.md).

HBase
[Providing Ad Hoc Query Capabilities](ad-hoc-query.md) (HBase section), then [Data Migration](data-migration.md).

## By biggest concern
<a name="quick-start-by-biggest-concern"></a>

Will my jobs still work?
The [Spark Agents](spark-agents.md) chapter (automated upgrade and testing).

How do we secure this?
The [Securing your Resources on Amazon EMR](securing-resources.md) chapter.

What will it cost?
The [Cost Estimation and Optimization](cost-estimation-optimization.md) chapter.

How do we move petabytes?
The [Data Migration](data-migration.md) chapter.

How long will it take?
The Migration Timeline Framework in [Starting Your Journey](starting-your-journey.md).
