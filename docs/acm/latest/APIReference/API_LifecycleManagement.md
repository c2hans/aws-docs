---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_LifecycleManagement.html
---

# LifecycleManagement

Turns certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. To turn them on, inventory `Status` must be `ENABLED`. For more information, see [Manage certificates across your organization](https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-actions.html).

## Contents
<a name="API_LifecycleManagement_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Status **   <a name="ACM-Type-LifecycleManagement-Status"></a>
Specifies whether certificate actions for organizations are on.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

## See Also
<a name="API_LifecycleManagement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/LifecycleManagement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/LifecycleManagement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/LifecycleManagement)
