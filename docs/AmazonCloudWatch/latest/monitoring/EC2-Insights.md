---
source_url: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/EC2-Insights.html
---

# EC2 Insights

With Amazon CloudWatch (CloudWatch), you can monitor your Amazon Elastic Compute Cloud (Amazon EC2) instances and the metrics that they publish. You can turn on detailed monitoring, a native Amazon EC2 feature, for an instance. With detailed monitoring, Amazon EC2 sends instance metrics to CloudWatch at a 1-minute frequency instead of the default 5-minute frequency. For instructions on turning detailed monitoring on or off for an instance, see [Manage detailed monitoring for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html) in the *Amazon EC2 User Guide*.

With detailed monitoring enabled, Amazon EC2 can publish additional metrics through *metric categories*, an AWS Regional Amazon EC2 resource. Metric categories can add selected GPU metrics at a 1-minute frequency and CPU utilization at a 10-second frequency.

Amazon EC2 publishes these additional metrics in both CloudWatch Metrics format and OpenTelemetry format, and you can query the OpenTelemetry metrics with PromQL.

**Note**
The GPU metrics are available only on supported accelerated computing Amazon EC2 instance types. If an instance type does not support a selected metric, Amazon EC2 does not publish that metric for the instance. For the GPU metrics and the instance types that support each one, see [Accelerator metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/viewing_metrics_with_cloudwatch.html#accelerator-metrics) in the *Amazon EC2 User Guide*.
