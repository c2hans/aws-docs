---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/hadoop-aws-service-mapping.html
---

# Hadoop Ecosystem to AWS Service Mapping

This reference maps on-premises Hadoop components to their AWS equivalents. Each component is covered in detail in the relevant chapter.

**Hadoop ecosystem to AWS service mapping**
<a name="hadoop-aws-service-mapping-table"></a>
<table>
<thead>
  <tr><th>On-Premises Component</th><th>AWS Equivalent</th><th>Notes</th></tr>
</thead>
<tbody>
  <tr><td colspan="3"><b>Compute and resource management</b></td></tr>
  <tr><td>HDFS (storage)</td><td>Amazon S3 + S3 Tables</td><td>Decouple storage from compute.</td></tr>
  <tr><td>YARN (resource manager)</td><td>EMR Managed Scaling / EKS</td><td>Automatic scaling replaces manual capacity planning.</td></tr>
  <tr><td>MapReduce</td><td>Apache Spark on EMR</td><td>Rewrite for 10-100x performance.</td></tr>
  <tr><td colspan="3"><b>SQL and query engines</b></td></tr>
  <tr><td>Apache Hive (batch SQL)</td><td>Hive on EMR / Amazon Athena</td><td>Athena for serverless; Hive for batch.</td></tr>
  <tr><td>Apache Impala</td><td>Trino on EMR / Amazon Athena</td><td>See the <a href="migrating-apache-impala.md">Migrating Apache Impala</a> section.</td></tr>
  <tr><td>Presto/Trino</td><td>Trino on EMR / Amazon Athena</td><td>EMR ships both PrestoDB and Trino.</td></tr>
  <tr><td>Apache HBase</td><td>HBase on EMR (S3 storage)</td><td>See the <a href="hbase-workloads.md">HBase Workloads on Amazon EMR</a> section.</td></tr>
  <tr><td colspan="3"><b>Data ingestion</b></td></tr>
  <tr><td>Apache Sqoop</td><td>AWS Glue (JDBC) / AWS DMS</td><td>Sqoop deprecated — see <a href="data-migration.md">Data Migration</a>.</td></tr>
  <tr><td>Apache Flume</td><td>Kinesis Data Streams / MSK</td><td>Managed streaming ingestion.</td></tr>
  <tr><td>Apache Kafka</td><td>Amazon MSK</td><td>Fully managed, same Kafka APIs.</td></tr>
  <tr><td>Apache NiFi</td><td>MWAA + Glue / DataSync</td><td>Depends on use case.</td></tr>
  <tr><td colspan="3"><b>Orchestration</b></td></tr>
  <tr><td>Apache Oozie</td><td>Amazon MWAA (Airflow) / Step Functions</td><td>Oozie deprecated.</td></tr>
  <tr><td>Apache ZooKeeper</td><td>Not needed</td><td>EMR manages coordination internally.</td></tr>
  <tr><td colspan="3"><b>Security</b></td></tr>
  <tr><td>Kerberos / Active Directory</td><td>IAM + IAM Identity Center</td><td>Trusted Identity Propagation (TIP).</td></tr>
  <tr><td>Apache Ranger</td><td>AWS Lake Formation FGAC</td><td>Table-, column-, and row-level permissions.</td></tr>
  <tr><td>Apache Knox (SSO)</td><td>IAM Identity Center + SageMaker Unified Studio</td><td>See the Migrating to EMR TIP section.</td></tr>
  <tr><td>Cloudera Navigator</td><td>CloudTrail + S3 Access Logs</td><td>Full API-level audit trail.</td></tr>
  <tr><td colspan="3"><b>Metadata and catalog</b></td></tr>
  <tr><td>Hive Metastore</td><td>AWS Glue Data Catalog</td><td>Serverless, auto-discovery.</td></tr>
  <tr><td>Apache Atlas</td><td>Glue Data Catalog + Lake Formation</td><td>Governance + lineage.</td></tr>
  <tr><td colspan="3"><b>Monitoring and operations</b></td></tr>
  <tr><td>Ganglia</td><td>CloudWatch + Prometheus/Grafana</td><td>See the <a href="emr-observability.md">EMR Observability</a> chapter.</td></tr>
  <tr><td>Cloudera Manager / Ambari</td><td>EMR Console + CloudWatch</td><td>EMR is managed — no admin UI needed.</td></tr>
  <tr><td colspan="3"><b>Table formats</b></td></tr>
  <tr><td>Raw Parquet/ORC on HDFS</td><td>Apache Iceberg on S3</td><td>ACID, schema evolution, time travel.</td></tr>
  <tr><td>Apache Hudi</td><td>Hudi on EMR (or migrate to Iceberg)</td><td>Iceberg recommended for new workloads.</td></tr>
</tbody>
</table>
