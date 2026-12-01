---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_BlockServiceActionDefinition.html
---

# BlockServiceActionDefinition

The block service action definition details. A `BLOCK_SERVICE` action blocks new requests to the specified service when the action runs. You can use this action only with a `COST` budget whose metric is `PublicOnDemandCost` or `EstimatedContractedCost`.

## Contents
<a name="API_budgets_BlockServiceActionDefinition_Contents"></a>

 ** Service **   <a name="awscostmanagement-Type-budgets_BlockServiceActionDefinition-Service"></a>
The service to block.
Type: String
Valid Values: `BEDROCK`
Required: Yes

## See Also
<a name="API_budgets_BlockServiceActionDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/budgets-2016-10-20/BlockServiceActionDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/budgets-2016-10-20/BlockServiceActionDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/budgets-2016-10-20/BlockServiceActionDefinition)
