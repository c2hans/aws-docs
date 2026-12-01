---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_CloudFunctionConfiguration.html
---

# CloudFunctionConfiguration

Container for specifying the AWS Lambda notification configuration.

## Contents
<a name="API_CloudFunctionConfiguration_Contents"></a>

 ** CloudFunction **   <a name="AmazonS3-Type-CloudFunctionConfiguration-CloudFunction"></a>
Lambda cloud function ARN that Amazon S3 can invoke when it detects events of the specified type.
Type: String
Required: No

 ** Event **   <a name="AmazonS3-Type-CloudFunctionConfiguration-Event"></a>
 *This member has been deprecated.*
The bucket event for which to send notifications.
Type: String
Valid Values: `s3:ReducedRedundancyLostObject | s3:ObjectCreated:* | s3:ObjectCreated:Put | s3:ObjectCreated:Post | s3:ObjectCreated:Copy | s3:ObjectCreated:CompleteMultipartUpload | s3:ObjectRemoved:* | s3:ObjectRemoved:Delete | s3:ObjectRemoved:DeleteMarkerCreated | s3:ObjectRestore:* | s3:ObjectRestore:Post | s3:ObjectRestore:Completed | s3:Replication:* | s3:Replication:OperationFailedReplication | s3:Replication:OperationNotTracked | s3:Replication:OperationMissedThreshold | s3:Replication:OperationReplicatedAfterThreshold | s3:ObjectRestore:Delete | s3:LifecycleTransition | s3:IntelligentTiering | s3:ObjectAcl:Put | s3:LifecycleExpiration:* | s3:LifecycleExpiration:Delete | s3:LifecycleExpiration:DeleteMarkerCreated | s3:ObjectTagging:* | s3:ObjectTagging:Put | s3:ObjectTagging:Delete | s3:ObjectAnnotation:* | s3:ObjectAnnotation:Put | s3:ObjectAnnotation:Delete | s3:ObjectRetention:Put | s3:MultipartUpload:* | s3:MultipartUpload:PartUploaded | s3:MultipartUpload:PartCopied | s3:MultipartUpload:Aborted`
Required: No

 ** Events **   <a name="AmazonS3-Type-CloudFunctionConfiguration-Events"></a>
Bucket events for which to send notifications.
Type: Array of strings
Valid Values: `s3:ReducedRedundancyLostObject | s3:ObjectCreated:* | s3:ObjectCreated:Put | s3:ObjectCreated:Post | s3:ObjectCreated:Copy | s3:ObjectCreated:CompleteMultipartUpload | s3:ObjectRemoved:* | s3:ObjectRemoved:Delete | s3:ObjectRemoved:DeleteMarkerCreated | s3:ObjectRestore:* | s3:ObjectRestore:Post | s3:ObjectRestore:Completed | s3:Replication:* | s3:Replication:OperationFailedReplication | s3:Replication:OperationNotTracked | s3:Replication:OperationMissedThreshold | s3:Replication:OperationReplicatedAfterThreshold | s3:ObjectRestore:Delete | s3:LifecycleTransition | s3:IntelligentTiering | s3:ObjectAcl:Put | s3:LifecycleExpiration:* | s3:LifecycleExpiration:Delete | s3:LifecycleExpiration:DeleteMarkerCreated | s3:ObjectTagging:* | s3:ObjectTagging:Put | s3:ObjectTagging:Delete | s3:ObjectAnnotation:* | s3:ObjectAnnotation:Put | s3:ObjectAnnotation:Delete | s3:ObjectRetention:Put | s3:MultipartUpload:* | s3:MultipartUpload:PartUploaded | s3:MultipartUpload:PartCopied | s3:MultipartUpload:Aborted`
Required: No

 ** Id **   <a name="AmazonS3-Type-CloudFunctionConfiguration-Id"></a>
An optional unique identifier for configurations in a notification configuration. If you don't provide one, Amazon S3 will assign an ID.
Type: String
Required: No

 ** InvocationRole **   <a name="AmazonS3-Type-CloudFunctionConfiguration-InvocationRole"></a>
The role supporting the invocation of the Lambda function
Type: String
Required: No

## See Also
<a name="API_CloudFunctionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3-2006-03-01/CloudFunctionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3-2006-03-01/CloudFunctionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3-2006-03-01/CloudFunctionConfiguration)
