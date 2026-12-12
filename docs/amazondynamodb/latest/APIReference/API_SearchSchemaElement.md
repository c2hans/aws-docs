---
source_url: https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_SearchSchemaElement.html
---

# SearchSchemaElement

An element in the search schema of a vector index.

## Contents
<a name="API_SearchSchemaElement_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AttributeName **   <a name="DDB-Type-SearchSchemaElement-AttributeName"></a>
The name of the attribute. This attribute must also be declared in the table's `AttributeDefinitions`.
Type: String
Length Constraints: Maximum length of 65535.
Required: Yes

 ** SearchSchemaElementType **   <a name="DDB-Type-SearchSchemaElement-SearchSchemaElementType"></a>
The role of the attribute in the search schema. Valid values:
+  `HASH` - A partition key that partitions the vector index for independent scaling. When specified, you must provide this attribute's value in the `SearchConditionExpression`, using the equality operator (`=`) and joined to the rest of the expression with `AND`.
+  `INLINE_FILTER` - An attribute projected into the vector index for filtering at the storage layer during search. Inline filters are optional in the `SearchConditionExpression`. Inline filters support the following operators:
  +  `=` - Matches items whose attribute equals the value.
  +  `<>` - Matches items whose attribute does not equal the value, including items that do not have the attribute.
  +  `IN` - Matches items whose attribute equals any value in a list.
  +  `<`, `<=`, `>`, `>=`, and `BETWEEN` - Matches items whose attribute falls within a range. Number attributes only.
  + The `attribute_exists` and `attribute_not_exists` functions, and the `AND`, `OR`, and `NOT` logical operators. For the full rules, see `SearchConditionExpression` in `SearchVectors`.
Type: String
Valid Values: `HASH | INLINE_FILTER`
Required: Yes

## See Also
<a name="API_SearchSchemaElement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/dynamodb-2012-08-10/SearchSchemaElement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/dynamodb-2012-08-10/SearchSchemaElement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/dynamodb-2012-08-10/SearchSchemaElement)
