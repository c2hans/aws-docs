---
source_url: https://docs.aws.amazon.com/datazone/latest/APIReference/API_AssetOwnershipTransfer.html
---

# AssetOwnershipTransfer

The details of an asset ownership transfer.

## Contents
<a name="API_AssetOwnershipTransfer_Contents"></a>

 ** sourceProjectId **   <a name="datazone-Type-AssetOwnershipTransfer-sourceProjectId"></a>
The ID of the project that owned the asset when the transfer started.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`
Required: Yes

 ** status **   <a name="datazone-Type-AssetOwnershipTransfer-status"></a>
The status of the ownership transfer. Valid values:
+  `IN_PROGRESS` — The transfer is in progress. Requests that change the asset or its listing fail until the transfer completes.
+  `SUCCEEDED` — The transfer completed. The target project owns the asset, its listing, and the subscriptions to the asset.
+  `FAILED` — The transfer didn't complete, and the service rolled back its changes. The source project owns the asset.
Type: String
Valid Values: `IN_PROGRESS | SUCCEEDED | FAILED`
Required: Yes

 ** targetProjectId **   <a name="datazone-Type-AssetOwnershipTransfer-targetProjectId"></a>
The ID of the project that the asset is transferred to.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,36}`
Required: Yes

 ** startedAt **   <a name="datazone-Type-AssetOwnershipTransfer-startedAt"></a>
The timestamp of when the transfer started.
Type: Timestamp
Required: No

 ** updatedAt **   <a name="datazone-Type-AssetOwnershipTransfer-updatedAt"></a>
The timestamp of when the status of the transfer was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_AssetOwnershipTransfer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/datazone-2018-05-10/AssetOwnershipTransfer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/datazone-2018-05-10/AssetOwnershipTransfer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/datazone-2018-05-10/AssetOwnershipTransfer)
