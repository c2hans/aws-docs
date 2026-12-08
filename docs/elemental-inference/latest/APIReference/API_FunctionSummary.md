---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FunctionSummary.html
---

# FunctionSummary

Contains identifying and configuration details for a function, including its name, target, status, and derived media context.

## Contents
<a name="API_FunctionSummary_Contents"></a>

 ** arn **   <a name="elementalinference-Type-FunctionSummary-arn"></a>
The ARN of the function.
Type: String
Required: Yes

 ** id **   <a name="elementalinference-Type-FunctionSummary-id"></a>
The ID of the function.
Type: String
Pattern: `[a-z0-9]{19}`
Required: Yes

 ** name **   <a name="elementalinference-Type-FunctionSummary-name"></a>
The name of the function.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: Yes

 ** status **   <a name="elementalinference-Type-FunctionSummary-status"></a>
The status of the function.
Type: String
Valid Values: `CREATING | AVAILABLE | REFERENCED | DELETING | DELETED`
Required: Yes

 ** contextTypes **   <a name="elementalinference-Type-FunctionSummary-contextTypes"></a>
The kinds of media context that this function uses. Elemental Inference derives this field from the media paths that the request expression references; you can't set it. An empty list means that the expression references no media, so Elemental Inference supplies none at run time.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Valid Values: `FRAMES | SUBTITLES | CONTEXTUAL_METADATA | CLIP_METADATA`
Required: No

 ** description **   <a name="elementalinference-Type-FunctionSummary-description"></a>
The description of the function.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`
Required: No

 ** target **   <a name="elementalinference-Type-FunctionSummary-target"></a>
The destination for the request that the function builds.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_FunctionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FunctionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FunctionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FunctionSummary)
