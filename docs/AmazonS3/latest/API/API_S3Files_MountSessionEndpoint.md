---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3Files_MountSessionEndpoint.html
---

# MountSessionEndpoint

Describes a single endpoint that a client can use to mount an S3 File System. An endpoint includes the network address, port, and mount token for the connection.

## Contents
<a name="API_S3Files_MountSessionEndpoint_Contents"></a>

 ** availabilityZoneId **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-availabilityZoneId"></a>
The ID of the Availability Zone in which the endpoint is located.
Type: String
Required: No

 ** ipv4Address **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-ipv4Address"></a>
The IPv4 address to connect to for this endpoint.
Type: String
Length Constraints: Minimum length of 7. Maximum length of 15.
Pattern: `[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}`
Required: No

 ** ipv6Address **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-ipv6Address"></a>
The IPv6 address to connect to for this endpoint.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 39.
Required: No

 ** issuedAt **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-issuedAt"></a>
The time at which this endpoint was issued.
Type: Timestamp
Required: No

 ** mountToken **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-mountToken"></a>
An opaque token that the client presents when it connects to this endpoint to mount the file system. Treat the mount token as a credential and keep it secret.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Required: No

 ** port **   <a name="AmazonS3-Type-S3Files_MountSessionEndpoint-port"></a>
The port to connect to for this endpoint.
Type: Integer
Required: No

## See Also
<a name="API_S3Files_MountSessionEndpoint_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3files-2025-05-05/MountSessionEndpoint)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3files-2025-05-05/MountSessionEndpoint)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3files-2025-05-05/MountSessionEndpoint)
