---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_UpdateRegistryRecord.html
---

# UpdateRegistryRecord

Updates a registry record. The update is asynchronous: the operation returns the record with the `UPDATING` status while the registry processes it. If a GitHub user must first authorize access to the record's skill source, the operation returns the record with the `UPDATE_PENDING_AUTH` status instead. Fields that use update wrappers follow PATCH semantics: omit the field to leave it unchanged.

## Request Syntax
<a name="API_UpdateRegistryRecord_RequestSyntax"></a>

```
PATCH /registries/{{registryId}}/records/{{recordId}} HTTP/1.1
Content-type: application/json

{
   "artifact": {
      "optionalValue": {
         "content": {{blob}},
         "sha256": "{{string}}"
      }
   },
   "customMetadata": {
      "optionalValue": {{JSON value}}
   },
   "description": {
      "optionalValue": "{{string}}"
   },
   "descriptors": {
      "optionalValue": {
         "a2aAgentCard": {
            "optionalValue": {
               "data": {
                  "optionalValue": "{{string}}"
               },
               "dataSchemaVersion": {
                  "optionalValue": "{{string}}"
               },
               "source": {
                  "optionalValue": {
                     "fromUrl": {
                        "credentialProviderConfigurations": [
                           {
                              "credentialProvider": { ... },
                              "credentialProviderType": "{{string}}"
                           }
                        ],
                        "url": "{{string}}"
                     }
                  }
               }
            }
         },
         "agentSkillsDefinition": {
            "optionalValue": {
               "additionalData": {
                  "optionalValue": {
                     "repositoryProvider": {
                        "optionalValue": "{{string}}"
                     },
                     "skillMd": {
                        "optionalValue": {
                           "data": {
                              "optionalValue": "{{string}}"
                           },
                           "dataSchemaVersion": {
                              "optionalValue": "{{string}}"
                           },
                           "source": {
                              "optionalValue": {
                                 "fromUrl": {
                                    "credentialProviderConfigurations": [
                                       {
                                          "credentialProvider": { ... },
                                          "credentialProviderType": "{{string}}"
                                       }
                                    ],
                                    "url": "{{string}}"
                                 }
                              }
                           }
                        }
                     },
                     "skillPackage": {
                        "optionalValue": {
                           "source": {
                              "fromUrl": {
                                 "credentialProviderConfigurations": [
                                    {
                                       "credentialProvider": { ... },
                                       "credentialProviderType": "{{string}}"
                                    }
                                 ],
                                 "url": "{{string}}"
                              }
                           }
                        }
                     },
                     "sourceConfiguration": {
                        "optionalValue": { ... }
                     }
                  }
               },
               "data": {
                  "optionalValue": "{{string}}"
               },
               "dataSchemaVersion": {
                  "optionalValue": "{{string}}"
               }
            }
         },
         "agui": {
            "optionalValue": {
               "source": {
                  "optionalValue": {
                     "fromUrl": {
                        "credentialProviderConfigurations": [
                           {
                              "credentialProvider": { ... },
                              "credentialProviderType": "{{string}}"
                           }
                        ],
                        "url": "{{string}}"
                     }
                  }
               }
            }
         },
         "custom": {
            "optionalValue": {
               "data": {
                  "optionalValue": "{{string}}"
               }
            }
         },
         "http": {
            "optionalValue": {
               "source": {
                  "optionalValue": {
                     "fromUrl": {
                        "credentialProviderConfigurations": [
                           {
                              "credentialProvider": { ... },
                              "credentialProviderType": "{{string}}"
                           }
                        ],
                        "url": "{{string}}"
                     }
                  }
               }
            }
         },
         "mcpServer": {
            "optionalValue": {
               "additionalData": {
                  "optionalValue": {
                     "tools": {
                        "optionalValue": {
                           "data": {
                              "optionalValue": "{{string}}"
                           },
                           "dataSchemaVersion": {
                              "optionalValue": "{{string}}"
                           }
                        }
                     }
                  }
               },
               "data": {
                  "optionalValue": "{{string}}"
               },
               "dataSchemaVersion": {
                  "optionalValue": "{{string}}"
               },
               "source": {
                  "optionalValue": {
                     "fromUrl": {
                        "credentialProviderConfigurations": [
                           {
                              "credentialProvider": { ... },
                              "credentialProviderType": "{{string}}"
                           }
                        ],
                        "url": "{{string}}"
                     }
                  }
               }
            }
         },
         "signatureAgentCard": {
            "optionalValue": {
               "additionalData": {
                  "optionalValue": {
                     "category": {
                        "optionalValue": "{{string}}"
                     }
                  }
               },
               "data": {
                  "optionalValue": "{{string}}"
               },
               "dataSchemaVersion": {
                  "optionalValue": "{{string}}"
               },
               "source": {
                  "optionalValue": {
                     "fromUrl": {
                        "credentialProviderConfigurations": [
                           {
                              "credentialProvider": { ... },
                              "credentialProviderType": "{{string}}"
                           }
                        ],
                        "url": "{{string}}"
                     }
                  }
               }
            }
         }
      }
   },
   "displayName": {
      "optionalValue": "{{string}}"
   },
   "forceAuthentication": {{boolean}},
   "name": "{{string}}",
   "provenance": [
      {
         "relation": "{{string}}",
         "sourceDetails": { ... },
         "sourceId": "{{string}}",
         "sourceType": "{{string}}"
      }
   ],
   "recordType": "{{string}}",
   "recordVersion": "{{string}}",
   "triggerSynchronization": {{boolean}}
}
```

## URI Request Parameters
<a name="API_UpdateRegistryRecord_RequestParameters"></a>

The request uses the following URI parameters.

 ** [recordId](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-uri-recordId"></a>
The identifier of the registry record to update (ARN or ID)
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/)?[a-zA-Z0-9]{12}`
Required: Yes

 ** [registryId](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-uri-registryId"></a>
The identifier of the registry containing the record (ARN or ID)
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}`
Required: Yes

## Request Body
<a name="API_UpdateRegistryRecord_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [artifact](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-artifact"></a>
The change to the record's uploaded skill package. Omit it to keep the current package, specify an empty object to remove an uploaded package, or specify `optionalValue` to upload a new package. An empty object doesn't remove a package that the record synchronizes from a source. To stop that synchronization, remove `skillPackage`. A request that changes `skillMd.data` replaces the record's package with that text, even if you omit this member.
Type: [UpdatedRegistryRecordArtifact](API_UpdatedRegistryRecordArtifact.md) object
Required: No

 ** [customMetadata](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-customMetadata"></a>
The updated custom metadata for the registry record. Values can be strings (maximum 128 characters) or native JSON booleans (`true` or `false`). Omit to leave the existing metadata unchanged. Supply the wrapper with a full replacement set to update, or with a null value to clear all metadata.
Type: [UpdatedCustomMetadataMap](API_UpdatedCustomMetadataMap.md) object
Required: No

 ** [description](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-description"></a>
The updated description of the registry record. Omit to leave the description unchanged; provide an empty wrapper to unset it.
Type: [UpdatedDescription](API_UpdatedDescription.md) object
Required: No

 ** [descriptors](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-descriptors"></a>
The updated typed descriptor content for the registry record. Omit to leave the descriptors unchanged.
Type: [UpdatedDescriptors](API_UpdatedDescriptors.md) object
Required: No

 ** [displayName](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-displayName"></a>
The updated display name of the registry record. Omit to leave the display name unchanged; provide an empty wrapper to unset it.
Type: [UpdatedDisplayName](API_UpdatedDisplayName.md) object
Required: No

 ** [forceAuthentication](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-forceAuthentication"></a>
Specifies whether to ask a GitHub user to authorize access again, even when the current authorization still works, for example to use a different GitHub account. You can use it only together with `triggerSynchronization`, for a GitHub source whose credential provider uses the `AUTHORIZATION_CODE` grant. The new authorization also replaces the one that the same IAM principal's other records in the registry use for the same host, credential provider, scopes, and custom parameters.
Type: Boolean
Required: No

 ** [name](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-name"></a>
The updated name of the registry record. Omit to leave the name unchanged.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*`
Required: No

 ** [provenance](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-provenance"></a>
The provenance lineage re-assertion for the registry record. This field is reserved for the AWS Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected. The source identity of an existing lineage is immutable; a re-assertion may only refresh the source details.
Type: Array of [Provenance](API_Provenance.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1 item.
Required: No

 ** [recordType](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-recordType"></a>
The updated type of the registry record. Omit to leave the record type unchanged.
Type: String
Valid Values: `MCP | AGENT | CUSTOM | SKILL | GATEWAY | WEB_BOT`
Required: No

 ** [recordVersion](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-recordVersion"></a>
The updated version of the registry record. Omit to leave the version unchanged.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9.-]+`
Required: No

 ** [triggerSynchronization](#API_UpdateRegistryRecord_RequestSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-request-triggerSynchronization"></a>
Specifies whether to synchronize the record's descriptor content from its source. For a skill record, the registry reads the stored `skillMd.source` or `skillPackage.source` again, because it doesn't watch the source for changes. For a GitHub source, the operation also returns a new authorization link when one is needed. An update that sets a different skill source starts a synchronization even if you omit this member.
Type: Boolean
Required: No

## Response Syntax
<a name="API_UpdateRegistryRecord_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "authorizationData": { ... },
   "createdAt": "string",
   "createdBy": "string",
   "createdByAutoDetection": boolean,
   "customMetadata": JSON value,
   "customMetadataSchemaComplianceStatus": "string",
   "description": "string",
   "descriptors": {
      "a2aAgentCard": {
         "data": "string",
         "dataSchemaVersion": "string",
         "source": {
            "fromUrl": {
               "credentialProviderConfigurations": [
                  {
                     "credentialProvider": { ... },
                     "credentialProviderType": "string"
                  }
               ],
               "url": "string"
            }
         }
      },
      "agentSkillsDefinition": {
         "additionalData": {
            "repositoryProvider": "string",
            "skillMd": {
               "data": "string",
               "dataSchemaVersion": "string",
               "source": {
                  "fromUrl": {
                     "credentialProviderConfigurations": [
                        {
                           "credentialProvider": { ... },
                           "credentialProviderType": "string"
                        }
                     ],
                     "url": "string"
                  }
               }
            },
            "skillPackage": {
               "source": {
                  "fromUrl": {
                     "credentialProviderConfigurations": [
                        {
                           "credentialProvider": { ... },
                           "credentialProviderType": "string"
                        }
                     ],
                     "url": "string"
                  }
               }
            },
            "sourceConfiguration": { ... }
         },
         "data": "string",
         "dataSchemaVersion": "string"
      },
      "agui": {
         "source": {
            "fromUrl": {
               "credentialProviderConfigurations": [
                  {
                     "credentialProvider": { ... },
                     "credentialProviderType": "string"
                  }
               ],
               "url": "string"
            }
         }
      },
      "custom": {
         "data": "string"
      },
      "http": {
         "source": {
            "fromUrl": {
               "credentialProviderConfigurations": [
                  {
                     "credentialProvider": { ... },
                     "credentialProviderType": "string"
                  }
               ],
               "url": "string"
            }
         }
      },
      "mcpServer": {
         "additionalData": {
            "tools": {
               "data": "string",
               "dataSchemaVersion": "string"
            }
         },
         "data": "string",
         "dataSchemaVersion": "string",
         "source": {
            "fromUrl": {
               "credentialProviderConfigurations": [
                  {
                     "credentialProvider": { ... },
                     "credentialProviderType": "string"
                  }
               ],
               "url": "string"
            }
         }
      },
      "signatureAgentCard": {
         "additionalData": {
            "category": "string"
         },
         "data": "string",
         "dataSchemaVersion": "string",
         "source": {
            "fromUrl": {
               "credentialProviderConfigurations": [
                  {
                     "credentialProvider": { ... },
                     "credentialProviderType": "string"
                  }
               ],
               "url": "string"
            }
         }
      }
   },
   "displayName": "string",
   "name": "string",
   "provenance": [
      {
         "relation": "string",
         "sourceDetails": { ... },
         "sourceId": "string",
         "sourceType": "string"
      }
   ],
   "quarantinedAt": "string",
   "quarantinedBy": "string",
   "quarantineReason": "string",
   "quarantineStatus": "string",
   "recordArn": "string",
   "recordId": "string",
   "recordType": "string",
   "recordVersion": "string",
   "registryArn": "string",
   "status": "string",
   "statusReason": "string",
   "updatedAt": "string"
}
```

## Response Elements
<a name="API_UpdateRegistryRecord_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [authorizationData](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-authorizationData"></a>
The authorization that a GitHub user must complete before the record's synchronization starts. Present only in this response, and only while the status is `UPDATE_PENDING_AUTH`. If the status is `UPDATE_PENDING_AUTH` but this member is absent, call `UpdateRegistryRecord` again with `triggerSynchronization` to get a new authorization link.
Type: [AuthorizationData](API_AuthorizationData.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [createdAt](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-createdAt"></a>
The timestamp when the registry record was created.
Type: Timestamp

 ** [createdBy](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-createdBy"></a>
The ID of the AWS account that created the registry record.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`

 ** [createdByAutoDetection](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-createdByAutoDetection"></a>
Specifies whether the registry record was created by auto-detection. `true` indicates the record was automatically created by the service based on the registry's auto-detection configuration; `false` indicates the record was created through a control-plane API call.
Type: Boolean

 ** [customMetadata](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-customMetadata"></a>
The custom metadata attached to this registry record. Values are strings (maximum 128 characters) or booleans.
Type: JSON value

 ** [customMetadataSchemaComplianceStatus](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-customMetadataSchemaComplianceStatus"></a>
Indicates whether this record's custom metadata conforms to the registry's current schema. This status is computed at read time against the latest schema.
Type: String
Valid Values: `COMPLIANT | NON_COMPLIANT`

 ** [description](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-description"></a>
A description of the registry record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.

 ** [descriptors](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-descriptors"></a>
The typed descriptors that define the content of the registry record.
Type: [Descriptors](API_Descriptors.md) object

 ** [displayName](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-displayName"></a>
The human-readable display name of the registry record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.

 ** [name](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-name"></a>
The name of the registry record. Names are unique within a registry.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9_\-\.\/]*`

 ** [provenance](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-provenance"></a>
The provenance lineage entries for the registry record. Populated for records created by auto-detection; each entry identifies the upstream source that the record was detected from.
Type: Array of [Provenance](API_Provenance.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1 item.

 ** [quarantinedAt](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-quarantinedAt"></a>
The timestamp when the workload was quarantined.
Type: Timestamp

 ** [quarantinedBy](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-quarantinedBy"></a>
The AWS account ID that quarantined the workload.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`

 ** [quarantineReason](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-quarantineReason"></a>
The reason that the account in `quarantinedBy` gave for the quarantine.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.

 ** [quarantineStatus](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-quarantineStatus"></a>
The quarantine status of the workload that the record describes. Absent when the workload is not quarantined.
Type: String
Valid Values: `QUARANTINING | QUARANTINED | UNQUARANTINING`

 ** [recordArn](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-recordArn"></a>
The Amazon Resource Name (ARN) of the registry record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}/record/[a-zA-Z0-9]{12}`

 ** [recordId](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-recordId"></a>
The unique identifier of the registry record.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[a-zA-Z0-9]{12}`

 ** [recordType](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-recordType"></a>
The type of the registry record, such as MCP, AGENT, SKILL, or CUSTOM.
Type: String
Valid Values: `MCP | AGENT | CUSTOM | SKILL | GATEWAY | WEB_BOT`

 ** [recordVersion](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-recordVersion"></a>
The version identifier of the registry record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9.-]+`

 ** [registryArn](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-registryArn"></a>
The Amazon Resource Name (ARN) of the parent registry that owns the record.
Type: String
Length Constraints: Minimum length of 46. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/[a-zA-Z0-9]{12,16}`

 ** [status](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-status"></a>
The lifecycle status of the registry record. `UPDATE_PENDING_AUTH` means that the update waits for a GitHub user to authorize access before the record synchronizes from its GitHub source. For the authorization link, see `authorizationData`.
Type: String
Valid Values: `DRAFT | PENDING_APPROVAL | APPROVED | REJECTED | DEPRECATED | CREATING | UPDATING | CREATE_FAILED | UPDATE_FAILED | CREATE_PENDING_AUTH | UPDATE_PENDING_AUTH`

 ** [statusReason](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-statusReason"></a>
The reason for the current status. Typically populated when the status indicates a failure state.
Type: String

 ** [updatedAt](#API_UpdateRegistryRecord_ResponseSyntax) **   <a name="agentregistrycontrol-UpdateRegistryRecord-response-updatedAt"></a>
The timestamp when the registry record was last updated.
Type: Timestamp

## Errors
<a name="API_UpdateRegistryRecord_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform the requested action.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed due to an unexpected internal error; the caller may retry.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling; the caller may retry after a delay.
HTTP Status Code: 429

 ** ValidationException **
The request failed validation of one or more input fields.
 ** fieldList **
The list of input fields that failed validation.
 ** reason **
The reason the request failed validation.
HTTP Status Code: 400

## See Also
<a name="API_UpdateRegistryRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/agent-registry-control-2025-12-01/UpdateRegistryRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/UpdateRegistryRecord)
