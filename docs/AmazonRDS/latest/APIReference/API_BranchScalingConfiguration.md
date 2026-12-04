---
source_url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_BranchScalingConfiguration.html
---

# BranchScalingConfiguration

Specifies the capacity settings of a branch: its maximum capacity in Aurora capacity units (ACUs), and how long it can be idle before it pauses. The minimum capacity of a branch is always 0 ACUs.

## Contents
<a name="API_BranchScalingConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** MaxCapacity **
The maximum capacity of the branch, in Aurora capacity units (ACUs).
Default: 16
The following constraints apply to this parameter:
+ Must be a value from 1 to 64, in steps of 0.5.
+ For a free plan account, must be a value from 1 to 4. The default is 4.
Type: Double
Required: No

 ** SecondsUntilAutoPause **
The number of seconds the branch can be idle before it pauses.
Default: 300 (5 minutes)
Constraints: Must be a value from 300 (5 minutes) to 86400 (24 hours).
Type: Integer
Required: No

## See Also
<a name="API_BranchScalingConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/rds-2014-10-31/BranchScalingConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/rds-2014-10-31/BranchScalingConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/rds-2014-10-31/BranchScalingConfiguration)
