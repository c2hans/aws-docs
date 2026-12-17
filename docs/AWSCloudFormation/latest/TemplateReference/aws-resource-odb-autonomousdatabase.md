---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-odb-autonomousdatabase.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase

Information about an Autonomous Database.

## Syntax
<a name="aws-resource-odb-autonomousdatabase-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-odb-autonomousdatabase-syntax.json"></a>

```json
{
  "Type" : "AWS::ODB::AutonomousDatabase",
  "Properties" : {
      "[AdminPasswordSource](#cfn-odb-autonomousdatabase-adminpasswordsource)" : {{String}},
      "[AdminPasswordSourceConfiguration](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration)" : {{AdminPasswordSourceConfiguration}},
      "[AllowlistedIps](#cfn-odb-autonomousdatabase-allowlistedips)" : {{[ String, ... ]}},
      "[AutonomousMaintenanceScheduleType](#cfn-odb-autonomousdatabase-autonomousmaintenancescheduletype)" : {{String}},
      "[BackupRetentionPeriodInDays](#cfn-odb-autonomousdatabase-backupretentionperiodindays)" : {{Integer}},
      "[ByolComputeCountLimit](#cfn-odb-autonomousdatabase-byolcomputecountlimit)" : {{Number}},
      "[CharacterSet](#cfn-odb-autonomousdatabase-characterset)" : {{String}},
      "[ComputeCount](#cfn-odb-autonomousdatabase-computecount)" : {{Number}},
      "[CpuCoreCount](#cfn-odb-autonomousdatabase-cpucorecount)" : {{Integer}},
      "[CustomerContactsToSendToOCI](#cfn-odb-autonomousdatabase-customercontactstosendtooci)" : {{[ CustomerContact, ... ]}},
      "[DatabaseEdition](#cfn-odb-autonomousdatabase-databaseedition)" : {{String}},
      "[DataStorageSizeInGBs](#cfn-odb-autonomousdatabase-datastoragesizeingbs)" : {{Integer}},
      "[DataStorageSizeInTBs](#cfn-odb-autonomousdatabase-datastoragesizeintbs)" : {{Integer}},
      "[DbName](#cfn-odb-autonomousdatabase-dbname)" : {{String}},
      "[DbToolsDetails](#cfn-odb-autonomousdatabase-dbtoolsdetails)" : {{[ DatabaseTool, ... ]}},
      "[DbVersion](#cfn-odb-autonomousdatabase-dbversion)" : {{String}},
      "[DbWorkload](#cfn-odb-autonomousdatabase-dbworkload)" : {{String}},
      "[DisplayName](#cfn-odb-autonomousdatabase-displayname)" : {{String}},
      "[EncryptionKeyConfiguration](#cfn-odb-autonomousdatabase-encryptionkeyconfiguration)" : {{EncryptionKeyConfiguration}},
      "[EncryptionKeyProvider](#cfn-odb-autonomousdatabase-encryptionkeyprovider)" : {{String}},
      "[IsAutoScalingEnabled](#cfn-odb-autonomousdatabase-isautoscalingenabled)" : {{Boolean}},
      "[IsAutoScalingForStorageEnabled](#cfn-odb-autonomousdatabase-isautoscalingforstorageenabled)" : {{Boolean}},
      "[IsBackupRetentionLocked](#cfn-odb-autonomousdatabase-isbackupretentionlocked)" : {{Boolean}},
      "[IsLocalDataGuardEnabled](#cfn-odb-autonomousdatabase-islocaldataguardenabled)" : {{Boolean}},
      "[IsMtlsConnectionRequired](#cfn-odb-autonomousdatabase-ismtlsconnectionrequired)" : {{Boolean}},
      "[LicenseModel](#cfn-odb-autonomousdatabase-licensemodel)" : {{String}},
      "[LocalAdgAutoFailoverMaxDataLossLimit](#cfn-odb-autonomousdatabase-localadgautofailovermaxdatalosslimit)" : {{Integer}},
      "[LongTermBackupSchedule](#cfn-odb-autonomousdatabase-longtermbackupschedule)" : {{LongTermBackupSchedule}},
      "[NcharacterSet](#cfn-odb-autonomousdatabase-ncharacterset)" : {{String}},
      "[OdbNetworkId](#cfn-odb-autonomousdatabase-odbnetworkid)" : {{String}},
      "[OpenMode](#cfn-odb-autonomousdatabase-openmode)" : {{String}},
      "[PermissionLevel](#cfn-odb-autonomousdatabase-permissionlevel)" : {{String}},
      "[PrivateEndpointIp](#cfn-odb-autonomousdatabase-privateendpointip)" : {{String}},
      "[PrivateEndpointLabel](#cfn-odb-autonomousdatabase-privateendpointlabel)" : {{String}},
      "[ResourcePoolLeaderId](#cfn-odb-autonomousdatabase-resourcepoolleaderid)" : {{String}},
      "[ResourcePoolSummary](#cfn-odb-autonomousdatabase-resourcepoolsummary)" : {{ResourcePoolSummary}},
      "[ScheduledOperations](#cfn-odb-autonomousdatabase-scheduledoperations)" : {{[ ScheduledOperationDetails, ... ]}},
      "[Source](#cfn-odb-autonomousdatabase-source)" : {{String}},
      "[SourceConfiguration](#cfn-odb-autonomousdatabase-sourceconfiguration)" : {{SourceConfiguration}},
      "[StandbyAllowlistedIps](#cfn-odb-autonomousdatabase-standbyallowlistedips)" : {{[ String, ... ]}},
      "[StandbyAllowlistedIpsSource](#cfn-odb-autonomousdatabase-standbyallowlistedipssource)" : {{String}},
      "[Tags](#cfn-odb-autonomousdatabase-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-odb-autonomousdatabase-syntax.yaml"></a>

```yaml
Type: AWS::ODB::AutonomousDatabase
Properties:
  [AdminPasswordSource](#cfn-odb-autonomousdatabase-adminpasswordsource): {{String}}
  [AdminPasswordSourceConfiguration](#cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration): {{
    AdminPasswordSourceConfiguration}}
  [AllowlistedIps](#cfn-odb-autonomousdatabase-allowlistedips): {{
    - String}}
  [AutonomousMaintenanceScheduleType](#cfn-odb-autonomousdatabase-autonomousmaintenancescheduletype): {{String}}
  [BackupRetentionPeriodInDays](#cfn-odb-autonomousdatabase-backupretentionperiodindays): {{Integer}}
  [ByolComputeCountLimit](#cfn-odb-autonomousdatabase-byolcomputecountlimit): {{Number}}
  [CharacterSet](#cfn-odb-autonomousdatabase-characterset): {{String}}
  [ComputeCount](#cfn-odb-autonomousdatabase-computecount): {{Number}}
  [CpuCoreCount](#cfn-odb-autonomousdatabase-cpucorecount): {{Integer}}
  [CustomerContactsToSendToOCI](#cfn-odb-autonomousdatabase-customercontactstosendtooci): {{
    - CustomerContact}}
  [DatabaseEdition](#cfn-odb-autonomousdatabase-databaseedition): {{String}}
  [DataStorageSizeInGBs](#cfn-odb-autonomousdatabase-datastoragesizeingbs): {{Integer}}
  [DataStorageSizeInTBs](#cfn-odb-autonomousdatabase-datastoragesizeintbs): {{Integer}}
  [DbName](#cfn-odb-autonomousdatabase-dbname): {{String}}
  [DbToolsDetails](#cfn-odb-autonomousdatabase-dbtoolsdetails): {{
    - DatabaseTool}}
  [DbVersion](#cfn-odb-autonomousdatabase-dbversion): {{String}}
  [DbWorkload](#cfn-odb-autonomousdatabase-dbworkload): {{String}}
  [DisplayName](#cfn-odb-autonomousdatabase-displayname): {{String}}
  [EncryptionKeyConfiguration](#cfn-odb-autonomousdatabase-encryptionkeyconfiguration): {{
    EncryptionKeyConfiguration}}
  [EncryptionKeyProvider](#cfn-odb-autonomousdatabase-encryptionkeyprovider): {{String}}
  [IsAutoScalingEnabled](#cfn-odb-autonomousdatabase-isautoscalingenabled): {{Boolean}}
  [IsAutoScalingForStorageEnabled](#cfn-odb-autonomousdatabase-isautoscalingforstorageenabled): {{Boolean}}
  [IsBackupRetentionLocked](#cfn-odb-autonomousdatabase-isbackupretentionlocked): {{Boolean}}
  [IsLocalDataGuardEnabled](#cfn-odb-autonomousdatabase-islocaldataguardenabled): {{Boolean}}
  [IsMtlsConnectionRequired](#cfn-odb-autonomousdatabase-ismtlsconnectionrequired): {{Boolean}}
  [LicenseModel](#cfn-odb-autonomousdatabase-licensemodel): {{String}}
  [LocalAdgAutoFailoverMaxDataLossLimit](#cfn-odb-autonomousdatabase-localadgautofailovermaxdatalosslimit): {{Integer}}
  [LongTermBackupSchedule](#cfn-odb-autonomousdatabase-longtermbackupschedule): {{
    LongTermBackupSchedule}}
  [NcharacterSet](#cfn-odb-autonomousdatabase-ncharacterset): {{String}}
  [OdbNetworkId](#cfn-odb-autonomousdatabase-odbnetworkid): {{String}}
  [OpenMode](#cfn-odb-autonomousdatabase-openmode): {{String}}
  [PermissionLevel](#cfn-odb-autonomousdatabase-permissionlevel): {{String}}
  [PrivateEndpointIp](#cfn-odb-autonomousdatabase-privateendpointip): {{String}}
  [PrivateEndpointLabel](#cfn-odb-autonomousdatabase-privateendpointlabel): {{String}}
  [ResourcePoolLeaderId](#cfn-odb-autonomousdatabase-resourcepoolleaderid): {{String}}
  [ResourcePoolSummary](#cfn-odb-autonomousdatabase-resourcepoolsummary): {{
    ResourcePoolSummary}}
  [ScheduledOperations](#cfn-odb-autonomousdatabase-scheduledoperations): {{
    - ScheduledOperationDetails}}
  [Source](#cfn-odb-autonomousdatabase-source): {{String}}
  [SourceConfiguration](#cfn-odb-autonomousdatabase-sourceconfiguration): {{
    SourceConfiguration}}
  [StandbyAllowlistedIps](#cfn-odb-autonomousdatabase-standbyallowlistedips): {{
    - String}}
  [StandbyAllowlistedIpsSource](#cfn-odb-autonomousdatabase-standbyallowlistedipssource): {{String}}
  [Tags](#cfn-odb-autonomousdatabase-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-odb-autonomousdatabase-properties"></a>

`AdminPasswordSource`  <a name="cfn-odb-autonomousdatabase-adminpasswordsource"></a>
The source of the admin password for an Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `CUSTOMER_MANAGED_AWS_SECRET`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AdminPasswordSourceConfiguration`  <a name="cfn-odb-autonomousdatabase-adminpasswordsourceconfiguration"></a>
The configuration details for the source used to create an Autonomous Database. This is a union, so only one of the following members can be specified.
*Required*: No
*Type*: [AdminPasswordSourceConfiguration](aws-properties-odb-autonomousdatabase-adminpasswordsourceconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AllowlistedIps`  <a name="cfn-odb-autonomousdatabase-allowlistedips"></a>
The list of IP addresses that are allowed to access the Autonomous Database.
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`AutonomousMaintenanceScheduleType`  <a name="cfn-odb-autonomousdatabase-autonomousmaintenancescheduletype"></a>
The maintenance schedule type for the Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `EARLY | REGULAR`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`BackupRetentionPeriodInDays`  <a name="cfn-odb-autonomousdatabase-backupretentionperiodindays"></a>
The retention period, in days, for automatic backups of the Autonomous Database.
*Required*: No
*Type*: Integer
*Minimum*: `1`
*Maximum*: `60`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ByolComputeCountLimit`  <a name="cfn-odb-autonomousdatabase-byolcomputecountlimit"></a>
The maximum number of compute resources that you can allocate to the Autonomous Database under the bring-your-own-license (BYOL) model.
*Required*: No
*Type*: Number
*Minimum*: `2`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CharacterSet`  <a name="cfn-odb-autonomousdatabase-characterset"></a>
The character set of the Autonomous Database.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ComputeCount`  <a name="cfn-odb-autonomousdatabase-computecount"></a>
The compute capacity, in number of Elastic CPUs (ECPUs) or Oracle CPUs (OCPUs), assigned to the Autonomous Database.
*Required*: No
*Type*: Number
*Minimum*: `0`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CpuCoreCount`  <a name="cfn-odb-autonomousdatabase-cpucorecount"></a>
The number of CPU cores allocated to the Autonomous Database.
*Required*: No
*Type*: Integer
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`CustomerContactsToSendToOCI`  <a name="cfn-odb-autonomousdatabase-customercontactstosendtooci"></a>
Property description not available.
*Required*: No
*Type*: Array of [CustomerContact](aws-properties-odb-autonomousdatabase-customercontact.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DatabaseEdition`  <a name="cfn-odb-autonomousdatabase-databaseedition"></a>
The Oracle Database edition of the Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `STANDARD_EDITION | ENTERPRISE_EDITION`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DataStorageSizeInGBs`  <a name="cfn-odb-autonomousdatabase-datastoragesizeingbs"></a>
The size, in gigabytes (GB), of the data volume allocated for the Autonomous Database.
*Required*: No
*Type*: Integer
*Minimum*: `20`
*Maximum*: `393216`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DataStorageSizeInTBs`  <a name="cfn-odb-autonomousdatabase-datastoragesizeintbs"></a>
The size, in terabytes (TB), of the data volume allocated for the Autonomous Database.
*Required*: No
*Type*: Integer
*Minimum*: `1`
*Maximum*: `384`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DbName`  <a name="cfn-odb-autonomousdatabase-dbname"></a>
The name of the Autonomous Database.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `30`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DbToolsDetails`  <a name="cfn-odb-autonomousdatabase-dbtoolsdetails"></a>
The list of database management tools enabled for the Autonomous Database.
*Required*: No
*Type*: Array of [DatabaseTool](aws-properties-odb-autonomousdatabase-databasetool.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DbVersion`  <a name="cfn-odb-autonomousdatabase-dbversion"></a>
The Oracle Database software version of the Autonomous Database.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DbWorkload`  <a name="cfn-odb-autonomousdatabase-dbworkload"></a>
The intended use of the Autonomous Database, such as transaction processing, data warehouse, JSON database, or APEX.
*Required*: No
*Type*: String
*Allowed values*: `OLTP | AJD | APEX | LH`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`DisplayName`  <a name="cfn-odb-autonomousdatabase-displayname"></a>
The user-friendly name of the Autonomous Database.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EncryptionKeyConfiguration`  <a name="cfn-odb-autonomousdatabase-encryptionkeyconfiguration"></a>
The configuration of the encryption key used for an Autonomous Database. This is a union, so only one of the following members can be specified.
*Required*: No
*Type*: [EncryptionKeyConfiguration](aws-properties-odb-autonomousdatabase-encryptionkeyconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EncryptionKeyProvider`  <a name="cfn-odb-autonomousdatabase-encryptionkeyprovider"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `ORACLE_MANAGED | AWS_KMS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsAutoScalingEnabled`  <a name="cfn-odb-autonomousdatabase-isautoscalingenabled"></a>
Indicates whether automatic scaling of the compute resources is enabled for the Autonomous Database.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsAutoScalingForStorageEnabled`  <a name="cfn-odb-autonomousdatabase-isautoscalingforstorageenabled"></a>
Indicates whether automatic scaling of the storage is enabled for the Autonomous Database.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsBackupRetentionLocked`  <a name="cfn-odb-autonomousdatabase-isbackupretentionlocked"></a>
Indicates whether the backup retention period of the Autonomous Database is locked.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsLocalDataGuardEnabled`  <a name="cfn-odb-autonomousdatabase-islocaldataguardenabled"></a>
Indicates whether local Oracle Data Guard is enabled for the Autonomous Database.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsMtlsConnectionRequired`  <a name="cfn-odb-autonomousdatabase-ismtlsconnectionrequired"></a>
Indicates whether mutual TLS (mTLS) authentication is required to connect to the Autonomous Database.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LicenseModel`  <a name="cfn-odb-autonomousdatabase-licensemodel"></a>
The Oracle license model that applies to the Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `BRING_YOUR_OWN_LICENSE | LICENSE_INCLUDED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LocalAdgAutoFailoverMaxDataLossLimit`  <a name="cfn-odb-autonomousdatabase-localadgautofailovermaxdatalosslimit"></a>
The maximum data loss limit, in seconds, for automatic failover to the local Oracle Data Guard standby database.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `3600`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`LongTermBackupSchedule`  <a name="cfn-odb-autonomousdatabase-longtermbackupschedule"></a>
The long-term backup schedule for the Autonomous Database.
*Required*: No
*Type*: [LongTermBackupSchedule](aws-properties-odb-autonomousdatabase-longtermbackupschedule.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`NcharacterSet`  <a name="cfn-odb-autonomousdatabase-ncharacterset"></a>
The national character set of the Autonomous Database.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`OdbNetworkId`  <a name="cfn-odb-autonomousdatabase-odbnetworkid"></a>
The unique identifier of the ODB network associated with the Autonomous Database.
*Required*: No
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`OpenMode`  <a name="cfn-odb-autonomousdatabase-openmode"></a>
The mode in which the Autonomous Database is open, either read-only or read/write.
*Required*: No
*Type*: String
*Allowed values*: `READ_ONLY | READ_WRITE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PermissionLevel`  <a name="cfn-odb-autonomousdatabase-permissionlevel"></a>
The permission level of the Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `RESTRICTED | UNRESTRICTED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PrivateEndpointIp`  <a name="cfn-odb-autonomousdatabase-privateendpointip"></a>
The private endpoint IP address for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PrivateEndpointLabel`  <a name="cfn-odb-autonomousdatabase-privateendpointlabel"></a>
The private endpoint label for the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourcePoolLeaderId`  <a name="cfn-odb-autonomousdatabase-resourcepoolleaderid"></a>
The unique identifier of the resource pool leader Autonomous Database.
*Required*: No
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourcePoolSummary`  <a name="cfn-odb-autonomousdatabase-resourcepoolsummary"></a>
The configuration of the resource pool for the Autonomous Database.
*Required*: No
*Type*: [ResourcePoolSummary](aws-properties-odb-autonomousdatabase-resourcepoolsummary.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ScheduledOperations`  <a name="cfn-odb-autonomousdatabase-scheduledoperations"></a>
The list of scheduled start and stop times for the Autonomous Database.
*Required*: No
*Type*: Array of [ScheduledOperationDetails](aws-properties-odb-autonomousdatabase-scheduledoperationdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Source`  <a name="cfn-odb-autonomousdatabase-source"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `NONE | DATABASE | BACKUP_FROM_ID | BACKUP_FROM_TIMESTAMP | CROSS_REGION_DATAGUARD | CROSS_REGION_DISASTER_RECOVERY | CLONE_TO_REFRESHABLE`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SourceConfiguration`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration"></a>
The configuration details for the source used to create an Autonomous Database. This is a union, so only one of the following members can be specified.
*Required*: No
*Type*: [SourceConfiguration](aws-properties-odb-autonomousdatabase-sourceconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`StandbyAllowlistedIps`  <a name="cfn-odb-autonomousdatabase-standbyallowlistedips"></a>
The list of IP addresses that are allowed to access the standby Autonomous Database.
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StandbyAllowlistedIpsSource`  <a name="cfn-odb-autonomousdatabase-standbyallowlistedipssource"></a>
The source of the allowlisted IP addresses for the standby Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `PRIMARY | SEPARATE | NOT_APPLICABLE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-odb-autonomousdatabase-tags"></a>
Property description not available.
*Required*: No
*Type*: Array of [Tag](aws-properties-odb-autonomousdatabase-tag.md)
*Maximum*: `200`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-odb-autonomousdatabase-return-values"></a>

### Ref
<a name="aws-resource-odb-autonomousdatabase-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-odb-autonomousdatabase-return-values-fn--getatt"></a>

####
<a name="aws-resource-odb-autonomousdatabase-return-values-fn--getatt-fn--getatt"></a>

`ActualUsedDataStorageSizeInTBs`  <a name="ActualUsedDataStorageSizeInTBs-fn::getatt"></a>
The actual amount of data storage currently in use by the Autonomous Database, in TB.

`AllocatedStorageSizeInTBs`  <a name="AllocatedStorageSizeInTBs-fn::getatt"></a>
The amount of storage currently allocated to the Autonomous Database, in TB.

`AutonomousDatabaseArn`  <a name="AutonomousDatabaseArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the Autonomous Database.

`AutonomousDatabaseId`  <a name="AutonomousDatabaseId-fn::getatt"></a>
The unique identifier of the Autonomous Database.

`AvailabilityZone`  <a name="AvailabilityZone-fn::getatt"></a>
The Availability Zone where the Autonomous Database is located.

`AvailabilityZoneId`  <a name="AvailabilityZoneId-fn::getatt"></a>
The unique identifier of the Availability Zone where the Autonomous Database is located.

`ComputeModel`  <a name="ComputeModel-fn::getatt"></a>
The compute model of the Autonomous Database, either ECPU or OCPU.

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The date and time when the Autonomous Database was created.

`DatabaseManagementStatus`  <a name="DatabaseManagementStatus-fn::getatt"></a>
The status of Oracle Database Management for the Autonomous Database.

`DatabaseType`  <a name="DatabaseType-fn::getatt"></a>
The type of the Autonomous Database, either a regular database or a clone.

`DataSafeStatus`  <a name="DataSafeStatus-fn::getatt"></a>
The status of the Oracle Data Safe registration for the Autonomous Database.

`FailedDataRecoveryInSeconds`  <a name="FailedDataRecoveryInSeconds-fn::getatt"></a>
The amount of time, in seconds, that the data in the Autonomous Database is behind the data in the primary database.

`InMemoryAreaInGBs`  <a name="InMemoryAreaInGBs-fn::getatt"></a>
The size of the in-memory area of the Autonomous Database, in GB.

`IsRefreshableClone`  <a name="IsRefreshableClone-fn::getatt"></a>
Indicates whether the Autonomous Database is a refreshable clone.

`IsRemoteDataGuardEnabled`  <a name="IsRemoteDataGuardEnabled-fn::getatt"></a>
Indicates whether remote Oracle Data Guard is enabled for the Autonomous Database.

`LocalDisasterRecoveryType`  <a name="LocalDisasterRecoveryType-fn::getatt"></a>
The type of local disaster recovery configured for the Autonomous Database.

`MemoryPerOracleComputeUnitInGBs`  <a name="MemoryPerOracleComputeUnitInGBs-fn::getatt"></a>
The amount of memory allocated per Oracle Compute Unit, in GB.

`NetServicesArchitecture`  <a name="NetServicesArchitecture-fn::getatt"></a>
The Oracle Net Services architecture of the Autonomous Database, either dedicated or shared.

`Ocid`  <a name="Ocid-fn::getatt"></a>
The Oracle Cloud Identifier (OCID) of the Autonomous Database.

`OciResourceAnchorName`  <a name="OciResourceAnchorName-fn::getatt"></a>
The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with the Autonomous Database.

`OciUrl`  <a name="OciUrl-fn::getatt"></a>
The URL for accessing the OCI console page for the Autonomous Database.

`OdbNetworkArn`  <a name="OdbNetworkArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the ODB network associated with the Autonomous Database.

`OperationsInsightsStatus`  <a name="OperationsInsightsStatus-fn::getatt"></a>
The status of Oracle Operations Insights for the Autonomous Database.

`PeerDbIds`  <a name="PeerDbIds-fn::getatt"></a>
The list of unique identifiers of the peer Autonomous Databases.

`PercentProgress`  <a name="PercentProgress-fn::getatt"></a>
The progress of the current operation on the Autonomous Database, as a percentage.

`PrivateEndpoint`  <a name="PrivateEndpoint-fn::getatt"></a>
The private endpoint for the Autonomous Database.

`RefreshableMode`  <a name="RefreshableMode-fn::getatt"></a>
The refresh mode of the refreshable clone Autonomous Database.

`RefreshableStatus`  <a name="RefreshableStatus-fn::getatt"></a>
The refresh status of the refreshable clone Autonomous Database.

`Role`  <a name="Role-fn::getatt"></a>
The Oracle Data Guard role of the Autonomous Database.

`ServiceConsoleUrl`  <a name="ServiceConsoleUrl-fn::getatt"></a>
The URL for accessing the Oracle service console for the Autonomous Database.

`Status`  <a name="Status-fn::getatt"></a>
The current status of the Autonomous Database.

`StatusReason`  <a name="StatusReason-fn::getatt"></a>
Additional information about the current status of the Autonomous Database, if applicable.

`TotalBackupStorageSizeInGBs`  <a name="TotalBackupStorageSizeInGBs-fn::getatt"></a>
The total amount of backup storage used by the Autonomous Database, in GB.

`UsedDataStorageSizeInGBs`  <a name="UsedDataStorageSizeInGBs-fn::getatt"></a>
The amount of data storage currently in use by the Autonomous Database, in GB.

`UsedDataStorageSizeInTBs`  <a name="UsedDataStorageSizeInTBs-fn::getatt"></a>
The amount of data storage currently in use by the Autonomous Database, in TB.
