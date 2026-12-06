---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/appendix-d-s3-access-grants.html
---

# Appendix D: Amazon S3 Access Grants — Identity-Based Data Lake Permissions

Amazon S3 Access Grants (GA March 2024) maps identities from AWS IAM Identity Center (or any SAML 2.0/OIDC identity provider) directly to S3 prefixes, buckets, or objects with permission levels (`READ`, `WRITE`, `READWRITE`). Applications call the `GetDataAccess` API to receive temporary, scoped STS credentials for the specific S3 prefix (default 1 hour, configurable 15 minutes to 12 hours).

This replaces the complex per-dataset IAM policies that would otherwise be needed to replicate on-premises Ranger or HDFS ACL permissions at scale. For example, the data science AD group gets read access to `s3://data-lake/curated/`, while data engineering gets read-write access to `s3://data-lake/raw/` — all managed through a single Access Grants instance (up to 1,000 grants, increasable through Service Quotas).

To configure S3 Access Grants on Amazon EMR (requires Amazon EMR 6.15 or later, or 7.0 or later), provide the following emrfs-site classification:

```
[
  {
    "Classification": "emrfs-site",
    "Properties": {
      "fs.s3.s3AccessGrants.enabled": "true",
      "fs.s3.s3AccessGrants.fallbackToIAM": "true"
    }
  }
]
```

Set fallbackToIAM to true during migration so existing IAM-based access continues to work. Once all grants are validated, set it to false to enforce Access Grants exclusively.

The following table maps on-premises access control mechanisms to their S3 Access Grants equivalents.

**On-premises access control to S3 Access Grants mapping**

| On-Premises | S3 Access Grants Equivalent |
| --- | --- |
| HDFS ACLs per directory | S3 prefix-level grants |
| Ranger policies per Hive database/table | Grants mapped to S3 table prefixes |
| Kerberos principal \+ AD group | AWS Identity Center group |
| Ranger audit logs | S3 Access Grants \+ CloudTrail logs |
| Ranger column/row-level security | Not supported — use AWS Lake Formation |

**Note**
Access Grants provides prefix-level allow-only access — explicit denials require IAM policies, bucket policies, or SCPs. For column-level masking, row-level filtering, or tag-based policies, combine Access Grants with AWS Lake Formation. Instances are Region-scoped, and credentials are evaluated at vending time, so revoked grants remain valid until existing credentials expire.

## Migrating tabular data to a managed Iceberg destination
<a name="appendix-d-iceberg-destination"></a>

When migrating structured data from on-premises Hadoop to AWS, Amazon S3 Tables provides a managed destination that eliminates post-migration maintenance overhead. Amazon S3 Tables is introduced in [Data Migration](data-migration.md).

Two migration approaches are available:
+ Full data migration (CTAS) – recreates data files and metadata, allowing you to optimize partition strategies and file formats.
+ In-place registration – registers existing Parquet, ORC, or Avro files under Iceberg metadata without rewriting data.

After migration, tables are accessible through the Iceberg REST Catalog endpoint from any compatible engine (Amazon Athena, Amazon EMR Spark, Amazon Redshift, Trino, DuckDB). S3 Intelligent-Tiering automatically moves infrequently accessed data to lower-cost tiers (40% savings after 30 days, 68% after 90 days).
