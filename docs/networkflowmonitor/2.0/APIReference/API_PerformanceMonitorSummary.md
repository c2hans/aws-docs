---
source_url: https://docs.aws.amazon.com/networkflowmonitor/2.0/APIReference/API_PerformanceMonitorSummary.html
---

# PerformanceMonitorSummary

A summary of information about a performance monitor, including the ARN, the name, the status, and the resources that it tracks network performance for.

## Contents
<a name="API_PerformanceMonitorSummary_Contents"></a>

 ** monitorArn **   <a name="networkflowmonitor-Type-PerformanceMonitorSummary-monitorArn"></a>
The Amazon Resource Name (ARN) of the performance monitor.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 512.
Pattern: `arn:.*`
Required: Yes

 ** monitorName **   <a name="networkflowmonitor-Type-PerformanceMonitorSummary-monitorName"></a>
The name of the performance monitor.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `[a-zA-Z0-9_.-]+`
Required: Yes

 ** monitorStatus **   <a name="networkflowmonitor-Type-PerformanceMonitorSummary-monitorStatus"></a>
The status of a performance monitor. The status can be one of the following
+  `PENDING`: The performance monitor is in the process of being created.
+  `ACTIVE`: The performance monitor is active.
+  `INACTIVE`: The performance monitor is inactive.
+  `ERROR`: The performance monitor can't be created or updated.
+  `DELETING`: The performance monitor is in the process of being deleted.
Type: String
Valid Values: `PENDING | ACTIVE | INACTIVE | ERROR | DELETING`
Required: Yes

 ** monitorType **   <a name="networkflowmonitor-Type-PerformanceMonitorSummary-monitorType"></a>
The type of resource that you monitor determines the type of the performance monitor.
Type: String
Valid Values: `VPC`
Required: Yes

 ** targets **   <a name="networkflowmonitor-Type-PerformanceMonitorSummary-targets"></a>
The resources that the performance monitor tracks network performance for.
Type: Array of [PerformanceMonitorTarget](API_PerformanceMonitorTarget.md) objects
Required: No

## See Also
<a name="API_PerformanceMonitorSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkflowmonitor-2023-04-19/PerformanceMonitorSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkflowmonitor-2023-04-19/PerformanceMonitorSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkflowmonitor-2023-04-19/PerformanceMonitorSummary)
