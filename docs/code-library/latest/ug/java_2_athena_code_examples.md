---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/java_2_athena_code_examples.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Athena examples using SDK for Java 2.x

The following code examples show you how to perform actions and implement common scenarios by using the AWS SDK for Java 2.x with Athena.

*Basics* are code examples that show you how to perform the essential operations within a service.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

**Topics**
+ [Get started](#get_started)
+ [Basics](#basics)
+ [Actions](#actions)

## Get started
<a name="get_started"></a>

### Hello Athena
<a name="athena_Hello_java_2_topic"></a>

The following code example shows how to get started using Athena.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
public class HelloAthena {
    private static final Logger logger = LoggerFactory.getLogger(HelloAthena.class);

    public static void main(String[] args) {
        listWorkGroups();
    }

    /**
     * Lists all Athena workgroups using the async paginator.
     */
    public static void listWorkGroups() {
        // The default client is sufficient for this simple example. See
        // AthenaActions for an example of custom HTTP and timeout settings.
        AthenaAsyncClient athenaAsyncClient = AthenaAsyncClient.create();

        try {
            logger.info("Listing Athena workgroups...");
            ListWorkGroupsRequest request = ListWorkGroupsRequest.builder().build();
            ListWorkGroupsPublisher paginator = athenaAsyncClient.listWorkGroupsPaginator(request);

            List<WorkGroupSummary> allWorkGroups = new ArrayList<>();
            CompletableFuture<Void> future = paginator.subscribe(response -> {
                allWorkGroups.addAll(response.workGroups());
            });
            future.join();

            for (WorkGroupSummary wg : allWorkGroups) {
                logger.info("Workgroup: {} ({})", wg.name(), wg.stateAsString());
            }
            logger.info("Found {} workgroups.", allWorkGroups.size());

        } catch (CompletionException e) {
            Throwable cause = e.getCause();
            if (cause instanceof InvalidRequestException) {
                logger.error("Invalid request: {}", cause.getMessage());
            } else {
                logger.error("Error listing workgroups: {}", cause.getMessage());
            }
            throw e;
        } finally {
            // Closing the client also releases its underlying HTTP resources.
            athenaAsyncClient.close();
        }
    }
}
```
+  For API details, see [ListWorkGroups](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/ListWorkGroups) in *AWS SDK for Java 2.x API Reference*.

## Basics
<a name="basics"></a>

### Learn Athena basics
<a name="athena_Scenario_java_2_topic"></a>

The following code example shows how to learn Athena basics.
+ Create an Athena workgroup.
+ Verify the workgroup configuration.
+ Create a database and table using DDL queries.
+ Run SELECT queries and retrieve results.
+ Create, list, and delete named queries.
+ List query executions.
+ Clean up all resources.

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

## Actions
<a name="actions"></a>

### `CreateNamedQuery`
<a name="athena_CreateNamedQuery_java_2_topic"></a>

The following code example shows how to use `CreateNamedQuery`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [CreateNamedQuery](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CreateNamedQuery) in *AWS SDK for Java 2.x API Reference*.

### `CreatePreparedStatement`
<a name="athena_CreatePreparedStatement_java_2_topic"></a>

The following code example shows how to use `CreatePreparedStatement`.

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

### `CreateWorkGroup`
<a name="athena_CreateWorkGroup_java_2_topic"></a>

The following code example shows how to use `CreateWorkGroup`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [CreateWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CreateWorkGroup) in *AWS SDK for Java 2.x API Reference*.

### `DeleteNamedQuery`
<a name="athena_DeleteNamedQuery_java_2_topic"></a>

The following code example shows how to use `DeleteNamedQuery`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [DeleteNamedQuery](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/DeleteNamedQuery) in *AWS SDK for Java 2.x API Reference*.

### `DeleteWorkGroup`
<a name="athena_DeleteWorkGroup_java_2_topic"></a>

The following code example shows how to use `DeleteWorkGroup`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [DeleteWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/DeleteWorkGroup) in *AWS SDK for Java 2.x API Reference*.

### `GetQueryExecution`
<a name="athena_GetQueryExecution_java_2_topic"></a>

The following code example shows how to use `GetQueryExecution`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [GetQueryExecution](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetQueryExecution) in *AWS SDK for Java 2.x API Reference*.

### `GetQueryResults`
<a name="athena_GetQueryResults_java_2_topic"></a>

The following code example shows how to use `GetQueryResults`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [GetQueryResults](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetQueryResults) in *AWS SDK for Java 2.x API Reference*.

### `GetWorkGroup`
<a name="athena_GetWorkGroup_java_2_topic"></a>

The following code example shows how to use `GetWorkGroup`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [GetWorkGroup](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/GetWorkGroup) in *AWS SDK for Java 2.x API Reference*.

### `ListQueryExecutions`
<a name="athena_ListQueryExecutions_java_2_topic"></a>

The following code example shows how to use `ListQueryExecutions`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [ListQueryExecutions](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/ListQueryExecutions) in *AWS SDK for Java 2.x API Reference*.

### `StartQueryExecution`
<a name="athena_StartQueryExecution_java_2_topic"></a>

The following code example shows how to use `StartQueryExecution`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/athena#code-examples).

```java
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
```
+  For API details, see [StartQueryExecution](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/StartQueryExecution) in *AWS SDK for Java 2.x API Reference*.
