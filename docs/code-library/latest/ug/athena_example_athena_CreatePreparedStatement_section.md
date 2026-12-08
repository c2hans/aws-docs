---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/athena_example_athena_CreatePreparedStatement_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Use `CreatePreparedStatement` with an AWS SDK

The following code example shows how to use `CreatePreparedStatement`.

------
#### [ Java ]

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
    /**
     * Creates a prepared statement in a workgroup.
     *
     * @param statementName the name of the prepared statement
     * @param queryStatement the parameterized SQL
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with the CreatePreparedStatementResponse
     */
    public CompletableFuture<CreatePreparedStatementResponse> createPreparedStatementAsync(
            String statementName, String queryStatement, String workGroupName) {

        CreatePreparedStatementRequest request = CreatePreparedStatementRequest.builder()
            .statementName(statementName)
            .queryStatement(queryStatement)
            .workGroup(workGroupName)
            .description("A sample prepared statement")
            .build();

        return getAsyncClient().createPreparedStatement(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request creating prepared statement: {}", cause.getMessage());
                    } else {
                        logger.error("Error creating prepared statement: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully created prepared statement: {}", statementName);
            });
    }
```
+  For API details, see [CreatePreparedStatement](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CreatePreparedStatement) in *AWS SDK for Java 2.x API Reference*.

------
