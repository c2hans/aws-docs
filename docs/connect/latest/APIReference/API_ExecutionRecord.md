---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_ExecutionRecord.html
---

# ExecutionRecord

Contains information about a test case execution record.

## Contents
<a name="API_ExecutionRecord_Contents"></a>

 ** ObservationId **   <a name="connect-Type-ExecutionRecord-ObservationId"></a>
The identifier of the execution record.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** Record **   <a name="connect-Type-ExecutionRecord-Record"></a>
The details of the executed record.
Type: String
Required: No

 ** RecordType **   <a name="connect-Type-ExecutionRecord-RecordType"></a>
The type of the execution record. Valid values:
+  `INITIATION` - The test case execution was requested. If the execution couldn't start, the record includes an error message.
+  `EXECUTION_START` - The test case execution started.
+  `OBSERVATION` - An observation in the test case was evaluated.
+  `MESSAGE` - A message was exchanged during the test, such as a turn between the synthetic customer and your flow.
+  `COMPLETION` - The test case execution ended. This includes executions that passed, failed, timed out, or were stopped. The record includes the final status.
Type: String
Valid Values: `INITIATION | EXECUTION_START | OBSERVATION | COMPLETION | MESSAGE`
Required: No

 ** Status **   <a name="connect-Type-ExecutionRecord-Status"></a>
The status of the action execution.
Type: String
Valid Values: `PASSED | FAILED | IN_PROGRESS | STOPPED`
Required: No

 ** Timestamp **   <a name="connect-Type-ExecutionRecord-Timestamp"></a>
The timestamp when the action was executed.
Type: Timestamp
Required: No

## See Also
<a name="API_ExecutionRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/connect-2017-08-08/ExecutionRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/connect-2017-08-08/ExecutionRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/connect-2017-08-08/ExecutionRecord)
