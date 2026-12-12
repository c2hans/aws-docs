---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-dsql-cluster.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Cluster

The `AWS::DSQL::Cluster` resource specifies an cluster. You can use this resource to create, modify, and manage clusters.

This resource supports both single-Region clusters and multi-Region clusters through the `MultiRegionProperties` parameter.

**Note**
Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters.

**Important**
The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.
Deleting a cluster whose `RecoveryPeriodInDays` is greater than 0, for example by deleting the stack, doesn't remove the cluster right away. The cluster goes to `DELETED` status and remains available through the Aurora DSQL API until its recovery period ends. For details, see `RecoveryPeriodInDays`.

 **Required permissions**

To create a cluster, you need the following IAM permissions. Some are required only when you specify the related property.

dsql:CreateCluster
Required to create a cluster.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:TagResource
Permission to add tags to a resource.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:PutMultiRegionProperties
Permission to configure multi-Region properties for a cluster.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:AddPeerCluster
When specifying `multiRegionProperties.clusters`, permission to add peer clusters.
Resources:
+ Local cluster: `arn:aws:dsql:region:account-id:cluster/*`
+ Each peer cluster: exact ARN of each specified peer cluster

dsql:PutWitnessRegion
When specifying `multiRegionProperties.witnessRegion`, permission to set a witness Region. This permission is checked both in the cluster Region and in the witness Region.
Resources: `arn:aws:dsql:region:account-id:cluster/*`
Condition Keys: `dsql:WitnessRegion` (matching the specified witness region)

kms:CreateGrant
When specifying `KmsEncryptionKey`, permission to create grants on the AWS Key Management Service (AWS KMS) key.
Resources: ARN of the specified KMS key

kms:DescribeKey
When specifying `KmsEncryptionKey`, permission to retrieve detailed information about the KMS key.
Resources: ARN of the specified KMS key

dsql:CreateClusterFromSource
When specifying `Source`, permission to create a cluster from the source cluster's data. For a multi-Region restore, each Region checks this permission on the source cluster in that Region.
Resources: ARN of the source cluster

dsql:UpdateClusterRecoveryConfiguration
When specifying `RecoveryPeriodInDays`, permission to set a cluster's recovery period.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:PutClusterPolicy
When specifying `PolicyDocument`, permission to attach the resource-based policy. Also required when specifying `Source` if the source cluster has a resource-based policy, even when you omit `PolicyDocument`.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:DeleteClusterPolicy
When specifying `Source` without `PolicyDocument`, permission to remove the resource-based policy that the new cluster copies from the source cluster.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

dsql:UntagResource
When specifying `Source`, permission to remove the tags that the new cluster copies from the source cluster and that the template doesn't declare.
Resources: `arn:aws:dsql:region:account-id:cluster/*`

## Syntax
<a name="aws-resource-dsql-cluster-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-dsql-cluster-syntax.json"></a>

```json
{
  "Type" : "AWS::DSQL::Cluster",
  "Properties" : {
      "[DeletionProtectionEnabled](#cfn-dsql-cluster-deletionprotectionenabled)" : {{Boolean}},
      "[KmsEncryptionKey](#cfn-dsql-cluster-kmsencryptionkey)" : {{String}},
      "[MetricGroups](#cfn-dsql-cluster-metricgroups)" : {{[ MetricGroup, ... ]}},
      "[MultiRegionProperties](#cfn-dsql-cluster-multiregionproperties)" : {{MultiRegionProperties}},
      "[PolicyDocument](#cfn-dsql-cluster-policydocument)" : {{String}},
      "[RecoveryPeriodInDays](#cfn-dsql-cluster-recoveryperiodindays)" : {{Integer}},
      "[Source](#cfn-dsql-cluster-source)" : {{Source}},
      "[Tags](#cfn-dsql-cluster-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-dsql-cluster-syntax.yaml"></a>

```yaml
Type: AWS::DSQL::Cluster
Properties:
  [DeletionProtectionEnabled](#cfn-dsql-cluster-deletionprotectionenabled): {{Boolean}}
  [KmsEncryptionKey](#cfn-dsql-cluster-kmsencryptionkey): {{String}}
  [MetricGroups](#cfn-dsql-cluster-metricgroups): {{
    - MetricGroup}}
  [MultiRegionProperties](#cfn-dsql-cluster-multiregionproperties): {{
    MultiRegionProperties}}
  [PolicyDocument](#cfn-dsql-cluster-policydocument): {{String}}
  [RecoveryPeriodInDays](#cfn-dsql-cluster-recoveryperiodindays): {{Integer}}
  [Source](#cfn-dsql-cluster-source): {{
    Source}}
  [Tags](#cfn-dsql-cluster-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-dsql-cluster-properties"></a>

`DeletionProtectionEnabled`  <a name="cfn-dsql-cluster-deletionprotectionenabled"></a>
Whether deletion protection is enabled on this cluster.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`KmsEncryptionKey`  <a name="cfn-dsql-cluster-kmsencryptionkey"></a>
The identifier of the AWS Key Management Service (AWS KMS) key to use for encrypting the cluster. You can specify the KMS key using any of the following:
+ Key ID: A unique identifier for the key (for example, `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`)
+ Key ARN: The Amazon Resource Name (ARN) of the key (for example, `arn:aws:kms:aa-example-1:111122223333:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`)
+ Alias name: A display name for the key (for example, `alias/my-key`)
+ Alias ARN: The ARN of the key alias (for example, `arn:aws:kms:aa-example-1:111122223333:alias/my-key`)
If you don't specify a value, the service uses `AWS_OWNED_KEY` by default.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MetricGroups`  <a name="cfn-dsql-cluster-metricgroups"></a>
The advanced monitoring metric groups to enable on the cluster.
*Required*: No
*Type*: Array of [MetricGroup](aws-properties-dsql-cluster-metricgroup.md)
*Maximum*: `20`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MultiRegionProperties`  <a name="cfn-dsql-cluster-multiregionproperties"></a>
Defines the structure for multi-Region cluster configurations, containing the witness Region and peered cluster settings.
*Required*: No
*Type*: [MultiRegionProperties](aws-properties-dsql-cluster-multiregionproperties.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`PolicyDocument`  <a name="cfn-dsql-cluster-policydocument"></a>
A resource-based policy document in JSON format. Length constraints: Minimum length of 1. Maximum length of 20480 characters (approximately 20KB).
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RecoveryPeriodInDays`  <a name="cfn-dsql-cluster-recoveryperiodindays"></a>
The number of days back that you can restore the cluster to, from 0 to 35. A value of 0 turns off point-in-time recovery. The period starts when you turn on point-in-time recovery, so the full period is available only after that many days.
When you change the recovery period of an existing cluster:
+ A shorter period takes effect immediately. You can no longer restore the cluster to points older than the new period.
+ A longer period doesn't extend the window back in time. The earliest point that you can restore to stays the same, and the window grows as time passes until it covers the new period.
If you omit this property, the recovery period is 0, which turns off point-in-time recovery. This includes a cluster that you create from a `Source`, and a cluster whose template no longer declares this property.
If a cluster's recovery period is greater than 0, deleting the cluster doesn't remove it right away. This applies when you delete the stack or remove the resource from the template. The cluster's status changes to `DELETED`, and CloudFormation reports the delete as complete. Until the time in the cluster's `recoverableUntil` field, you can still find the cluster and restore from it through the Aurora DSQL API:
+ `GetCluster` and `ListClusters` return the cluster when you set `includeDeleted` to `true`.
+ You can create a cluster from its data by specifying it in `Source`.
To remove a cluster without keeping it in `DELETED` status, set `RecoveryPeriodInDays` to 0 before you delete it.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `35`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Source`  <a name="cfn-dsql-cluster-source"></a>
Specifies a source cluster and a point in its history. CloudFormation creates this cluster from the data that the source cluster held at that point.
The new cluster gets only the settings that the template declares. Each setting that you omit gets the value that a new cluster gets, not the source cluster's value. For example, the cluster has no resource-based policy unless you specify `PolicyDocument`.
If you omit `PolicyDocument`, the restore copies the source cluster's resource-based policy before CloudFormation removes it, so the copied policy must meet the rules in [Resource-based policies on restored clusters](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/point-in-time-recovery.html#pitr-resource-based-policy). If it doesn't, CloudFormation can't create the cluster. To avoid this, specify `PolicyDocument`.
The point in `Target` must be within the source cluster's recovery period, which moves forward with time. After the point falls outside it, the template can't create the cluster again, for example in a new stack. An existing stack isn't affected, because CloudFormation uses `Source` only when it creates the cluster.
To restore a multi-Region cluster, the source must be a multi-Region cluster. Create a cluster in each Region from the source cluster in that Region, with the same `Target` in both Regions. Then peer the two clusters through `MultiRegionProperties`, as you do for a new multi-Region cluster. To create a single-Region cluster from one cluster of a multi-Region source, omit `MultiRegionProperties`.
The multi-Region restore starts after the two clusters peer. CloudFormation completes the stacks before the restore finishes and doesn't report its result. When the restore finishes, both clusters are `ACTIVE`. If the two Regions specify different source clusters or points in time, or only one of them specifies `Source`, both clusters change to `FAILED` status when they peer. After you peer the clusters, check the status of each cluster.
*Required*: No
*Type*: [Source](aws-properties-dsql-cluster-source.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-dsql-cluster-tags"></a>
A map of key and value pairs this cluster is tagged with.
*Required*: No
*Type*: Array of [Tag](aws-properties-dsql-cluster-tag.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-dsql-cluster-return-values"></a>

### Ref
<a name="aws-resource-dsql-cluster-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the cluster identifier.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-dsql-cluster-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

The following attributes are available for the `AWS::DSQL::Cluster` resource:

EncryptionDetails
The encryption configuration details for the cluster.
EncryptionStatus
The status of encryption for the cluster.
EncryptionType
The type of encryption that protects data in the cluster.
KmsKeyArn
The Amazon Resource Name (ARN) of the KMS key that encrypts data in the cluster.

####
<a name="aws-resource-dsql-cluster-return-values-fn--getatt-fn--getatt"></a>

`CreationTime`  <a name="CreationTime-fn::getatt"></a>
The time when Aurora DSQL created the cluster.

`Endpoint`  <a name="Endpoint-fn::getatt"></a>
The connection endpoint for the created cluster.

`Identifier`  <a name="Identifier-fn::getatt"></a>
The unique identifier assigned to the cluster upon creation.

`PolicyVersion`  <a name="PolicyVersion-fn::getatt"></a>
Property description not available.

`ResourceArn`  <a name="ResourceArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the cluster.

`Status`  <a name="Status-fn::getatt"></a>
The current status of the cluster. Possible values include: CREATING, ACTIVE, DELETING, FAILED.
The cluster can have two additional status values when working with multi-Region clusters:
`PENDING_SETUP`—Indicates the cluster is being configured
`PENDING_DELETE`—Indicates the cluster is being deleted
**Note:** These status values only appear for multi-Region cluster operations.

`VpcEndpoint`  <a name="VpcEndpoint-fn::getatt"></a>
Property description not available.

`VpcEndpointServiceName`  <a name="VpcEndpointServiceName-fn::getatt"></a>
The name of the virtual private cloud (VPC) endpoint service that provides access to your cluster. Use this endpoint to establish a private connection between your VPC and the cluster.

## Examples
<a name="aws-resource-dsql-cluster--examples"></a>

The following examples turn on point-in-time recovery for a cluster, and restore a single-Region and a multi-Region cluster to a point in time.

**Topics**
+ [Turn on point-in-time recovery](#aws-resource-dsql-cluster--examples--Turn_on_point-in-time_recovery)
+ [Restore a cluster to a point in time](#aws-resource-dsql-cluster--examples--Restore_a_cluster_to_a_point_in_time)
+ [Restore a multi-Region cluster to a point in time](#aws-resource-dsql-cluster--examples--Restore_a_multi-Region_cluster_to_a_point_in_time)

### Turn on point-in-time recovery
<a name="aws-resource-dsql-cluster--examples--Turn_on_point-in-time_recovery"></a>

The following example creates a cluster with a 14-day recovery period. You can restore the cluster to any point since its creation, and after 14 days, to any point in the last 14 days. To find the earliest point that you can restore to, use `recoveryDetails.earliestRecoverableTime` from `GetCluster`.

#### JSON
<a name="aws-resource-dsql-cluster--examples--Turn_on_point-in-time_recovery--json"></a>

```json
{
  "Resources": {
    "Cluster": {
      "Type": "AWS::DSQL::Cluster",
      "Properties": {
        "DeletionProtectionEnabled": true,
        "RecoveryPeriodInDays": 14
      }
    }
  }
}
```

#### YAML
<a name="aws-resource-dsql-cluster--examples--Turn_on_point-in-time_recovery--yaml"></a>

```yaml
Resources:
  Cluster:
    Type: AWS::DSQL::Cluster
    Properties:
      DeletionProtectionEnabled: true
      RecoveryPeriodInDays: 14
```

### Restore a cluster to a point in time
<a name="aws-resource-dsql-cluster--examples--Restore_a_cluster_to_a_point_in_time"></a>

The new cluster gets the settings that the template declares: a 14-day recovery period and the `Purpose` tag. It doesn't get the source cluster's recovery period, policy, or tags. Keep `Source` in the template after you create the stack. If you remove it, CloudFormation replaces the cluster.

The following example creates a cluster from the data that the source cluster held at the time in the `RestoreTime` parameter:

#### JSON
<a name="aws-resource-dsql-cluster--examples--Restore_a_cluster_to_a_point_in_time--json"></a>

```json
{
  "Parameters": {
    "SourceClusterIdentifier": {
      "Type": "String",
      "Description": "The ID or ARN of the cluster to restore from."
    },
    "RestoreTime": {
      "Type": "String",
      "Description": "The point to restore, in RFC 3339 format, for example 2026-06-13T18:30:00Z."
    }
  },
  "Resources": {
    "RestoredCluster": {
      "Type": "AWS::DSQL::Cluster",
      "Properties": {
        "DeletionProtectionEnabled": true,
        "RecoveryPeriodInDays": 14,
        "Source": {
          "PointInTime": {
            "SourceClusterIdentifier": {
              "Ref": "SourceClusterIdentifier"
            },
            "Target": {
              "Timestamp": {
                "Ref": "RestoreTime"
              }
            }
          }
        },
        "Tags": [
          {
            "Key": "Purpose",
            "Value": "restored"
          }
        ]
      }
    }
  },
  "Outputs": {
    "RestoredClusterIdentifier": {
      "Value": {
        "Ref": "RestoredCluster"
      }
    }
  }
}
```

#### YAML
<a name="aws-resource-dsql-cluster--examples--Restore_a_cluster_to_a_point_in_time--yaml"></a>

```yaml
Parameters:
  SourceClusterIdentifier:
    Type: String
    Description: The ID or ARN of the cluster to restore from.
  RestoreTime:
    Type: String
    Description: The point to restore, in RFC 3339 format, for example 2026-06-13T18:30:00Z.
Resources:
  RestoredCluster:
    Type: AWS::DSQL::Cluster
    Properties:
      DeletionProtectionEnabled: true
      RecoveryPeriodInDays: 14
      Source:
        PointInTime:
          SourceClusterIdentifier: !Ref SourceClusterIdentifier
          Target:
            Timestamp: !Ref RestoreTime
      Tags:
        - Key: Purpose
          Value: restored
Outputs:
  RestoredClusterIdentifier:
    Value: !Ref RestoredCluster
```

### Restore a multi-Region cluster to a point in time
<a name="aws-resource-dsql-cluster--examples--Restore_a_multi-Region_cluster_to_a_point_in_time"></a>

The following example creates one cluster of a multi-Region cluster from the data that a multi-Region source cluster held at the time in the `RestoreTime` parameter. Create a stack from the template in each of the two Regions, with the same `RestoreTime` and `WitnessRegion`:

1. In the first Region, create the stack with the source cluster in that Region, and leave `PeerClusterArn` empty.

1. In the second Region, create the stack with the source cluster in that Region, and set `PeerClusterArn` to the `RestoredClusterArn` output of the first stack.

1. Update the first stack, and set `PeerClusterArn` to the `RestoredClusterArn` output of the second stack. The restore starts when the clusters peer. When it finishes, both clusters are `ACTIVE`.

#### JSON
<a name="aws-resource-dsql-cluster--examples--Restore_a_multi-Region_cluster_to_a_point_in_time--json"></a>

```json
{
  "Parameters": {
    "SourceClusterIdentifier": {
      "Type": "String",
      "Description": "The ID or ARN of the source cluster in this Region."
    },
    "RestoreTime": {
      "Type": "String",
      "Description": "The point to restore, in RFC 3339 format. Use the same value in both Regions."
    },
    "WitnessRegion": {
      "Type": "String",
      "Description": "The witness Region of the new multi-Region cluster."
    },
    "PeerClusterArn": {
      "Type": "String",
      "Default": "",
      "Description": "The ARN of the new cluster in the other Region. Leave it empty when you create the first stack."
    }
  },
  "Conditions": {
    "HasPeerCluster": {
      "Fn::Not": [
        {
          "Fn::Equals": [
            {
              "Ref": "PeerClusterArn"
            },
            ""
          ]
        }
      ]
    }
  },
  "Resources": {
    "RestoredCluster": {
      "Type": "AWS::DSQL::Cluster",
      "Properties": {
        "DeletionProtectionEnabled": true,
        "Source": {
          "PointInTime": {
            "SourceClusterIdentifier": {
              "Ref": "SourceClusterIdentifier"
            },
            "Target": {
              "Timestamp": {
                "Ref": "RestoreTime"
              }
            }
          }
        },
        "MultiRegionProperties": {
          "WitnessRegion": {
            "Ref": "WitnessRegion"
          },
          "Clusters": {
            "Fn::If": [
              "HasPeerCluster",
              [
                {
                  "Ref": "PeerClusterArn"
                }
              ],
              {
                "Ref": "AWS::NoValue"
              }
            ]
          }
        }
      }
    }
  },
  "Outputs": {
    "RestoredClusterArn": {
      "Value": {
        "Fn::GetAtt": [
          "RestoredCluster",
          "ResourceArn"
        ]
      }
    }
  }
}
```

#### YAML
<a name="aws-resource-dsql-cluster--examples--Restore_a_multi-Region_cluster_to_a_point_in_time--yaml"></a>

```yaml
Parameters:
  SourceClusterIdentifier:
    Type: String
    Description: The ID or ARN of the source cluster in this Region.
  RestoreTime:
    Type: String
    Description: The point to restore, in RFC 3339 format. Use the same value in both Regions.
  WitnessRegion:
    Type: String
    Description: The witness Region of the new multi-Region cluster.
  PeerClusterArn:
    Type: String
    Default: ''
    Description: The ARN of the new cluster in the other Region. Leave it empty when you create the first stack.
Conditions:
  HasPeerCluster: !Not [!Equals [!Ref PeerClusterArn, '']]
Resources:
  RestoredCluster:
    Type: AWS::DSQL::Cluster
    Properties:
      DeletionProtectionEnabled: true
      Source:
        PointInTime:
          SourceClusterIdentifier: !Ref SourceClusterIdentifier
          Target:
            Timestamp: !Ref RestoreTime
      MultiRegionProperties:
        WitnessRegion: !Ref WitnessRegion
        Clusters: !If
          - HasPeerCluster
          - - !Ref PeerClusterArn
          - !Ref AWS::NoValue
Outputs:
  RestoredClusterArn:
    Value: !GetAtt RestoredCluster.ResourceArn
```

## See also
<a name="aws-resource-dsql-cluster--seealso"></a>

 See [ API reference](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/CHAP_api_reference.html) for a full list of API operations to manage your resources in Aurora DSQL.

 See [MultiRegionProperties](https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/API_MultiRegionProperties.html) for the data structure used for multi-Region clusters.

 See [Configuring multi-Region clusters using CloudFormation](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/mr-cluster-setup.html) to create multi-Region clusters using this CloudFormation resource.

 For more information about encryption options and using customer managed KMS keys, see [Data encryption for Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/data-encryption.html).

 For more information about point-in-time recovery, see [Point-in-time recovery for Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/point-in-time-recovery.html).
