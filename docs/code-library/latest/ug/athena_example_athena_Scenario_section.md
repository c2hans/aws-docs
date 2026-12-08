---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/athena_example_athena_Scenario_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Learn Athena basics using an AWS SDK

The following code examples show how to learn Athena basics.
+ Create an Athena workgroup.
+ Verify the workgroup configuration.
+ Create a database and table using DDL queries.
+ Run SELECT queries and retrieve results.
+ Create, list, and delete named queries.
+ List query executions.
+ Clean up all resources.

------
#### [ Java ]

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).
Run a scenario that demonstrates Athena features.

```java
public class AthenaScenario {
    private static final Logger logger = LoggerFactory.getLogger(AthenaScenario.class);

    public static void main(String[] args) {
        CloudFormationAsyncClient cfnClient = CloudFormationAsyncClient.builder().build();
        S3AsyncClient s3Client = S3AsyncClient.builder().build();
        try {
            run(cfnClient, s3Client, new AthenaActions());
        } finally {
            cfnClient.close();
            s3Client.close();
            AthenaActions.closeClient();
        }
    }

    /**
     * Runs the scenario with the given clients.
     *
     * <p>Cleanup deletes only the resources that this run created. A failure is logged,
     * cleanup runs, and then the original exception is rethrown, so a failed run never
     * reports success.</p>
     */
    public static void run(CloudFormationAsyncClient cfnClient, S3AsyncClient s3Client, AthenaActions actions) {
        String uniqueId = UUID.randomUUID().toString().substring(0, 8);
        String stackName = "athena-basics-" + uniqueId;
        String requestedBucketName = "athena-results-" + uniqueId;
        String workGroupName = "athena-basics-" + uniqueId;

        // Resources this run owns. Each value is set only after the service confirms
        // that the resource exists, and cleanup uses only these values.
        String stackId = null;
        String provisionedBucket = null;
        String namedQueryId = null;
        boolean workGroupCreated = false;

        try {
            // Setup: Create S3 bucket via CloudFormation
            logger.info("=== Amazon Athena Basics Scenario ===");
            logger.info("Setting up resources...");

            // The bucket name is generated from a UUID, so it contains only
            // characters that are safe to embed in the JSON template.
            String template = """
                {
                  "AWSTemplateFormatVersion": "2010-09-09",
                  "Resources": {
                    "AthenaBucket": {
                      "Type": "AWS::S3::Bucket",
                      "Properties": {
                        "BucketName": "%s"
                      }
                    }
                  },
                  "Outputs": {
                    "BucketName": {
                      "Value": {"Ref": "AthenaBucket"}
                    }
                  }
                }
                """.formatted(requestedBucketName);

            CreateStackResponse createResponse = cfnClient.createStack(CreateStackRequest.builder()
                .stackName(stackName)
                .templateBody(template)
                .build()).join();
            // Keep the stack ID. Cleanup deletes this exact stack, never one found by name.
            stackId = createResponse.stackId();

            logger.info("Creating CloudFormation stack: {}", stackName);
            Stack stack = waitForStack(cfnClient, stackId, StackStatus.CREATE_COMPLETE);
            // The bucket to use and later empty is the one that this stack reports.
            provisionedBucket = stack.outputs().stream()
                .filter(output -> "BucketName".equals(output.outputKey()))
                .map(Output::outputValue)
                .findFirst()
                .orElseThrow(() -> new IllegalStateException("The stack did not report a bucket name."));
            logger.info("Stack created successfully.");

            String s3OutputLocation = "s3://" + provisionedBucket + "/results/";

            // Step 1: Create a workgroup
            logger.info("\nStep 1: Creating workgroup '{}'...", workGroupName);
            actions.createWorkGroupAsync(workGroupName, "Athena Basics demo workgroup", s3OutputLocation).join();
            workGroupCreated = true;
            logger.info("Workgroup '{}' created.", workGroupName);

            // Step 2: Get workgroup details
            logger.info("\nStep 2: Getting workgroup details...");
            GetWorkGroupResponse getWgResponse = actions.getWorkGroupAsync(workGroupName).join();
            WorkGroup wg = getWgResponse.workGroup();
            logger.info("  Name: {}", wg.name());
            logger.info("  State: {}", wg.state());
            logger.info("  Description: {}", wg.description());
            logger.info("  Output location: {}", wg.configuration().resultConfiguration().outputLocation());

            // Step 3: Create a named query
            logger.info("\nStep 3: Creating a named query...");
            CreateNamedQueryResponse namedQueryResp = actions.createNamedQueryAsync(
                "sample-select-query",
                "A sample query that selects all records from a table",
                "default",
                "SELECT 1 AS test_column",
                workGroupName
            ).join();
            namedQueryId = namedQueryResp.namedQueryId();
            logger.info("Named query created with ID: {}", namedQueryId);

            // Step 4: Create a prepared statement
            // A statement name must start with a letter or underscore and can then contain
            // only letters, digits, underscores, '@' and ':'. Hyphens are not allowed.
            logger.info("\nStep 4: Creating a prepared statement...");
            actions.createPreparedStatementAsync(
                "sample_prepared_stmt",
                "SELECT ? AS greeting",
                workGroupName
            ).join();
            logger.info("Prepared statement created.");

            // Step 5: Start a query execution
            logger.info("\nStep 5: Starting query execution...");
            // This query selects literal values, so it doesn't need a database context.
            StartQueryExecutionResponse startResp = actions.startQueryExecutionAsync(
                "SELECT 1 AS id, 'Hello Athena' AS message",
                null,
                workGroupName
            ).join();
            String queryExecutionId = startResp.queryExecutionId();
            logger.info("Query execution started with ID: {}", queryExecutionId);

            // Step 6: Wait for query to complete
            logger.info("\nStep 6: Waiting for query to complete...");
            GetQueryExecutionResponse execResponse = actions.waitForQueryExecutionAsync(queryExecutionId).join();
            logger.info("Query completed with state: {}",
                execResponse.queryExecution().status().state());
            if (execResponse.queryExecution().statistics() != null) {
                logger.info("  Data scanned: {} bytes",
                    execResponse.queryExecution().statistics().dataScannedInBytes());
                logger.info("  Execution time: {} ms",
                    execResponse.queryExecution().statistics().engineExecutionTimeInMillis());
            }

            // Step 7: Get query results
            logger.info("\nStep 7: Getting query results...");
            List<Row> rows = actions.getQueryResultsAsync(queryExecutionId).join();
            if (!rows.isEmpty()) {
                // First row is the header
                Row header = rows.get(0);
                logger.info("Columns: {}", header.data().stream()
                    .map(Datum::varCharValue)
                    .reduce((a, b) -> a + ", " + b).orElse(""));
                for (int i = 1; i < rows.size(); i++) {
                    Row row = rows.get(i);
                    logger.info("Row {}: {}", i, row.data().stream()
                        .map(Datum::varCharValue)
                        .reduce((a, b) -> a + ", " + b).orElse(""));
                }
            }
            logger.info("Retrieved {} rows (including header).", rows.size());

            // Step 8: List query executions
            logger.info("\nStep 8: Listing query executions...");
            List<String> executionIds = actions.listQueryExecutionsAsync(workGroupName).join();
            logger.info("Found {} query execution(s).", executionIds.size());
            int displayCount = Math.min(5, executionIds.size());
            for (int i = 0; i < displayCount; i++) {
                logger.info("  Execution ID: {}", executionIds.get(i));
            }
            if (executionIds.size() > 5) {
                logger.info("  ... and {} more.", executionIds.size() - 5);
            }

        } catch (CompletionException e) {
            logger.error("Scenario failed: {}", e.getCause() != null ? e.getCause().getMessage() : e.getMessage());
            throw e;
        } catch (RuntimeException e) {
            logger.error("Scenario failed: {}", e.getMessage());
            throw e;
        } finally {
            // Cleanup: delete only what this run created, then let any failure propagate.
            logger.info("\n=== Cleaning up resources ===");

            if (namedQueryId != null) {
                try {
                    actions.deleteNamedQueryAsync(namedQueryId).join();
                    logger.info("Deleted named query: {}", namedQueryId);
                } catch (Exception e) {
                    logger.warn("Could not delete named query: {}", e.getMessage());
                }
            }

            if (workGroupCreated) {
                try {
                    actions.deleteWorkGroupAsync(workGroupName).join();
                    logger.info("Deleted workgroup: {}", workGroupName);
                } catch (Exception e) {
                    logger.warn("Could not delete workgroup: {}", e.getMessage());
                }
            }

            // Empty only the bucket that the stack reported, then delete the stack by ID.
            if (provisionedBucket != null) {
                emptyBucket(s3Client, provisionedBucket);
            }
            if (stackId != null) {
                try {
                    cfnClient.deleteStack(DeleteStackRequest.builder()
                        .stackName(stackId)
                        .build()).join();
                    logger.info("Deleting CloudFormation stack: {}", stackName);
                    waitForStackDeletion(cfnClient, stackId);
                    logger.info("Stack deleted.");
                } catch (Exception e) {
                    logger.warn("Could not delete stack: {}", e.getMessage());
                }
            }
        }

        // Reached only when every step succeeded.
        logger.info("\nAmazon Athena Basics scenario complete!");
        logger.info("Successfully demonstrated:");
        logger.info(" - Creating and inspecting a workgroup with S3 output");
        logger.info(" - Saving a named query for reuse");
        logger.info(" - Creating a prepared statement");
        logger.info(" - Running a SQL query and waiting for completion");
        logger.info(" - Retrieving paginated query results");
        logger.info(" - Listing paginated query execution history");
        logger.info(" - Cleaning up all resources");
    }

    private static Stack waitForStack(CloudFormationAsyncClient cfnClient, String stackName,
                                      StackStatus targetStatus) {
        int maxAttempts = 60;
        for (int i = 0; i < maxAttempts; i++) {
            try {
                DescribeStacksResponse resp = cfnClient.describeStacks(DescribeStacksRequest.builder()
                    .stackName(stackName)
                    .build()).join();
                if (!resp.stacks().isEmpty()) {
                    Stack stack = resp.stacks().get(0);
                    StackStatus status = stack.stackStatus();
                    if (status == targetStatus) {
                        return stack;
                    }
                    if (status.toString().endsWith("FAILED") || status.toString().endsWith("ROLLBACK_COMPLETE")) {
                        throw new RuntimeException("Stack reached status: " + status);
                    }
                }
                Thread.sleep(5000);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                throw new RuntimeException(e);
            }
        }
        throw new RuntimeException("Timed out waiting for stack " + stackName);
    }

    private static void waitForStackDeletion(CloudFormationAsyncClient cfnClient, String stackName) {
        int maxAttempts = 60;
        for (int i = 0; i < maxAttempts; i++) {
            try {
                DescribeStacksResponse resp = cfnClient.describeStacks(DescribeStacksRequest.builder()
                    .stackName(stackName)
                    .build()).join();
                if (resp.stacks().isEmpty()) {
                    return;
                }
                StackStatus status = resp.stacks().get(0).stackStatus();
                if (status == StackStatus.DELETE_COMPLETE) {
                    return;
                }
                Thread.sleep(5000);
            } catch (CompletionException e) {
                // DescribeStacks returns a ValidationError when the stack no longer
                // exists, which means deletion is complete. Rethrow anything else.
                if (e.getCause() instanceof CloudFormationException cfnEx
                        && cfnEx.getMessage() != null
                        && cfnEx.getMessage().contains("does not exist")) {
                    return;
                }
                throw e;
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                throw new RuntimeException(e);
            }
        }
        throw new RuntimeException("Timed out waiting for stack " + stackName + " to be deleted");
    }

    private static void emptyBucket(S3AsyncClient s3Client, String bucketName) {
        try {
            ListObjectsV2Response listResp = s3Client.listObjectsV2(ListObjectsV2Request.builder()
                .bucket(bucketName)
                .build()).join();
            for (S3Object obj : listResp.contents()) {
                s3Client.deleteObject(DeleteObjectRequest.builder()
                    .bucket(bucketName)
                    .key(obj.key())
                    .build()).join();
            }
            // Handle additional pages
            String token = listResp.nextContinuationToken();
            while (token != null) {
                listResp = s3Client.listObjectsV2(ListObjectsV2Request.builder()
                    .bucket(bucketName)
                    .continuationToken(token)
                    .build()).join();
                for (S3Object obj : listResp.contents()) {
                    s3Client.deleteObject(DeleteObjectRequest.builder()
                        .bucket(bucketName)
                        .key(obj.key())
                        .build()).join();
                }
                token = listResp.nextContinuationToken();
            }
            s3Client.deleteBucket(DeleteBucketRequest.builder()
                .bucket(bucketName)
                .build()).join();
            logger.info("Emptied and deleted bucket: {}", bucketName);
        } catch (Exception e) {
            logger.warn("Could not empty/delete bucket {}: {}", bucketName, e.getMessage());
        }
    }
}
```
Create a class that wraps Athena operations.

```java
public class AthenaActions {
    private static final Logger logger = LoggerFactory.getLogger(AthenaActions.class);
    private static volatile AthenaAsyncClient athenaAsyncClient;

    /**
     * Returns the singleton AthenaAsyncClient, creating it lazily if needed.
     */
    private static AthenaAsyncClient getAsyncClient() {
        // Double-checked locking so that concurrent callers never create
        // more than one client (and leak its Netty thread pool).
        AthenaAsyncClient client = athenaAsyncClient;
        if (client == null) {
            synchronized (AthenaActions.class) {
                client = athenaAsyncClient;
                if (client == null) {
                    SdkAsyncHttpClient httpClient = NettyNioAsyncHttpClient.builder()
                        .maxConcurrency(100)
                        .connectionTimeout(Duration.ofSeconds(60))
                        .readTimeout(Duration.ofSeconds(60))
                        .writeTimeout(Duration.ofSeconds(60))
                        .build();

                    ClientOverrideConfiguration overrideConfig = ClientOverrideConfiguration.builder()
                        .apiCallTimeout(Duration.ofMinutes(2))
                        .apiCallAttemptTimeout(Duration.ofSeconds(90))
                        .retryStrategy(RetryMode.STANDARD)
                        .build();

                    client = AthenaAsyncClient.builder()
                        .httpClient(httpClient)
                        .overrideConfiguration(overrideConfig)
                        .build();
                    athenaAsyncClient = client;
                }
            }
        }
        return client;
    }

    /**
     * Sets the async client (for tests only).
     *
     * @param client the AthenaAsyncClient to inject, or null to reset
     */
    public static synchronized void setAsyncClient(AthenaAsyncClient client) {
        athenaAsyncClient = client;
    }

    /**
     * Closes the shared AthenaAsyncClient, if one was created, and releases
     * its HTTP client resources (including the Netty event loop threads).
     */
    public static synchronized void closeClient() {
        if (athenaAsyncClient != null) {
            athenaAsyncClient.close();
            athenaAsyncClient = null;
        }
    }

    /**
     * Creates an Athena workgroup with the given S3 output location.
     *
     * @param workGroupName   the name of the workgroup
     * @param description     the description
     * @param s3OutputLocation the S3 output location for query results
     * @return a CompletableFuture with the CreateWorkGroupResponse
     */
    public CompletableFuture<CreateWorkGroupResponse> createWorkGroupAsync(
            String workGroupName, String description, String s3OutputLocation) {

        CreateWorkGroupRequest request = CreateWorkGroupRequest.builder()
            .name(workGroupName)
            .description(description)
            .configuration(WorkGroupConfiguration.builder()
                .resultConfiguration(ResultConfiguration.builder()
                    .outputLocation(s3OutputLocation)
                    .build())
                .enforceWorkGroupConfiguration(true)
                .build())
            .build();

        return getAsyncClient().createWorkGroup(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request creating workgroup: {}", cause.getMessage());
                    } else {
                        logger.error("Error creating workgroup: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully created workgroup: {}", workGroupName);
            });
    }

    /**
     * Gets details of an Athena workgroup.
     *
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with the GetWorkGroupResponse
     */
    public CompletableFuture<GetWorkGroupResponse> getWorkGroupAsync(String workGroupName) {
        GetWorkGroupRequest request = GetWorkGroupRequest.builder()
            .workGroup(workGroupName)
            .build();

        return getAsyncClient().getWorkGroup(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request getting workgroup: {}", cause.getMessage());
                    } else {
                        logger.error("Error getting workgroup: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully retrieved workgroup: {}", workGroupName);
            });
    }

    /**
     * Creates a named query in a workgroup.
     *
     * @param queryName     the name of the query
     * @param description   the description
     * @param database      the database
     * @param queryString   the SQL query string
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with the CreateNamedQueryResponse
     */
    public CompletableFuture<CreateNamedQueryResponse> createNamedQueryAsync(
            String queryName, String description, String database,
            String queryString, String workGroupName) {

        CreateNamedQueryRequest request = CreateNamedQueryRequest.builder()
            .name(queryName)
            .description(description)
            .database(database)
            .queryString(queryString)
            .workGroup(workGroupName)
            .build();

        return getAsyncClient().createNamedQuery(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request creating named query: {}", cause.getMessage());
                    } else {
                        logger.error("Error creating named query: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully created named query: {} (ID: {})", queryName, response.namedQueryId());
            });
    }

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

    /**
     * Starts a query execution in a workgroup.
     *
     * @param queryString   the SQL query
     * @param database      the database to run the query in, or null to omit
     *                      the query execution context
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with the StartQueryExecutionResponse
     */
    public CompletableFuture<StartQueryExecutionResponse> startQueryExecutionAsync(
            String queryString, String database, String workGroupName) {

        StartQueryExecutionRequest.Builder requestBuilder = StartQueryExecutionRequest.builder()
            .queryString(queryString)
            .workGroup(workGroupName);
        if (database != null) {
            requestBuilder.queryExecutionContext(QueryExecutionContext.builder()
                .database(database)
                .build());
        }
        StartQueryExecutionRequest request = requestBuilder.build();

        return getAsyncClient().startQueryExecution(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request starting query execution: {}", cause.getMessage());
                    } else {
                        logger.error("Error starting query execution: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Started query execution with ID: {}", response.queryExecutionId());
            });
    }

    /**
     * Waits for a query execution to complete by polling GetQueryExecution.
     *
     * @param queryExecutionId the query execution ID
     * @return a CompletableFuture with the final GetQueryExecutionResponse
     */
    public CompletableFuture<GetQueryExecutionResponse> waitForQueryExecutionAsync(String queryExecutionId) {
        return CompletableFuture.supplyAsync(() -> {
            int maxAttempts = 60;
            int sleepMillis = 2000;

            for (int attempt = 0; attempt < maxAttempts; attempt++) {
                try {
                    GetQueryExecutionRequest request = GetQueryExecutionRequest.builder()
                        .queryExecutionId(queryExecutionId)
                        .build();

                    GetQueryExecutionResponse response = getAsyncClient().getQueryExecution(request).join();
                    QueryExecutionState state = response.queryExecution().status().state();

                    if (state == QueryExecutionState.SUCCEEDED) {
                        logger.info("Query {} succeeded.", queryExecutionId);
                        return response;
                    } else if (state == QueryExecutionState.FAILED || state == QueryExecutionState.CANCELLED) {
                        String reason = response.queryExecution().status().stateChangeReason();
                        throw new RuntimeException("Query " + state + ": " + reason);
                    }

                    logger.info("Query state: {}. Waiting...", state);
                    Thread.sleep(sleepMillis);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    throw new RuntimeException("Interrupted while waiting for query", e);
                } catch (CompletionException e) {
                    Throwable cause = e.getCause() != null ? e.getCause() : e;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request polling query execution: {}", cause.getMessage());
                    }
                    throw e;
                }
            }
            throw new RuntimeException("Query timed out after " + maxAttempts + " attempts.");
        });
    }

    /**
     * Gets all query result rows using the async paginator.
     *
     * @param queryExecutionId the query execution ID
     * @return a CompletableFuture with all result rows
     */
    public CompletableFuture<List<Row>> getQueryResultsAsync(String queryExecutionId) {
        GetQueryResultsRequest request = GetQueryResultsRequest.builder()
            .queryExecutionId(queryExecutionId)
            .build();

        GetQueryResultsPublisher paginator = getAsyncClient().getQueryResultsPaginator(request);

        List<Row> allRows = new ArrayList<>();
        CompletableFuture<Void> future = paginator.subscribe(response -> {
            allRows.addAll(response.resultSet().rows());
        });

        return future.thenApply(v -> allRows)
            .whenComplete((rows, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request getting query results: {}", cause.getMessage());
                    } else {
                        logger.error("Error getting query results: {}", cause.getMessage());
                    }
                }
                if (rows != null) {
                    logger.info("Retrieved {} rows from query results.", rows.size());
                }
            });
    }

    /**
     * Lists all query execution IDs for a workgroup using the async paginator.
     *
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with all query execution IDs
     */
    public CompletableFuture<List<String>> listQueryExecutionsAsync(String workGroupName) {
        ListQueryExecutionsRequest request = ListQueryExecutionsRequest.builder()
            .workGroup(workGroupName)
            .build();

        ListQueryExecutionsPublisher paginator = getAsyncClient().listQueryExecutionsPaginator(request);

        List<String> allExecutionIds = new ArrayList<>();
        CompletableFuture<Void> future = paginator.subscribe(response -> {
            allExecutionIds.addAll(response.queryExecutionIds());
        });

        return future.thenApply(v -> allExecutionIds)
            .whenComplete((ids, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request listing query executions: {}", cause.getMessage());
                    } else {
                        logger.error("Error listing query executions: {}", cause.getMessage());
                    }
                }
                if (ids != null) {
                    logger.info("Found {} query execution IDs.", ids.size());
                }
            });
    }

    /**
     * Deletes a named query.
     *
     * @param namedQueryId the named query ID
     * @return a CompletableFuture with the DeleteNamedQueryResponse
     */
    public CompletableFuture<DeleteNamedQueryResponse> deleteNamedQueryAsync(String namedQueryId) {
        DeleteNamedQueryRequest request = DeleteNamedQueryRequest.builder()
            .namedQueryId(namedQueryId)
            .build();

        return getAsyncClient().deleteNamedQuery(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request deleting named query: {}", cause.getMessage());
                    } else {
                        logger.error("Error deleting named query: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully deleted named query: {}", namedQueryId);
            });
    }

    /**
     * Deletes an Athena workgroup.
     *
     * @param workGroupName the workgroup name
     * @return a CompletableFuture with the DeleteWorkGroupResponse
     */
    public CompletableFuture<DeleteWorkGroupResponse> deleteWorkGroupAsync(String workGroupName) {
        DeleteWorkGroupRequest request = DeleteWorkGroupRequest.builder()
            .workGroup(workGroupName)
            .recursiveDeleteOption(true)
            .build();

        return getAsyncClient().deleteWorkGroup(request)
            .whenComplete((response, exception) -> {
                if (exception != null) {
                    Throwable cause = exception.getCause() != null ? exception.getCause() : exception;
                    if (cause instanceof InvalidRequestException) {
                        logger.error("Invalid request deleting workgroup: {}", cause.getMessage());
                    } else {
                        logger.error("Error deleting workgroup: {}", cause.getMessage());
                    }
                    throw new CompletionException(cause);
                }
                logger.info("Successfully deleted workgroup: {}", workGroupName);
            });
    }
}
```
+ For API details, see the following topics in *AWS SDK for Java 2.x API Reference*.
  + [CreateNamedQuery](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CreateNamedQuery)
  + [CreateWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CreateWorkGroup)
  + [DeleteNamedQuery](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/DeleteNamedQuery)
  + [DeleteWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/DeleteWorkGroup)
  + [GetNamedQuery](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetNamedQuery)
  + [GetQueryExecution](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetQueryExecution)
  + [GetQueryResults](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetQueryResults)
  + [GetWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetWorkGroup)
  + [ListNamedQueries](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/ListNamedQueries)
  + [ListQueryExecutions](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/ListQueryExecutions)
  + [StartQueryExecution](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/StartQueryExecution)

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/athena#code-examples).
Run an interactive scenario at a command prompt.

```python
class AthenaScenario:
    """Runs the Amazon Athena basics scenario."""

    def __init__(
        self,
        athena_wrapper: AthenaWrapper,
        cf_client: BaseClient,
        s3_client: BaseClient,
    ) -> None:
        """
        Initializes the scenario.

        :param athena_wrapper: An AthenaWrapper instance for Athena operations.
        :param cf_client: A Boto3 CloudFormation client.
        :param s3_client: A Boto3 S3 client.
        """
        self.athena_wrapper = athena_wrapper
        self.cf_client = cf_client
        self.s3_client = s3_client
        self.stack_name = ""
        self.bucket_name = ""
        self.workgroup_name = ""
        self.database_name = ""
        self.named_query_id = ""

    def run(self) -> None:
        """Orchestrates the complete Athena basics scenario."""
        print(DASHES)
        print("Welcome to the Amazon Athena Basics Scenario!")
        print(
            "This scenario demonstrates how to use Amazon Athena to create "
            "workgroups, run SQL queries, manage named queries, and more."
        )
        print(DASHES)

        try:
            self.setup()
            self.step1_verify_workgroup()
            self.step2_create_database()
            self.step3_create_table()
            self.step4_run_select_query()
            self.step5_create_named_query()
            self.step6_list_named_queries()
            self.step7_execute_named_query()
            self.step8_list_query_executions()
        finally:
            self.cleanup()

        print(DASHES)
        print("Amazon Athena Basics scenario complete!")
        print(DASHES)

    # ---- Setup ---------------------------------------------------------------

    def setup(self) -> None:
        """Deploys the CloudFormation stack and creates the Athena workgroup."""
        print(DASHES)
        print("Setting up resources...")
        print(DASHES)

        # Deploy CloudFormation stack for S3 bucket.
        unique_suffix = uuid.uuid4().hex[:8]
        self.stack_name = f"athena-basics-stack-{unique_suffix}"
        self.workgroup_name = f"athena-basics-wg-{unique_suffix}"
        self.database_name = f"{DATABASE_PREFIX}_{unique_suffix}"

        template_body = json.dumps(
            {
                "AWSTemplateFormatVersion": "2010-09-09",
                "Description": "S3 bucket for Athena basics scenario query results.",
                "Resources": {
                    "ResultsBucket": {
                        "Type": "AWS::S3::Bucket",
                        "Properties": {
                            "BucketName": f"{self.stack_name}-results",
                        },
                    }
                },
                "Outputs": {
                    "BucketName": {
                        "Value": {"Ref": "ResultsBucket"},
                        "Description": "Name of the S3 results bucket.",
                    }
                },
            }
        )

        print(f"Creating CloudFormation stack '{self.stack_name}'...")
        self.cf_client.create_stack(
            StackName=self.stack_name,
            TemplateBody=template_body,
        )

        # Wait for stack creation.
        waiter = self.cf_client.get_waiter("stack_create_complete")
        print("Waiting for stack creation to complete...")
        waiter.wait(
            StackName=self.stack_name,
            WaiterConfig={"Delay": 10, "MaxAttempts": 60},
        )

        # Retrieve bucket name from outputs.
        response = self.cf_client.describe_stacks(StackName=self.stack_name)
        outputs = response["Stacks"][0].get("Outputs", list())
        for output in outputs:
            if output["OutputKey"] == "BucketName":
                self.bucket_name = output["OutputValue"]
                break

        print(f"CloudFormation stack '{self.stack_name}' created successfully.")
        print(f"S3 bucket for query results: {self.bucket_name}")

        # Create Athena workgroup.
        output_location = f"s3://{self.bucket_name}/athena-results/"
        print(f"\nCreating Athena workgroup '{self.workgroup_name}'...")
        self.athena_wrapper.create_work_group(
            name=self.workgroup_name,
            output_location=output_location,
        )
        print(f"Workgroup '{self.workgroup_name}' created successfully.")
        print(DASHES)

    # ---- Step 1 --------------------------------------------------------------

    def step1_verify_workgroup(self) -> None:
        """Verifies the workgroup configuration."""
        print(DASHES)
        print("Step 1: Verifying workgroup configuration")

        wg = self.athena_wrapper.get_work_group(self.workgroup_name)
        config = wg.get("Configuration", dict())
        result_config = config.get("ResultConfiguration", dict())

        print(f"  Workgroup: {wg.get('Name')}")
        print(f"  State: {wg.get('State')}")
        print(f"  Output location: {result_config.get('OutputLocation', 'N/A')}")
        print(
            f"  Enforce configuration: "
            f"{config.get('EnforceWorkGroupConfiguration', 'N/A')}"
        )
        print(
            f"  CloudWatch metrics enabled: "
            f"{config.get('PublishCloudWatchMetricsEnabled', 'N/A')}"
        )
        print(DASHES)

    # ---- Step 2 --------------------------------------------------------------

    def step2_create_database(self) -> None:
        """Creates a database using a DDL query."""
        print(DASHES)
        print(f"Step 2: Creating database '{self.database_name}'")

        query = f"CREATE DATABASE IF NOT EXISTS {self.database_name}"
        print(f"Running query: {query}")

        execution_id = self.athena_wrapper.start_query_execution(
            query_string=query, work_group=self.workgroup_name
        )
        print(f"Query execution ID: {execution_id}")
        print("Waiting for query to complete...")

        result = self.athena_wrapper.wait_for_query_to_complete(execution_id)
        exec_time = result.get("Statistics", dict()).get(
            "EngineExecutionTimeInMillis", 0
        )
        print(f"Query completed successfully. (Execution time: {exec_time}ms)")
        print(f"Database '{self.database_name}' created.")
        print(DASHES)

    # ---- Step 3 --------------------------------------------------------------

    def step3_create_table(self) -> None:
        """Creates a table with sample data using CTAS."""
        print(DASHES)
        print(f"Step 3: Creating table '{TABLE_NAME}' with sample data")

        query = f"""
        CREATE TABLE {self.database_name}.{TABLE_NAME} AS
        SELECT * FROM (
            VALUES
                (1, 'The Shawshank Redemption', 1994, 9.3),
                (2, 'The Godfather', 1972, 9.2),
                (3, 'The Dark Knight', 2008, 9.0),
                (4, 'Pulp Fiction', 1994, 8.9),
                (5, 'Forrest Gump', 1994, 8.8),
                (6, 'Inception', 2010, 8.8),
                (7, 'The Matrix', 1999, 8.7),
                (8, 'Goodfellas', 1990, 8.7),
                (9, 'The Silence of the Lambs', 1991, 8.6),
                (10, 'Saving Private Ryan', 1998, 8.6)
        ) AS t(id, title, year, rating)
        """
        print("Running CTAS query to create table with 10 movie records...")

        execution_id = self.athena_wrapper.start_query_execution(
            query_string=query,
            work_group=self.workgroup_name,
            database=self.database_name,
        )
        print(f"Query execution ID: {execution_id}")
        print("Waiting for query to complete...")

        result = self.athena_wrapper.wait_for_query_to_complete(execution_id)
        exec_time = result.get("Statistics", dict()).get(
            "EngineExecutionTimeInMillis", 0
        )
        print(f"Query completed successfully. (Execution time: {exec_time}ms)")
        print(f"Table '{self.database_name}.{TABLE_NAME}' created with sample data.")
        print(DASHES)

    # ---- Step 4 --------------------------------------------------------------

    def step4_run_select_query(self) -> None:
        """Runs a SELECT query and retrieves results."""
        print(DASHES)
        print("Step 4: Running analytical query")

        query = (
            f"SELECT title, year, rating FROM {self.database_name}.{TABLE_NAME} "
            "WHERE rating >= 9.0 ORDER BY rating DESC"
        )
        print(f"Query: {query}")

        execution_id = self.athena_wrapper.start_query_execution(
            query_string=query,
            work_group=self.workgroup_name,
            database=self.database_name,
        )
        print(f"Query execution ID: {execution_id}")
        print("Waiting for query to complete...")

        result = self.athena_wrapper.wait_for_query_to_complete(execution_id)
        stats = result.get("Statistics", dict())
        exec_time = stats.get("EngineExecutionTimeInMillis", 0)
        data_scanned = stats.get("DataScannedInBytes", 0)
        print(
            f"Query completed successfully. "
            f"(Execution time: {exec_time}ms, Data scanned: {data_scanned} bytes)"
        )

        # Retrieve and display results.
        query_results = self.athena_wrapper.get_query_results(execution_id)
        columns = query_results["columns"]
        rows = query_results["rows"]

        print("\nQuery Results:")
        header = " | ".join(f"{c:<30}" for c in columns)
        print(f"  {header}")
        print(f"  {'-' * len(header)}")
        for row in rows:
            row_str = " | ".join(f"{v:<30}" for v in row)
            print(f"  {row_str}")
        print(f"\n{len(rows)} rows returned.")
        print(DASHES)

    # ---- Step 5 --------------------------------------------------------------

    def step5_create_named_query(self) -> None:
        """Creates a named (saved) query."""
        print(DASHES)
        print("Step 5: Creating a named (saved) query")

        self.named_query_id = self.athena_wrapper.create_named_query(
            name="top-rated-movies",
            description="Returns movies with a rating of 9.0 or higher",
            database=self.database_name,
            query_string=(
                "SELECT title, year, rating FROM movies "
                "WHERE rating >= 9.0 ORDER BY rating DESC"
            ),
            work_group=self.workgroup_name,
        )
        print("Named query 'top-rated-movies' created successfully.")
        print(f"Named Query ID: {self.named_query_id}")
        print("Description: Returns movies with a rating of 9.0 or higher")
        print(DASHES)

    # ---- Step 6 --------------------------------------------------------------

    def step6_list_named_queries(self) -> None:
        """Lists named queries in the workgroup."""
        print(DASHES)
        print("Step 6: Listing named queries in workgroup")

        named_query_ids = self.athena_wrapper.list_named_queries(self.workgroup_name)
        print(
            f"Found {len(named_query_ids)} named query ID(s) in workgroup "
            f"'{self.workgroup_name}':"
        )
        for nq_id in named_query_ids:
            print(f"  - {nq_id}")
        if self.named_query_id in named_query_ids:
            print("Verified: Our saved query is in the list.")
        print(DASHES)

    # ---- Step 7 --------------------------------------------------------------

    def step7_execute_named_query(self) -> None:
        """Executes the saved named query and retrieves results."""
        print(DASHES)
        print("Step 7: Executing the saved named query")

        # Retrieve the query string from the saved named query.
        named_query = self.athena_wrapper.get_named_query(self.named_query_id)
        query_string = named_query["QueryString"]
        print("Running named query 'top-rated-movies'...")

        execution_id = self.athena_wrapper.start_query_execution(
            query_string=query_string,
            work_group=self.workgroup_name,
            database=self.database_name,
        )
        print(f"Query execution ID: {execution_id}")
        self.athena_wrapper.wait_for_query_to_complete(execution_id)
        print("Query completed successfully.")

        query_results = self.athena_wrapper.get_query_results(execution_id)
        columns = query_results["columns"]
        rows = query_results["rows"]

        print("\nResults:")
        header = " | ".join(f"{c:<30}" for c in columns)
        print(f"  {header}")
        print(f"  {'-' * len(header)}")
        for row in rows:
            row_str = " | ".join(f"{v:<30}" for v in row)
            print(f"  {row_str}")
        print(f"\n{len(rows)} rows returned.")
        print(DASHES)

    # ---- Step 8 --------------------------------------------------------------

    def step8_list_query_executions(self) -> None:
        """Lists query executions in the workgroup."""
        print(DASHES)
        print("Step 8: Listing query executions in workgroup")

        execution_ids = self.athena_wrapper.list_query_executions(self.workgroup_name)
        print(
            f"Found {len(execution_ids)} query execution(s) in workgroup "
            f"'{self.workgroup_name}':"
        )
        for i, eid in enumerate(execution_ids, 1):
            print(f"  {i}. {eid}")
        print("All queries were executed during this scenario.")
        print(DASHES)

    # ---- Cleanup -------------------------------------------------------------

    def cleanup(self) -> None:
        """Cleans up all resources created during the scenario."""
        print(DASHES)
        print("Cleaning up resources...")

        # 1. Delete the named query.
        if self.named_query_id:
            try:
                print(f"\nDeleting named query '{self.named_query_id}'...")
                self.athena_wrapper.delete_named_query(self.named_query_id)
                print("Named query deleted.")
            except ClientError as err:
                logger.error("Error deleting named query: %s", err)

        # 2. Drop the table and database via Athena queries.
        if self.workgroup_name:
            try:
                print(f"\nDropping table '{self.database_name}.{TABLE_NAME}'...")
                drop_table_id = self.athena_wrapper.start_query_execution(
                    query_string=f"DROP TABLE IF EXISTS {self.database_name}.{TABLE_NAME}",
                    work_group=self.workgroup_name,
                )
                self.athena_wrapper.wait_for_query_to_complete(drop_table_id)
                print("Table dropped.")
            except (ClientError, RuntimeError) as err:
                logger.error("Error dropping table: %s", err)

            try:
                print(f"\nDropping database '{self.database_name}'...")
                drop_db_id = self.athena_wrapper.start_query_execution(
                    query_string=f"DROP DATABASE IF EXISTS {self.database_name}",
                    work_group=self.workgroup_name,
                )
                self.athena_wrapper.wait_for_query_to_complete(drop_db_id)
                print("Database dropped.")
            except (ClientError, RuntimeError) as err:
                logger.error("Error dropping database: %s", err)

        # 3. Delete the Athena workgroup.
        if self.workgroup_name:
            try:
                print(f"\nDeleting workgroup '{self.workgroup_name}'...")
                self.athena_wrapper.delete_work_group(
                    name=self.workgroup_name, recursive=True
                )
                print("Workgroup deleted.")
            except ClientError as err:
                logger.error("Error deleting workgroup: %s", err)

        # 4. Delete the CloudFormation stack (and S3 bucket).
        if self.stack_name:
            try:
                # Empty the S3 bucket first.
                if self.bucket_name:
                    print(f"\nEmptying S3 bucket '{self.bucket_name}'...")
                    self._empty_bucket(self.bucket_name)

                print(f"\nDeleting CloudFormation stack '{self.stack_name}'...")
                self.cf_client.delete_stack(StackName=self.stack_name)
                waiter = self.cf_client.get_waiter("stack_delete_complete")
                print("Waiting for stack deletion...")
                waiter.wait(
                    StackName=self.stack_name,
                    WaiterConfig={"Delay": 10, "MaxAttempts": 60},
                )
                print("Stack deleted successfully.")
            except ClientError as err:
                logger.error("Error deleting CloudFormation stack: %s", err)

        print("\nAll resources cleaned up successfully.")
        print(DASHES)

    def _empty_bucket(self, bucket_name: str) -> None:
        """
        Deletes all objects in the specified S3 bucket.

        :param bucket_name: The name of the S3 bucket to empty.
        """
        try:
            paginator = self.s3_client.get_paginator("list_objects_v2")
            page_iterator = paginator.paginate(Bucket=bucket_name)
            for page in page_iterator:
                contents = page.get("Contents", list())
                if contents:
                    objects = [{"Key": obj["Key"]} for obj in contents]
                    self.s3_client.delete_objects(
                        Bucket=bucket_name,
                        Delete={"Objects": objects},
                    )
            logger.info("Emptied bucket '%s'.", bucket_name)
        except ClientError as err:
            logger.error("Error emptying bucket '%s': %s", bucket_name, err)
```
Create a class that wraps Athena operations.

```python
class AthenaWrapper:
    """Encapsulates Amazon Athena operations."""

    def __init__(self, athena_client: BaseClient) -> None:
        """
        Initializes the AthenaWrapper with an Athena client.

        :param athena_client: A Boto3 Amazon Athena client.
        """
        self.athena_client = athena_client

    @classmethod
    def from_client(cls) -> "AthenaWrapper":
        """Creates an AthenaWrapper with a default Athena client."""
        athena_client = boto3.client("athena")
        return cls(athena_client)
```
+ For API details, see the following topics in *AWS SDK for Python (Boto3) API Reference*.
  + [CreateNamedQuery](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/CreateNamedQuery)
  + [CreateWorkGroup](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/CreateWorkGroup)
  + [DeleteNamedQuery](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/DeleteNamedQuery)
  + [DeleteWorkGroup](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/DeleteWorkGroup)
  + [GetNamedQuery](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/GetNamedQuery)
  + [GetQueryExecution](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/GetQueryExecution)
  + [GetQueryResults](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/GetQueryResults)
  + [GetWorkGroup](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/GetWorkGroup)
  + [ListNamedQueries](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/ListNamedQueries)
  + [ListQueryExecutions](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/ListQueryExecutions)
  + [StartQueryExecution](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/StartQueryExecution)

------
