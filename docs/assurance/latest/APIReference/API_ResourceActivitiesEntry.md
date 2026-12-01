---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_ResourceActivitiesEntry.html
---

# ResourceActivitiesEntry

One query result. The field that's set shows how the result is grouped.

## Contents
<a name="API_ResourceActivitiesEntry_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** actionDetail **   <a name="assurance-Type-ResourceActivitiesEntry-actionDetail"></a>
The calls that the agent made to one API action.
Type: [ActionCallDetail](API_ActionCallDetail.md) object
Required: No

 ** resourceDetail **   <a name="assurance-Type-ResourceActivitiesEntry-resourceDetail"></a>
The calls that the agent made to one resource.
Type: [ResourceCallDetail](API_ResourceCallDetail.md) object
Required: No

 ** sessionDetail **   <a name="assurance-Type-ResourceActivitiesEntry-sessionDetail"></a>
An agent session in the time range of the query.
Type: [SessionDetail](API_SessionDetail.md) object
Required: No

## See Also
<a name="API_ResourceActivitiesEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/ResourceActivitiesEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/ResourceActivitiesEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/ResourceActivitiesEntry)
