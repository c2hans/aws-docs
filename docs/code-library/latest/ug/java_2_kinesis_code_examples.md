---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/java_2_kinesis_code_examples.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Kinesis examples using SDK for Java 2.x

The following code examples show you how to perform actions and implement common scenarios by using the AWS SDK for Java 2.x with Kinesis.

*Basics* are code examples that show you how to perform the essential operations within a service.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

**Topics**
+ [Get started](#get_started)
+ [Basics](#basics)
+ [Actions](#actions)
+ [Serverless examples](#serverless_examples)

## Get started
<a name="get_started"></a>

### Hello Kinesis
<a name="kinesis_Hello_java_2_topic"></a>

The following code example shows how to get started using Kinesis.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
/**
 * Before running this Java V2 code example, set up your development
 * environment, including your credentials.
 * <p>
 * For more information, see the following documentation topic:
 * <p>
 * https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/get-started.html
 */
public class HelloKinesis {

    private static final Logger logger = LoggerFactory.getLogger(HelloKinesis.class);

    public static void main(String[] args) {
        try (KinesisAsyncClient kinesisClient = KinesisAsyncClient.create()) {
            listStreams(kinesisClient);
        }
    }

    /**
     * Lists up to 10 Kinesis data streams in the current account and Region.
     *
     * @param kinesisClient the {@link KinesisAsyncClient} to use
     */
    public static void listStreams(KinesisAsyncClient kinesisClient) {
        logger.info("Hello, Amazon Kinesis! Let's list some of your streams:");
        // The request limit sets the page size. The paginator would still fetch every
        // page, so the publisher limit below stops after the first 10 stream names.
        ListStreamsRequest request = ListStreamsRequest.builder()
            .limit(10)
            .build();

        AtomicInteger count = new AtomicInteger();
        try {
            kinesisClient.listStreamsPaginator(request)
                .streamNames()
                .limit(10)
                .subscribe(name -> {
                    logger.info("  Stream: {}", name);
                    count.incrementAndGet();
                })
                .join();

            if (count.get() == 0) {
                logger.info("No streams found in your account.");
            } else {
                logger.info("Found {} stream(s).", count.get());
            }
        } catch (CompletionException e) {
            if (e.getCause() instanceof LimitExceededException) {
                logger.error("The request rate is too high. Wait briefly and then retry.");
            }
            throw e;
        }
    }
}
```
+  For API details, see [ListStreams](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListStreams) in *AWS SDK for Java 2.x API Reference*.

## Basics
<a name="basics"></a>

### Learn the basics
<a name="kinesis_Scenario_GettingStarted_java_2_topic"></a>

The following code example shows how to:
+ Create a stream and wait for it to become ACTIVE.
+ List streams and verify creation.
+ Describe stream summary to get metadata.
+ List shards in the stream.
+ Batch put records using PutRecords.
+ Get a shard iterator and read records.
+ Add tags to the stream.
+ List tags for the stream.
+ Remove tags from the stream.
+ Register an enhanced fan-out consumer.
+ Deregister the consumer.
+ Clean up all resources.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).
Run a scenario that demonstrates Kinesis basics.

```java
/**
 * Demonstrates Amazon Kinesis Data Streams basics: list and inspect streams
 * and shards, write a batch of records, read them back with a shard iterator,
 * manage tags, and register and deregister an enhanced fan-out consumer.
 * <p>
 * The scenario creates a stream during setup and deletes it during cleanup.
 * </p>
 */
public class KinesisScenario {

    private static final Logger logger = LoggerFactory.getLogger(KinesisScenario.class);
    private static final String DASHES = "-".repeat(80);
    private static final String CONSUMER_NAME = "sdk-example-consumer";

    public static void main(String[] args) {
        try (KinesisActions actions = new KinesisActions()) {
            runScenario(actions);
        } catch (RuntimeException e) {
            // Log the failure, then rethrow so the process exits with a nonzero status.
            logger.error("The Kinesis scenario failed: {}", e.getMessage());
            throw e;
        }
    }

    /**
     * Runs the scenario steps in order and always cleans up the resources it created.
     *
     * @param actions the {@link KinesisActions} wrapper used to call Kinesis
     */
    public static void runScenario(KinesisActions actions) {
        String streamName = "sdk-example-stream-" + UUID.randomUUID().toString().substring(0, 8);
        boolean streamCreated = false;
        String consumerArn = null;
        RuntimeException failure = null;

        logger.info(DASHES);
        logger.info("Welcome to the Amazon Kinesis Data Streams Scenario.");
        logger.info("This scenario demonstrates advanced stream management, batch data");
        logger.info("ingestion, shard inspection, tagging, and enhanced fan-out consumers.");
        logger.info(DASHES);

        try {
            // Setup: create a stream with one shard and wait for it to become ACTIVE.
            logger.info("Setting up resources...");
            logger.info("Creating Kinesis stream: {}", streamName);
            actions.createStreamAsync(streamName, 1).join();
            streamCreated = true;
            logger.info("Waiting for stream to become ACTIVE...");
            actions.waitForStreamActiveAsync(streamName).join();
            logger.info("Stream is now ACTIVE.");
            logger.info(DASHES);

            // Step 1: List streams and verify that the new stream is present.
            logger.info("Step 1: Listing streams in your account...");
            List<StreamSummary> streams = actions.listStreamsAsync().join();
            boolean found = false;
            for (StreamSummary stream : streams) {
                logger.info("  Stream: {} (Status: {}, Mode: {})", stream.streamName(),
                    stream.streamStatus(),
                    stream.streamModeDetails() == null ? "UNKNOWN" : stream.streamModeDetails().streamMode());
                found = found || streamName.equals(stream.streamName());
            }
            logger.info("Found {} stream(s). Our scenario stream is {}.", streams.size(),
                found ? "present" : "not yet listed");
            logger.info(DASHES);

            // Step 2: Describe the stream summary and save the stream ARN.
            logger.info("Step 2: Describing stream summary...");
            StreamDescriptionSummary summary = actions.describeStreamSummaryAsync(streamName).join();
            String streamArn = summary.streamARN();
            logger.info("  Stream Name: {}", summary.streamName());
            logger.info("  Stream ARN: {}", streamArn);
            logger.info("  Status: {}", summary.streamStatus());
            logger.info("  Retention Period: {} hours", summary.retentionPeriodHours());
            logger.info("  Open Shard Count: {}", summary.openShardCount());
            logger.info("  Encryption: {}", summary.encryptionType());
            logger.info("  Stream Mode: {}",
                summary.streamModeDetails() == null ? "UNKNOWN" : summary.streamModeDetails().streamMode());
            logger.info(DASHES);

            // Step 3: List the shards and save the first shard ID.
            logger.info("Step 3: Listing shards in the stream...");
            List<Shard> shards = actions.listShardsAsync(streamName).join();
            for (Shard shard : shards) {
                logger.info("  Shard ID: {}", shard.shardId());
                logger.info("    Hash Key Range: {} - {}", shard.hashKeyRange().startingHashKey(),
                    shard.hashKeyRange().endingHashKey());
                logger.info("    Starting Sequence Number: {}",
                    shard.sequenceNumberRange().startingSequenceNumber());
            }
            logger.info("Found {} shard(s).", shards.size());
            String shardId = shards.get(0).shardId();
            logger.info(DASHES);

            // Step 4: Write a batch of simulated sensor readings with PutRecords.
            logger.info("Step 4: Putting 5 records into the stream using PutRecords...");
            List<PutRecordsRequestEntry> entries = new ArrayList<>();
            for (String[] reading : sensorReadings()) {
                entries.add(PutRecordsRequestEntry.builder()
                    .partitionKey(reading[0])
                    .data(SdkBytes.fromUtf8String(reading[1]))
                    .build());
            }
            PutRecordsResponse putResponse = actions.putRecordsAsync(streamName, entries).join();
            List<PutRecordsResultEntry> results = putResponse.records();
            for (int i = 0; i < results.size(); i++) {
                PutRecordsResultEntry result = results.get(i);
                if (result.errorCode() == null) {
                    logger.info("  Record {}: ShardId={}, SequenceNumber={}", i + 1, result.shardId(),
                        result.sequenceNumber());
                } else {
                    logger.warn("  Record {} failed: {} - {}", i + 1, result.errorCode(),
                        result.errorMessage());
                }
            }
            int recordsWritten = results.size() - putResponse.failedRecordCount();
            logger.info("Successfully put {} record(s) with {} failures.",
                recordsWritten, putResponse.failedRecordCount());
            if (recordsWritten == 0) {
                // Nothing was accepted, so there is nothing to read back. Fail the
                // scenario; the cleanup below still runs.
                throw new IllegalStateException("Kinesis rejected all " + results.size()
                    + " records in the PutRecords batch.");
            }
            logger.info(DASHES);

            // Step 5: Get a shard iterator and read the records back.
            logger.info("Step 5: Getting shard iterator (TRIM_HORIZON) and reading records...");
            String shardIterator = actions.getShardIteratorAsync(streamName, shardId,
                ShardIteratorType.TRIM_HORIZON).join();
            logger.info("  Obtained shard iterator for {}.", shardId);
            logger.info("  Reading records from the stream...");
            int recordsRead = readRecords(actions, shardIterator, recordsWritten);
            if (recordsRead < recordsWritten) {
                logger.info("Read {} of {} record(s). Fewer records than written were returned "
                    + "because new records can take a few seconds to become readable.",
                    recordsRead, recordsWritten);
            } else {
                logger.info("Read {} record(s) from the stream.", recordsRead);
            }
            logger.info(DASHES);

            // Step 6: Add tags to the stream.
            logger.info("Step 6: Adding tags to the stream...");
            Map<String, String> tags = new LinkedHashMap<>();
            tags.put("Project", "kinesis-demo");
            tags.put("Environment", "development");
            tags.put("CostCenter", "12345");
            actions.addTagsToStreamAsync(streamName, tags).join();
            tags.forEach((key, value) -> logger.info("  Added tag: {} = {}", key, value));
            logger.info("Tags added successfully. Tags help you organize and track costs for streams.");
            logger.info(DASHES);

            // Step 7: List the tags on the stream.
            logger.info("Step 7: Listing tags for the stream...");
            List<Tag> streamTags = actions.listTagsForStreamAsync(streamName).join();
            streamTags.forEach(tag -> logger.info("  Tag: {} = {}", tag.key(), tag.value()));
            logger.info("Found {} tag(s).", streamTags.size());
            logger.info(DASHES);

            // Step 8: Remove a tag and verify the remaining tags.
            logger.info("Step 8: Removing the CostCenter tag from the stream...");
            actions.removeTagsFromStreamAsync(streamName, List.of("CostCenter")).join();
            logger.info("Tag removed successfully.");
            logger.info("Verifying remaining tags...");
            List<Tag> remainingTags = actions.listTagsForStreamAsync(streamName).join();
            remainingTags.forEach(tag -> logger.info("  Tag: {} = {}", tag.key(), tag.value()));
            logger.info("Confirmed: {} tag(s) remaining after removal.", remainingTags.size());
            logger.info(DASHES);

            // Step 9: Register an enhanced fan-out consumer and wait for it to become ACTIVE.
            logger.info("Step 9: Registering an enhanced fan-out consumer...");
            Consumer consumer = actions.registerStreamConsumerAsync(streamArn, CONSUMER_NAME).join();
            consumerArn = consumer.consumerARN();
            logger.info("  Consumer Name: {}", consumer.consumerName());
            logger.info("  Consumer ARN: {}", consumerArn);
            logger.info("  Status: {}", consumer.consumerStatus());
            logger.info("Waiting for consumer to become ACTIVE...");
            waitForConsumerActive(actions, consumerArn);
            logger.info("Enhanced fan-out consumer registered successfully.");
            logger.info("Each enhanced fan-out consumer gets dedicated read throughput of "
                + "2 MiB/second per shard.");
            logger.info(DASHES);

            // Step 10: Deregister the consumer.
            logger.info("Step 10: Deregistering the enhanced fan-out consumer...");
            actions.deregisterStreamConsumerAsync(consumerArn).join();
            consumerArn = null;
            logger.info("Consumer '{}' deregistered successfully.", CONSUMER_NAME);
            logger.info("Enhanced fan-out charges will stop for this consumer.");
            logger.info(DASHES);

        } catch (RuntimeException e) {
            logger.error("The scenario encountered an error: {}", e.getMessage());
            failure = e;
        }

        List<RuntimeException> cleanupErrors = new ArrayList<>();
        List<String> leftovers = cleanUp(actions, streamName, streamCreated, consumerArn, cleanupErrors);
        if (!leftovers.isEmpty()) {
            String message = "Cleanup was incomplete. Check for and delete these resources: "
                + String.join(", ", leftovers);
            logger.error(message);
            cleanupErrors.add(new IllegalStateException(message));
        }
        for (RuntimeException cleanupError : cleanupErrors) {
            if (failure == null) {
                failure = cleanupError;
            } else {
                // Keep the original scenario error as the main failure.
                failure.addSuppressed(cleanupError);
            }
        }
        if (failure != null) {
            throw failure;
        }

        logger.info("Amazon Kinesis Data Streams scenario complete!");
    }

    /**
     * Reads records with GetRecords until the expected number of records is
     * returned or the attempts are used up.
     */
    private static int readRecords(KinesisActions actions, String shardIterator, int expected) {
        int recordsRead = 0;
        String iterator = shardIterator;
        for (int attempt = 0; attempt < 10 && recordsRead < expected && iterator != null; attempt++) {
            GetRecordsResponse response = actions.getRecordsAsync(iterator, 25).join();
            for (Record record : response.records()) {
                recordsRead++;
                logger.info("  Record {}: {}", recordsRead, record.data().asUtf8String());
            }
            iterator = response.nextShardIterator();
            if (recordsRead < expected) {
                // Newly written records can take a moment to become readable, and a
                // GetRecords call can return an empty batch, so pause before polling again.
                sleep(1000);
            }
        }
        return recordsRead;
    }

    /**
     * Polls DescribeStreamConsumer until the consumer is ACTIVE. The SDK has no
     * waiter for stream consumers.
     */
    private static void waitForConsumerActive(KinesisActions actions, String consumerArn) {
        for (int attempt = 0; attempt < 30; attempt++) {
            ConsumerStatus status = actions.describeStreamConsumerAsync(consumerArn).join().consumerStatus();
            if (status == ConsumerStatus.ACTIVE) {
                logger.info("  Consumer status: {}", status);
                return;
            }
            // Consumer registration takes several seconds, so wait between status checks.
            sleep(2000);
        }
        throw new IllegalStateException("Consumer did not become ACTIVE within 60 seconds.");
    }

    /**
     * Deletes the resources that the scenario created. Each step has its own
     * try/catch so that a failure does not hide the original error.
     * A resource that no longer exists counts as deleted. A consumer that could not be
     * deregistered is not listed once its parent stream is confirmed deleted, but its
     * error is still added to {@code errors} so the caller sees it.
     *
     * @param errors receives the errors raised by cleanup steps
     * @return descriptions of the resources that may still need manual deletion
     */
    private static List<String> cleanUp(KinesisActions actions, String streamName, boolean streamCreated,
                                String consumerArn, List<RuntimeException> errors) {
        logger.info(DASHES);
        logger.info("Cleaning up resources...");
        List<String> leftovers = new ArrayList<>();
        String consumerLeftover = null;
        if (consumerArn != null) {
            logger.info("Ensuring consumer is deregistered...");
            try {
                actions.deregisterStreamConsumerAsync(consumerArn).join();
                logger.info("  Consumer deregistered.");
            } catch (CompletionException e) {
                if (e.getCause() instanceof ResourceNotFoundException) {
                    logger.info("  Consumer already deregistered.");
                } else {
                    logger.warn("  Failed to deregister consumer: {}", e.getMessage());
                    consumerLeftover = "consumer " + consumerArn;
                    errors.add(e);
                }
            }
        }
        boolean streamGone = !streamCreated;
        if (streamCreated) {
            try {
                logger.info("Deleting stream: {}", streamName);
                actions.deleteStreamAsync(streamName).join();
                logger.info("Waiting for stream deletion to complete...");
                actions.waitForStreamDeletedAsync(streamName).join();
                logger.info("Stream deleted successfully.");
                streamGone = true;
            } catch (CompletionException e) {
                if (e.getCause() instanceof ResourceNotFoundException) {
                    logger.info("Stream {} was already deleted.", streamName);
                    streamGone = true;
                } else {
                    logger.warn("Failed to delete stream {}: {}", streamName, e.getMessage());
                    leftovers.add("stream " + streamName);
                    errors.add(e);
                }
            }
        }
        // Deleting a stream also removes its consumers.
        if (consumerLeftover != null && !(streamCreated && streamGone)) {
            leftovers.add(0, consumerLeftover);
        }
        logger.info(DASHES);
        return leftovers;
    }

    /**
     * Returns static sample IoT sensor readings (not live data) as
     * {partition key, JSON payload} pairs.
     * The sensor ID is the partition key so that readings from the same sensor
     * go to the same shard.
     */
    private static List<String[]> sensorReadings() {
        return List.of(
            new String[]{"sensor-001",
                "{\"sensor_id\": \"sensor-001\", \"temperature\": 72.5, \"timestamp\": \"2024-01-15T10:00:00Z\"}"},
            new String[]{"sensor-002",
                "{\"sensor_id\": \"sensor-002\", \"temperature\": 68.3, \"timestamp\": \"2024-01-15T10:00:01Z\"}"},
            new String[]{"sensor-001",
                "{\"sensor_id\": \"sensor-001\", \"temperature\": 73.1, \"timestamp\": \"2024-01-15T10:00:02Z\"}"},
            new String[]{"sensor-003",
                "{\"sensor_id\": \"sensor-003\", \"temperature\": 75.8, \"timestamp\": \"2024-01-15T10:00:03Z\"}"},
            new String[]{"sensor-002",
                "{\"sensor_id\": \"sensor-002\", \"temperature\": 67.9, \"timestamp\": \"2024-01-15T10:00:04Z\"}"});
    }

    private static void sleep(long millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Interrupted while waiting.", e);
        }
    }
}
```
A wrapper class for Kinesis SDK methods.

```java
/**
 * Wrapper class for Amazon Kinesis Data Streams operations that uses the
 * asynchronous {@link KinesisAsyncClient}.
 * <p>
 * Each method returns a {@link CompletableFuture}. Failures are handled in
 * {@code exceptionally()}: the most relevant service exception is rethrown as a
 * {@link CompletionException} with an actionable message, and the original
 * service exception is kept as the cause.
 * </p>
 * <p>
 * Each instance owns its own client. Call {@link #close()} (or use
 * try-with-resources) when you are done so that the client releases its HTTP
 * connections and threads.
 * </p>
 */
public class KinesisActions implements AutoCloseable {

    private static final Logger logger = LoggerFactory.getLogger(KinesisActions.class);
    private static final int LIST_SHARDS_MAX_ATTEMPTS = 16;
    private static final Duration DEFAULT_LIST_SHARDS_RETRY_DELAY = Duration.ofSeconds(2);

    private final Duration listShardsRetryDelay;
    private KinesisAsyncClient kinesisAsyncClient;

    /**
     * Creates a wrapper that builds its own Kinesis client on first use.
     */
    public KinesisActions() {
        this(null, DEFAULT_LIST_SHARDS_RETRY_DELAY);
    }

    /**
     * Creates a wrapper around an existing client and a custom ListShards retry
     * delay. Use this constructor in tests to supply a fake client.
     *
     * @param client               the client to use, or null to build one on first use
     * @param listShardsRetryDelay the pause between ListShards retries
     */
    public KinesisActions(KinesisAsyncClient client, Duration listShardsRetryDelay) {
        this.kinesisAsyncClient = client;
        this.listShardsRetryDelay = listShardsRetryDelay;
    }

    /**
     * Retrieves this instance's asynchronous Kinesis client, creating it on first use.
     *
     * @return the {@link KinesisAsyncClient}
     */
    private synchronized KinesisAsyncClient getAsyncClient() {
        if (kinesisAsyncClient == null) {
            // Pass the builder, not a built client, so closing the Kinesis client
            // also closes the HTTP client and releases its Netty threads.
            NettyNioAsyncHttpClient.Builder httpClientBuilder = NettyNioAsyncHttpClient.builder()
                .protocol(Protocol.HTTP1_1)
                .maxConcurrency(100)
                .connectionTimeout(Duration.ofSeconds(60))
                .readTimeout(Duration.ofSeconds(60))
                .writeTimeout(Duration.ofSeconds(60));

            ClientOverrideConfiguration overrideConfig = ClientOverrideConfiguration.builder()
                .apiCallTimeout(Duration.ofMinutes(2))
                .apiCallAttemptTimeout(Duration.ofSeconds(90))
                .retryStrategy(RetryMode.STANDARD)
                .build();

            kinesisAsyncClient = KinesisAsyncClient.builder()
                .httpClientBuilder(httpClientBuilder)
                .overrideConfiguration(overrideConfig)
                .build();
        }
        return kinesisAsyncClient;
    }

    /**
     * Closes this instance's Kinesis client. A later call creates a new client.
     */
    @Override
    public synchronized void close() {
        if (kinesisAsyncClient != null) {
            kinesisAsyncClient.close();
            kinesisAsyncClient = null;
        }
    }

    /**
     * Creates a provisioned Kinesis data stream.
     *
     * @param streamName the name of the stream to create
     * @param shardCount the number of shards for the stream
     * @return a {@link CompletableFuture} that contains the {@link CreateStreamResponse}
     */
    public CompletableFuture<CreateStreamResponse> createStreamAsync(String streamName, int shardCount) {
        CreateStreamRequest request = CreateStreamRequest.builder()
            .streamName(streamName)
            .shardCount(shardCount)
            .build();

        return getAsyncClient().createStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' already exists or is being created.", cause);
                }
                if (cause instanceof LimitExceededException) {
                    throw new CompletionException(
                        "The shard or stream limit for this account was reached. "
                            + "Delete unused streams or request a limit increase.", cause);
                }
                throw new CompletionException("Failed to create stream: " + cause.getMessage(), cause);
            });
    }

    /**
     * Waits until a stream is ACTIVE by using the SDK waiter.
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that completes when the stream is ACTIVE
     */
    public CompletableFuture<WaiterResponse<DescribeStreamResponse>> waitForStreamActiveAsync(String streamName) {
        DescribeStreamRequest request = DescribeStreamRequest.builder()
            .streamName(streamName)
            .build();

        return getAsyncClient().waiter().waitUntilStreamExists(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                throw new CompletionException(
                    "Stream '" + streamName + "' did not become ACTIVE: " + cause.getMessage(), cause);
            });
    }

    /**
     * Lists all streams in the account and Region by using the async paginator.
     *
     * @return a {@link CompletableFuture} that contains the list of {@link StreamSummary} objects
     */
    public CompletableFuture<List<StreamSummary>> listStreamsAsync() {
        ListStreamsRequest request = ListStreamsRequest.builder()
            .limit(100)
            .build();

        // The subscriber callback runs on SDK threads, so collect into a thread-safe list.
        List<StreamSummary> streams = Collections.synchronizedList(new ArrayList<>());
        return getAsyncClient().listStreamsPaginator(request)
            .streamSummaries()
            .subscribe(streams::add)
            .handle((ignored, exception) -> {
                if (exception != null) {
                    Throwable cause = unwrap(exception);
                    if (cause instanceof LimitExceededException) {
                        throw new CompletionException(
                            "The request rate is too high. Wait briefly and then retry.", cause);
                    }
                    throw new CompletionException("Failed to list streams: " + cause.getMessage(), cause);
                }
                return streams;
            });
    }

    /**
     * Gets a summary description of a stream without listing its shards.
     *
     * @param streamName the name of the stream to describe
     * @return a {@link CompletableFuture} that contains the {@link StreamDescriptionSummary}
     */
    public CompletableFuture<StreamDescriptionSummary> describeStreamSummaryAsync(String streamName) {
        DescribeStreamSummaryRequest request = DescribeStreamSummaryRequest.builder()
            .streamName(streamName)
            .build();

        return getAsyncClient().describeStreamSummary(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found. Check the stream name.", cause);
                }
                throw new CompletionException("Failed to describe stream: " + cause.getMessage(), cause);
            })
            .thenApply(DescribeStreamSummaryResponse::streamDescriptionSummary);
    }

    /**
     * Lists all shards in a stream. The async client has no paginator for
     * ListShards, so this method follows {@code nextToken} manually.
     * <p>
     * A newly created stream can report ACTIVE before its shards can be listed.
     * ListShards is eventually consistent, so for a short time it can fail with
     * {@link ResourceInUseException} (the stream is still CREATING) or
     * {@link ResourceNotFoundException}. This method retries on those errors
     * every 2 seconds by default, for up to 16 attempts.
     * </p>
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that contains the list of {@link Shard} objects
     */
    public CompletableFuture<List<Shard>> listShardsAsync(String streamName) {
        return listShardsWithRetry(streamName, 1)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found. Verify that it is ACTIVE.", cause);
                }
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' is still being created. Wait and then retry.", cause);
                }
                throw new CompletionException("Failed to list shards: " + cause.getMessage(), cause);
            });
    }

    private CompletableFuture<List<Shard>> listShardsWithRetry(String streamName, int attempt) {
        return listShardsPage(streamName, null, new ArrayList<>())
            .handle((shards, exception) -> {
                if (exception == null) {
                    return CompletableFuture.completedFuture(shards);
                }
                Throwable cause = unwrap(exception);
                boolean notReady = cause instanceof ResourceInUseException
                    || cause instanceof ResourceNotFoundException;
                if (notReady && attempt < LIST_SHARDS_MAX_ATTEMPTS) {
                    logger.info("Stream '{}' is not ready for ListShards yet. Retrying...", streamName);
                    // Wait without blocking a thread, then list the shards again from the first page.
                    Executor delay = CompletableFuture.delayedExecutor(
                        listShardsRetryDelay.toMillis(), TimeUnit.MILLISECONDS);
                    return CompletableFuture.runAsync(() -> { }, delay)
                        .thenCompose(ignored -> listShardsWithRetry(streamName, attempt + 1));
                }
                return CompletableFuture.<List<Shard>>failedFuture(cause);
            })
            .thenCompose(Function.identity());
    }

    private CompletableFuture<List<Shard>> listShardsPage(String streamName, String nextToken,
                                                          List<Shard> shards) {
        // A request that includes nextToken must not also include the stream name.
        ListShardsRequest request = nextToken == null
            ? ListShardsRequest.builder().streamName(streamName).build()
            : ListShardsRequest.builder().nextToken(nextToken).build();

        return getAsyncClient().listShards(request)
            .thenCompose(response -> {
                shards.addAll(response.shards());
                if (response.nextToken() != null) {
                    return listShardsPage(streamName, response.nextToken(), shards);
                }
                return CompletableFuture.completedFuture(shards);
            });
    }

    /**
     * Writes a batch of records to a stream in a single call.
     * <p>
     * A response can complete normally even when some records failed. Check
     * {@link PutRecordsResponse#failedRecordCount()} and resend the failed records.
     * </p>
     *
     * @param streamName the name of the stream
     * @param records    the records to write
     * @return a {@link CompletableFuture} that contains the {@link PutRecordsResponse}
     */
    public CompletableFuture<PutRecordsResponse> putRecordsAsync(String streamName,
                                                                 List<PutRecordsRequestEntry> records) {
        PutRecordsRequest request = PutRecordsRequest.builder()
            .streamName(streamName)
            .records(records)
            .build();

        return getAsyncClient().putRecords(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof InvalidArgumentException) {
                    throw new CompletionException(
                        "A parameter is invalid. Each record must be 1 MiB or less, "
                            + "and each request 5 MiB or less.", cause);
                }
                if (cause instanceof ProvisionedThroughputExceededException) {
                    throw new CompletionException(
                        "The write rate exceeds the stream's shard capacity. "
                            + "Back off and retry, or add shards.", cause);
                }
                throw new CompletionException("Failed to put records: " + cause.getMessage(), cause);
            });
    }

    /**
     * Gets a shard iterator for reading records from a shard.
     *
     * @param streamName        the name of the stream
     * @param shardId           the ID of the shard
     * @param shardIteratorType where in the shard to start reading
     * @return a {@link CompletableFuture} that contains the shard iterator
     */
    public CompletableFuture<String> getShardIteratorAsync(String streamName, String shardId,
                                                           ShardIteratorType shardIteratorType) {
        GetShardIteratorRequest request = GetShardIteratorRequest.builder()
            .streamName(streamName)
            .shardId(shardId)
            .shardIteratorType(shardIteratorType)
            .build();

        return getAsyncClient().getShardIterator(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream or shard '" + shardId + "' was not found. Verify the shard ID.", cause);
                }
                throw new CompletionException("Failed to get shard iterator: " + cause.getMessage(), cause);
            })
            .thenApply(GetShardIteratorResponse::shardIterator);
    }

    /**
     * Reads records from a shard by using a shard iterator.
     *
     * @param shardIterator the shard iterator
     * @param limit         the maximum number of records to return
     * @return a {@link CompletableFuture} that contains the {@link GetRecordsResponse}
     */
    public CompletableFuture<GetRecordsResponse> getRecordsAsync(String shardIterator, int limit) {
        GetRecordsRequest request = GetRecordsRequest.builder()
            .shardIterator(shardIterator)
            .limit(limit)
            .build();

        return getAsyncClient().getRecords(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ExpiredIteratorException) {
                    throw new CompletionException(
                        "The shard iterator expired (iterators last 5 minutes). "
                            + "Get a new shard iterator and read again.", cause);
                }
                if (cause instanceof ProvisionedThroughputExceededException) {
                    throw new CompletionException(
                        "The read rate exceeds the shard's capacity. Back off and retry.", cause);
                }
                throw new CompletionException("Failed to get records: " + cause.getMessage(), cause);
            });
    }

    /**
     * Adds or updates tags on a stream.
     *
     * @param streamName the name of the stream
     * @param tags       the tag keys and values to add
     * @return a {@link CompletableFuture} that contains the {@link AddTagsToStreamResponse}
     */
    public CompletableFuture<AddTagsToStreamResponse> addTagsToStreamAsync(String streamName,
                                                                           Map<String, String> tags) {
        AddTagsToStreamRequest request = AddTagsToStreamRequest.builder()
            .streamName(streamName)
            .tags(tags)
            .build();

        return getAsyncClient().addTagsToStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' does not exist for tagging.", cause);
                }
                throw new CompletionException("Failed to add tags: " + cause.getMessage(), cause);
            });
    }

    /**
     * Lists all tags on a stream. ListTagsForStream has no paginator, so this
     * method requests the next page while {@code hasMoreTags} is true.
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that contains the list of {@link Tag} objects
     */
    public CompletableFuture<List<Tag>> listTagsForStreamAsync(String streamName) {
        return listTagsPage(streamName, null, new ArrayList<>());
    }

    private CompletableFuture<List<Tag>> listTagsPage(String streamName, String exclusiveStartTagKey,
                                                      List<Tag> tags) {
        ListTagsForStreamRequest request = ListTagsForStreamRequest.builder()
            .streamName(streamName)
            .exclusiveStartTagKey(exclusiveStartTagKey)
            .build();

        return getAsyncClient().listTagsForStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found when listing tags.", cause);
                }
                throw new CompletionException("Failed to list tags: " + cause.getMessage(), cause);
            })
            .thenCompose(response -> {
                tags.addAll(response.tags());
                if (Boolean.TRUE.equals(response.hasMoreTags()) && !response.tags().isEmpty()) {
                    String lastKey = response.tags().get(response.tags().size() - 1).key();
                    return listTagsPage(streamName, lastKey, tags);
                }
                return CompletableFuture.completedFuture(tags);
            });
    }

    /**
     * Removes tags from a stream.
     *
     * @param streamName the name of the stream
     * @param tagKeys    the keys of the tags to remove
     * @return a {@link CompletableFuture} that contains the {@link RemoveTagsFromStreamResponse}
     */
    public CompletableFuture<RemoveTagsFromStreamResponse> removeTagsFromStreamAsync(String streamName,
                                                                                     List<String> tagKeys) {
        RemoveTagsFromStreamRequest request = RemoveTagsFromStreamRequest.builder()
            .streamName(streamName)
            .tagKeys(tagKeys)
            .build();

        return getAsyncClient().removeTagsFromStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' does not exist for tag removal.", cause);
                }
                throw new CompletionException("Failed to remove tags: " + cause.getMessage(), cause);
            });
    }

    /**
     * Registers an enhanced fan-out consumer with a stream.
     *
     * @param streamArn    the ARN of the stream
     * @param consumerName the name of the consumer
     * @return a {@link CompletableFuture} that contains the registered {@link Consumer}
     */
    public CompletableFuture<Consumer> registerStreamConsumerAsync(String streamArn, String consumerName) {
        RegisterStreamConsumerRequest request = RegisterStreamConsumerRequest.builder()
            .streamARN(streamArn)
            .consumerName(consumerName)
            .build();

        return getAsyncClient().registerStreamConsumer(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Consumer '" + consumerName + "' already exists or the stream is not available.",
                        cause);
                }
                throw new CompletionException("Failed to register consumer: " + cause.getMessage(), cause);
            })
            .thenApply(RegisterStreamConsumerResponse::consumer);
    }

    /**
     * Describes a registered stream consumer.
     *
     * @param consumerArn the ARN of the consumer
     * @return a {@link CompletableFuture} that contains the {@link ConsumerDescription}
     */
    public CompletableFuture<ConsumerDescription> describeStreamConsumerAsync(String consumerArn) {
        DescribeStreamConsumerRequest request = DescribeStreamConsumerRequest.builder()
            .consumerARN(consumerArn)
            .build();

        return getAsyncClient().describeStreamConsumer(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "The consumer was not found. Check the consumer ARN.", cause);
                }
                throw new CompletionException("Failed to describe consumer: " + cause.getMessage(), cause);
            })
            .thenApply(DescribeStreamConsumerResponse::consumerDescription);
    }

    /**
     * Deregisters an enhanced fan-out consumer from a stream.
     *
     * @param consumerArn the ARN of the consumer
     * @return a {@link CompletableFuture} that contains the {@link DeregisterStreamConsumerResponse}
     */
    public CompletableFuture<DeregisterStreamConsumerResponse> deregisterStreamConsumerAsync(String consumerArn) {
        DeregisterStreamConsumerRequest request = DeregisterStreamConsumerRequest.builder()
            .consumerARN(consumerArn)
            .build();

        return getAsyncClient().deregisterStreamConsumer(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "The consumer was already deregistered or does not exist.", cause);
                }
                throw new CompletionException("Failed to deregister consumer: " + cause.getMessage(), cause);
            });
    }

    /**
     * Deletes a stream, including any registered consumers.
     *
     * @param streamName the name of the stream to delete
     * @return a {@link CompletableFuture} that contains the {@link DeleteStreamResponse}
     */
    public CompletableFuture<DeleteStreamResponse> deleteStreamAsync(String streamName) {
        DeleteStreamRequest request = DeleteStreamRequest.builder()
            .streamName(streamName)
            .enforceConsumerDeletion(true)
            .build();

        return getAsyncClient().deleteStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found. It may already be deleted.", cause);
                }
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' is still being created or updated. "
                            + "Wait until it is ACTIVE and then delete it.", cause);
                }
                throw new CompletionException("Failed to delete stream: " + cause.getMessage(), cause);
            });
    }

    /**
     * Waits until a stream is deleted by using the SDK waiter.
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that completes when the stream no longer exists
     */
    public CompletableFuture<WaiterResponse<DescribeStreamResponse>> waitForStreamDeletedAsync(String streamName) {
        DescribeStreamRequest request = DescribeStreamRequest.builder()
            .streamName(streamName)
            .build();

        return getAsyncClient().waiter().waitUntilStreamNotExists(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                throw new CompletionException(
                    "Stream '" + streamName + "' was not deleted: " + cause.getMessage(), cause);
            });
    }

    /**
     * Returns the underlying cause of an async failure, which the SDK wraps
     * in a {@link CompletionException}.
     */
    private static Throwable unwrap(Throwable exception) {
        if (exception instanceof CompletionException && exception.getCause() != null) {
            return exception.getCause();
        }
        return exception;
    }
}
```
+ For API details, see the following topics in *AWS SDK for Java 2.x API Reference*.
  + [AddTagsToStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/AddTagsToStream)
  + [CreateStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/CreateStream)
  + [DeleteStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DeleteStream)
  + [DeregisterStreamConsumer](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DeregisterStreamConsumer)
  + [DescribeStreamSummary](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DescribeStreamSummary)
  + [GetRecords](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/GetRecords)
  + [GetShardIterator](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/GetShardIterator)
  + [ListShards](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListShards)
  + [ListStreams](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListStreams)
  + [ListTagsForStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListTagsForStream)
  + [PutRecord](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/PutRecord)
  + [PutRecords](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/PutRecords)
  + [RegisterStreamConsumer](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/RegisterStreamConsumer)
  + [RemoveTagsFromStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/RemoveTagsFromStream)

## Actions
<a name="actions"></a>

### `AddTagsToStream`
<a name="kinesis_AddTagsToStream_java_2_topic"></a>

The following code example shows how to use `AddTagsToStream`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Adds or updates tags on a stream.
     *
     * @param streamName the name of the stream
     * @param tags       the tag keys and values to add
     * @return a {@link CompletableFuture} that contains the {@link AddTagsToStreamResponse}
     */
    public CompletableFuture<AddTagsToStreamResponse> addTagsToStreamAsync(String streamName,
                                                                           Map<String, String> tags) {
        AddTagsToStreamRequest request = AddTagsToStreamRequest.builder()
            .streamName(streamName)
            .tags(tags)
            .build();

        return getAsyncClient().addTagsToStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' does not exist for tagging.", cause);
                }
                throw new CompletionException("Failed to add tags: " + cause.getMessage(), cause);
            });
    }
```
+  For API details, see [AddTagsToStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/AddTagsToStream) in *AWS SDK for Java 2.x API Reference*.

### `CreateStream`
<a name="kinesis_CreateStream_java_2_topic"></a>

The following code example shows how to use `CreateStream`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.kinesis.KinesisClient;
import software.amazon.awssdk.services.kinesis.model.CreateStreamRequest;
import software.amazon.awssdk.services.kinesis.model.KinesisException;

/**
 * Before running this Java V2 code example, set up your development
 * environment, including your credentials.
 *
 * For more information, see the following documentation topic:
 *
 * https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/get-started.html
 */
public class CreateDataStream {
    public static void main(String[] args) {

        final String usage = """

                Usage:
                    <streamName>

                Where:
                    streamName - The Amazon Kinesis data stream (for example, StockTradeStream).
                """;

        if (args.length != 1) {
            System.out.println(usage);
            System.exit(1);
        }

        String streamName = args[0];
        Region region = Region.US_EAST_1;
        KinesisClient kinesisClient = KinesisClient.builder()
                .region(region)
                .build();
        createStream(kinesisClient, streamName);
        System.out.println("Done");
        kinesisClient.close();
    }

    public static void createStream(KinesisClient kinesisClient, String streamName) {
        try {
            CreateStreamRequest streamReq = CreateStreamRequest.builder()
                    .streamName(streamName)
                    .shardCount(1)
                    .build();

            kinesisClient.createStream(streamReq);

        } catch (KinesisException e) {
            System.err.println(e.getMessage());
            System.exit(1);
        }
    }
}
```
+  For API details, see [CreateStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/CreateStream) in *AWS SDK for Java 2.x API Reference*.

### `DeleteStream`
<a name="kinesis_DeleteStream_java_2_topic"></a>

The following code example shows how to use `DeleteStream`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.kinesis.KinesisClient;
import software.amazon.awssdk.services.kinesis.model.DeleteStreamRequest;
import software.amazon.awssdk.services.kinesis.model.KinesisException;

/**
 * Before running this Java V2 code example, set up your development
 * environment, including your credentials.
 *
 * For more information, see the following documentation topic:
 *
 * https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/get-started.html
 */
public class DeleteDataStream {

    public static void main(String[] args) {
        final String usage = """

                Usage:
                    <streamName>

                Where:
                    streamName - The Amazon Kinesis data stream (for example, StockTradeStream)
                """;

        if (args.length != 1) {
            System.out.println(usage);
            System.exit(1);
        }

        String streamName = args[0];
        Region region = Region.US_EAST_1;
        KinesisClient kinesisClient = KinesisClient.builder()
                .region(region)
                .build();

        deleteStream(kinesisClient, streamName);
        kinesisClient.close();
        System.out.println("Done");
    }

    public static void deleteStream(KinesisClient kinesisClient, String streamName) {
        try {
            DeleteStreamRequest delStream = DeleteStreamRequest.builder()
                    .streamName(streamName)
                    .build();

            kinesisClient.deleteStream(delStream);

        } catch (KinesisException e) {
            System.err.println(e.getMessage());
            System.exit(1);
        }
    }
}
```
+  For API details, see [DeleteStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DeleteStream) in *AWS SDK for Java 2.x API Reference*.

### `DeregisterStreamConsumer`
<a name="kinesis_DeregisterStreamConsumer_java_2_topic"></a>

The following code example shows how to use `DeregisterStreamConsumer`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Deregisters an enhanced fan-out consumer from a stream.
     *
     * @param consumerArn the ARN of the consumer
     * @return a {@link CompletableFuture} that contains the {@link DeregisterStreamConsumerResponse}
     */
    public CompletableFuture<DeregisterStreamConsumerResponse> deregisterStreamConsumerAsync(String consumerArn) {
        DeregisterStreamConsumerRequest request = DeregisterStreamConsumerRequest.builder()
            .consumerARN(consumerArn)
            .build();

        return getAsyncClient().deregisterStreamConsumer(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "The consumer was already deregistered or does not exist.", cause);
                }
                throw new CompletionException("Failed to deregister consumer: " + cause.getMessage(), cause);
            });
    }
```
+  For API details, see [DeregisterStreamConsumer](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DeregisterStreamConsumer) in *AWS SDK for Java 2.x API Reference*.

### `DescribeStreamSummary`
<a name="kinesis_DescribeStreamSummary_java_2_topic"></a>

The following code example shows how to use `DescribeStreamSummary`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Gets a summary description of a stream without listing its shards.
     *
     * @param streamName the name of the stream to describe
     * @return a {@link CompletableFuture} that contains the {@link StreamDescriptionSummary}
     */
    public CompletableFuture<StreamDescriptionSummary> describeStreamSummaryAsync(String streamName) {
        DescribeStreamSummaryRequest request = DescribeStreamSummaryRequest.builder()
            .streamName(streamName)
            .build();

        return getAsyncClient().describeStreamSummary(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found. Check the stream name.", cause);
                }
                throw new CompletionException("Failed to describe stream: " + cause.getMessage(), cause);
            })
            .thenApply(DescribeStreamSummaryResponse::streamDescriptionSummary);
    }
```
+  For API details, see [DescribeStreamSummary](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/DescribeStreamSummary) in *AWS SDK for Java 2.x API Reference*.

### `GetRecords`
<a name="kinesis_GetRecords_java_2_topic"></a>

The following code example shows how to use `GetRecords`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.kinesis.KinesisClient;
import software.amazon.awssdk.services.kinesis.model.DescribeStreamResponse;
import software.amazon.awssdk.services.kinesis.model.DescribeStreamRequest;
import software.amazon.awssdk.services.kinesis.model.Shard;
import software.amazon.awssdk.services.kinesis.model.GetShardIteratorRequest;
import software.amazon.awssdk.services.kinesis.model.GetShardIteratorResponse;
import software.amazon.awssdk.services.kinesis.model.Record;
import software.amazon.awssdk.services.kinesis.model.GetRecordsRequest;
import software.amazon.awssdk.services.kinesis.model.GetRecordsResponse;
import java.util.ArrayList;
import java.util.List;

/**
 * Before running this Java V2 code example, set up your development
 * environment, including your credentials.
 *
 * For more information, see the following documentation topic:
 *
 * https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/get-started.html
 */
public class GetRecords {
    public static void main(String[] args) {
        final String usage = """

                Usage:
                    <streamName>

                Where:
                    streamName - The Amazon Kinesis data stream to read from (for example, StockTradeStream).
                """;

        if (args.length != 1) {
            System.out.println(usage);
            System.exit(1);
        }

        String streamName = args[0];
        Region region = Region.US_EAST_1;
        KinesisClient kinesisClient = KinesisClient.builder()
                .region(region)
                .build();

        getStockTrades(kinesisClient, streamName);
        kinesisClient.close();
    }

    public static void getStockTrades(KinesisClient kinesisClient, String streamName) {
        String shardIterator;
        String lastShardId = null;
        DescribeStreamRequest describeStreamRequest = DescribeStreamRequest.builder()
                .streamName(streamName)
                .build();

        List<Shard> shards = new ArrayList<>();
        DescribeStreamResponse streamRes;
        do {
            streamRes = kinesisClient.describeStream(describeStreamRequest);
            shards.addAll(streamRes.streamDescription().shards());

            if (shards.size() > 0) {
                lastShardId = shards.get(shards.size() - 1).shardId();
            }
        } while (streamRes.streamDescription().hasMoreShards());

        GetShardIteratorRequest itReq = GetShardIteratorRequest.builder()
                .streamName(streamName)
                .shardIteratorType("TRIM_HORIZON")
                .shardId(lastShardId)
                .build();

        GetShardIteratorResponse shardIteratorResult = kinesisClient.getShardIterator(itReq);
        shardIterator = shardIteratorResult.shardIterator();

        // Continuously read data records from shard.
        List<Record> records;

        // Create new GetRecordsRequest with existing shardIterator.
        // Set maximum records to return to 1000.
        GetRecordsRequest recordsRequest = GetRecordsRequest.builder()
                .shardIterator(shardIterator)
                .limit(1000)
                .build();

        GetRecordsResponse result = kinesisClient.getRecords(recordsRequest);

        // Put result into record list. Result may be empty.
        records = result.records();

        // Print records
        for (Record record : records) {
            SdkBytes byteBuffer = record.data();
            System.out.printf("Seq No: %s - %s%n", record.sequenceNumber(), new String(byteBuffer.asByteArray()));
        }
    }
}
```
+  For API details, see [GetRecords](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/GetRecords) in *AWS SDK for Java 2.x API Reference*.

### `GetShardIterator`
<a name="kinesis_GetShardIterator_java_2_topic"></a>

The following code example shows how to use `GetShardIterator`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Gets a shard iterator for reading records from a shard.
     *
     * @param streamName        the name of the stream
     * @param shardId           the ID of the shard
     * @param shardIteratorType where in the shard to start reading
     * @return a {@link CompletableFuture} that contains the shard iterator
     */
    public CompletableFuture<String> getShardIteratorAsync(String streamName, String shardId,
                                                           ShardIteratorType shardIteratorType) {
        GetShardIteratorRequest request = GetShardIteratorRequest.builder()
            .streamName(streamName)
            .shardId(shardId)
            .shardIteratorType(shardIteratorType)
            .build();

        return getAsyncClient().getShardIterator(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream or shard '" + shardId + "' was not found. Verify the shard ID.", cause);
                }
                throw new CompletionException("Failed to get shard iterator: " + cause.getMessage(), cause);
            })
            .thenApply(GetShardIteratorResponse::shardIterator);
    }
```
+  For API details, see [GetShardIterator](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/GetShardIterator) in *AWS SDK for Java 2.x API Reference*.

### `ListShards`
<a name="kinesis_ListShards_java_2_topic"></a>

The following code example shows how to use `ListShards`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Lists all shards in a stream. The async client has no paginator for
     * ListShards, so this method follows {@code nextToken} manually.
     * <p>
     * A newly created stream can report ACTIVE before its shards can be listed.
     * ListShards is eventually consistent, so for a short time it can fail with
     * {@link ResourceInUseException} (the stream is still CREATING) or
     * {@link ResourceNotFoundException}. This method retries on those errors
     * every 2 seconds by default, for up to 16 attempts.
     * </p>
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that contains the list of {@link Shard} objects
     */
    public CompletableFuture<List<Shard>> listShardsAsync(String streamName) {
        return listShardsWithRetry(streamName, 1)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found. Verify that it is ACTIVE.", cause);
                }
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' is still being created. Wait and then retry.", cause);
                }
                throw new CompletionException("Failed to list shards: " + cause.getMessage(), cause);
            });
    }

    private CompletableFuture<List<Shard>> listShardsWithRetry(String streamName, int attempt) {
        return listShardsPage(streamName, null, new ArrayList<>())
            .handle((shards, exception) -> {
                if (exception == null) {
                    return CompletableFuture.completedFuture(shards);
                }
                Throwable cause = unwrap(exception);
                boolean notReady = cause instanceof ResourceInUseException
                    || cause instanceof ResourceNotFoundException;
                if (notReady && attempt < LIST_SHARDS_MAX_ATTEMPTS) {
                    logger.info("Stream '{}' is not ready for ListShards yet. Retrying...", streamName);
                    // Wait without blocking a thread, then list the shards again from the first page.
                    Executor delay = CompletableFuture.delayedExecutor(
                        listShardsRetryDelay.toMillis(), TimeUnit.MILLISECONDS);
                    return CompletableFuture.runAsync(() -> { }, delay)
                        .thenCompose(ignored -> listShardsWithRetry(streamName, attempt + 1));
                }
                return CompletableFuture.<List<Shard>>failedFuture(cause);
            })
            .thenCompose(Function.identity());
    }

    private CompletableFuture<List<Shard>> listShardsPage(String streamName, String nextToken,
                                                          List<Shard> shards) {
        // A request that includes nextToken must not also include the stream name.
        ListShardsRequest request = nextToken == null
            ? ListShardsRequest.builder().streamName(streamName).build()
            : ListShardsRequest.builder().nextToken(nextToken).build();

        return getAsyncClient().listShards(request)
            .thenCompose(response -> {
                shards.addAll(response.shards());
                if (response.nextToken() != null) {
                    return listShardsPage(streamName, response.nextToken(), shards);
                }
                return CompletableFuture.completedFuture(shards);
            });
    }
```
+  For API details, see [ListShards](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListShards) in *AWS SDK for Java 2.x API Reference*.

### `ListStreams`
<a name="kinesis_ListStreams_java_2_topic"></a>

The following code example shows how to use `ListStreams`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Lists all streams in the account and Region by using the async paginator.
     *
     * @return a {@link CompletableFuture} that contains the list of {@link StreamSummary} objects
     */
    public CompletableFuture<List<StreamSummary>> listStreamsAsync() {
        ListStreamsRequest request = ListStreamsRequest.builder()
            .limit(100)
            .build();

        // The subscriber callback runs on SDK threads, so collect into a thread-safe list.
        List<StreamSummary> streams = Collections.synchronizedList(new ArrayList<>());
        return getAsyncClient().listStreamsPaginator(request)
            .streamSummaries()
            .subscribe(streams::add)
            .handle((ignored, exception) -> {
                if (exception != null) {
                    Throwable cause = unwrap(exception);
                    if (cause instanceof LimitExceededException) {
                        throw new CompletionException(
                            "The request rate is too high. Wait briefly and then retry.", cause);
                    }
                    throw new CompletionException("Failed to list streams: " + cause.getMessage(), cause);
                }
                return streams;
            });
    }
```
+  For API details, see [ListStreams](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListStreams) in *AWS SDK for Java 2.x API Reference*.

### `ListTagsForStream`
<a name="kinesis_ListTagsForStream_java_2_topic"></a>

The following code example shows how to use `ListTagsForStream`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Lists all tags on a stream. ListTagsForStream has no paginator, so this
     * method requests the next page while {@code hasMoreTags} is true.
     *
     * @param streamName the name of the stream
     * @return a {@link CompletableFuture} that contains the list of {@link Tag} objects
     */
    public CompletableFuture<List<Tag>> listTagsForStreamAsync(String streamName) {
        return listTagsPage(streamName, null, new ArrayList<>());
    }

    private CompletableFuture<List<Tag>> listTagsPage(String streamName, String exclusiveStartTagKey,
                                                      List<Tag> tags) {
        ListTagsForStreamRequest request = ListTagsForStreamRequest.builder()
            .streamName(streamName)
            .exclusiveStartTagKey(exclusiveStartTagKey)
            .build();

        return getAsyncClient().listTagsForStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' was not found when listing tags.", cause);
                }
                throw new CompletionException("Failed to list tags: " + cause.getMessage(), cause);
            })
            .thenCompose(response -> {
                tags.addAll(response.tags());
                if (Boolean.TRUE.equals(response.hasMoreTags()) && !response.tags().isEmpty()) {
                    String lastKey = response.tags().get(response.tags().size() - 1).key();
                    return listTagsPage(streamName, lastKey, tags);
                }
                return CompletableFuture.completedFuture(tags);
            });
    }
```
+  For API details, see [ListTagsForStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/ListTagsForStream) in *AWS SDK for Java 2.x API Reference*.

### `PutRecord`
<a name="kinesis_PutRecord_java_2_topic"></a>

The following code example shows how to use `PutRecord`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.kinesis.KinesisClient;
import software.amazon.awssdk.services.kinesis.model.PutRecordRequest;
import software.amazon.awssdk.services.kinesis.model.KinesisException;
import software.amazon.awssdk.services.kinesis.model.DescribeStreamRequest;
import software.amazon.awssdk.services.kinesis.model.DescribeStreamResponse;

/**
 * Before running this Java V2 code example, set up your development
 * environment, including your credentials.
 *
 * For more information, see the following documentation topic:
 *
 * https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/get-started.html
 */
public class StockTradesWriter {
    public static void main(String[] args) {
        final String usage = """

                Usage:
                    <streamName>

                Where:
                    streamName - The Amazon Kinesis data stream to which records are written (for example, StockTradeStream)
                """;

        if (args.length != 1) {
            System.out.println(usage);
            System.exit(1);
        }

        String streamName = args[0];
        Region region = Region.US_EAST_1;
        KinesisClient kinesisClient = KinesisClient.builder()
                .region(region)
                .build();

        // Ensure that the Kinesis Stream is valid.
        validateStream(kinesisClient, streamName);
        setStockData(kinesisClient, streamName);
        kinesisClient.close();
    }

    public static void setStockData(KinesisClient kinesisClient, String streamName) {
        try {
            // Repeatedly send stock trades with a 100 milliseconds wait in between.
            StockTradeGenerator stockTradeGenerator = new StockTradeGenerator();

            // Put in 50 Records for this example.
            int index = 50;
            for (int x = 0; x < index; x++) {
                StockTrade trade = stockTradeGenerator.getRandomTrade();
                sendStockTrade(trade, kinesisClient, streamName);
                Thread.sleep(100);
            }

        } catch (KinesisException | InterruptedException e) {
            System.err.println(e.getMessage());
            System.exit(1);
        }
        System.out.println("Done");
    }

    private static void sendStockTrade(StockTrade trade, KinesisClient kinesisClient,
            String streamName) {
        byte[] bytes = trade.toJsonAsBytes();

        // The bytes could be null if there is an issue with the JSON serialization by
        // the Jackson JSON library.
        if (bytes == null) {
            System.out.println("Could not get JSON bytes for stock trade");
            return;
        }

        System.out.println("Putting trade: " + trade);
        PutRecordRequest request = PutRecordRequest.builder()
                .partitionKey(trade.getTickerSymbol()) // We use the ticker symbol as the partition key, explained in
                                                       // the Supplemental Information section below.
                .streamName(streamName)
                .data(SdkBytes.fromByteArray(bytes))
                .build();

        try {
            kinesisClient.putRecord(request);
        } catch (KinesisException e) {
            System.err.println(e.getMessage());
        }
    }

    private static void validateStream(KinesisClient kinesisClient, String streamName) {
        try {
            DescribeStreamRequest describeStreamRequest = DescribeStreamRequest.builder()
                    .streamName(streamName)
                    .build();

            DescribeStreamResponse describeStreamResponse = kinesisClient.describeStream(describeStreamRequest);

            if (!describeStreamResponse.streamDescription().streamStatus().toString().equals("ACTIVE")) {
                System.err.println("Stream " + streamName + " is not active. Please wait a few moments and try again.");
                System.exit(1);
            }

        } catch (KinesisException e) {
            System.err.println("Error found while describing the stream " + streamName);
            System.err.println(e);
            System.exit(1);
        }
    }
}
```
+  For API details, see [PutRecord](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/PutRecord) in *AWS SDK for Java 2.x API Reference*.

### `PutRecords`
<a name="kinesis_PutRecords_java_2_topic"></a>

The following code example shows how to use `PutRecords`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Writes a batch of records to a stream in a single call.
     * <p>
     * A response can complete normally even when some records failed. Check
     * {@link PutRecordsResponse#failedRecordCount()} and resend the failed records.
     * </p>
     *
     * @param streamName the name of the stream
     * @param records    the records to write
     * @return a {@link CompletableFuture} that contains the {@link PutRecordsResponse}
     */
    public CompletableFuture<PutRecordsResponse> putRecordsAsync(String streamName,
                                                                 List<PutRecordsRequestEntry> records) {
        PutRecordsRequest request = PutRecordsRequest.builder()
            .streamName(streamName)
            .records(records)
            .build();

        return getAsyncClient().putRecords(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof InvalidArgumentException) {
                    throw new CompletionException(
                        "A parameter is invalid. Each record must be 1 MiB or less, "
                            + "and each request 5 MiB or less.", cause);
                }
                if (cause instanceof ProvisionedThroughputExceededException) {
                    throw new CompletionException(
                        "The write rate exceeds the stream's shard capacity. "
                            + "Back off and retry, or add shards.", cause);
                }
                throw new CompletionException("Failed to put records: " + cause.getMessage(), cause);
            });
    }
```
+  For API details, see [PutRecords](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/PutRecords) in *AWS SDK for Java 2.x API Reference*.

### `RegisterStreamConsumer`
<a name="kinesis_RegisterStreamConsumer_java_2_topic"></a>

The following code example shows how to use `RegisterStreamConsumer`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Registers an enhanced fan-out consumer with a stream.
     *
     * @param streamArn    the ARN of the stream
     * @param consumerName the name of the consumer
     * @return a {@link CompletableFuture} that contains the registered {@link Consumer}
     */
    public CompletableFuture<Consumer> registerStreamConsumerAsync(String streamArn, String consumerName) {
        RegisterStreamConsumerRequest request = RegisterStreamConsumerRequest.builder()
            .streamARN(streamArn)
            .consumerName(consumerName)
            .build();

        return getAsyncClient().registerStreamConsumer(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceInUseException) {
                    throw new CompletionException(
                        "Consumer '" + consumerName + "' already exists or the stream is not available.",
                        cause);
                }
                throw new CompletionException("Failed to register consumer: " + cause.getMessage(), cause);
            })
            .thenApply(RegisterStreamConsumerResponse::consumer);
    }
```
+  For API details, see [RegisterStreamConsumer](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/RegisterStreamConsumer) in *AWS SDK for Java 2.x API Reference*.

### `RemoveTagsFromStream`
<a name="kinesis_RemoveTagsFromStream_java_2_topic"></a>

The following code example shows how to use `RemoveTagsFromStream`.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2/example_code/kinesis#code-examples).

```java
    /**
     * Removes tags from a stream.
     *
     * @param streamName the name of the stream
     * @param tagKeys    the keys of the tags to remove
     * @return a {@link CompletableFuture} that contains the {@link RemoveTagsFromStreamResponse}
     */
    public CompletableFuture<RemoveTagsFromStreamResponse> removeTagsFromStreamAsync(String streamName,
                                                                                     List<String> tagKeys) {
        RemoveTagsFromStreamRequest request = RemoveTagsFromStreamRequest.builder()
            .streamName(streamName)
            .tagKeys(tagKeys)
            .build();

        return getAsyncClient().removeTagsFromStream(request)
            .exceptionally(exception -> {
                Throwable cause = unwrap(exception);
                if (cause instanceof ResourceNotFoundException) {
                    throw new CompletionException(
                        "Stream '" + streamName + "' does not exist for tag removal.", cause);
                }
                throw new CompletionException("Failed to remove tags: " + cause.getMessage(), cause);
            });
    }
```
+  For API details, see [RemoveTagsFromStream](https://docs.aws.amazon.com/goto/SdkForJavaV2/kinesis-2013-12-02/RemoveTagsFromStream) in *AWS SDK for Java 2.x API Reference*.

## Serverless examples
<a name="serverless_examples"></a>

### Invoke a Lambda function from a Kinesis trigger
<a name="serverless_Kinesis_Lambda_java_2_topic"></a>

The following code example shows how to implement a Lambda function that receives an event triggered by receiving records from a Kinesis stream. The function retrieves the Kinesis payload, decodes from Base64, and logs the record contents.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-kinesis-to-lambda) repository.
Consuming a Kinesis event with Lambda using Java.

```java
// Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
// SPDX-License-Identifier: Apache-2.0
package example;

import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.LambdaLogger;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.events.KinesisEvent;

public class Handler implements RequestHandler<KinesisEvent, Void> {
    @Override
    public Void handleRequest(final KinesisEvent event, final Context context) {
        LambdaLogger logger = context.getLogger();
        if (event.getRecords().isEmpty()) {
            logger.log("Empty Kinesis Event received");
            return null;
        }
        for (KinesisEvent.KinesisEventRecord record : event.getRecords()) {
            try {
                logger.log("Processed Event with EventId: "+record.getEventID());
                String data = new String(record.getKinesis().getData().array());
                logger.log("Data:"+ data);
                // TODO: Do interesting work based on the new data
            }
            catch (Exception ex) {
                logger.log("An error occurred:"+ex.getMessage());
                throw ex;
            }
        }
        logger.log("Successfully processed:"+event.getRecords().size()+" records");
        return null;
    }

}
```

### Reporting batch item failures for Lambda functions with a Kinesis trigger
<a name="serverless_Kinesis_Lambda_batch_item_failures_java_2_topic"></a>

The following code example shows how to implement partial batch response for Lambda functions that receive events from a Kinesis stream. The function reports the batch item failures in the response, signaling to Lambda to retry those messages later.

**SDK for Java 2.x**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-kinesis-to-lambda-with-batch-item-handling) repository.
Reporting Kinesis batch item failures with Lambda using Java.

```java
// Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
// SPDX-License-Identifier: Apache-2.0
import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;
import com.amazonaws.services.lambda.runtime.events.KinesisEvent;
import com.amazonaws.services.lambda.runtime.events.StreamsEventResponse;

import java.io.Serializable;
import java.util.ArrayList;
import java.util.List;

public class ProcessKinesisRecords implements RequestHandler<KinesisEvent, StreamsEventResponse> {

    @Override
    public StreamsEventResponse handleRequest(KinesisEvent input, Context context) {

        List<StreamsEventResponse.BatchItemFailure> batchItemFailures = new ArrayList<>();
        String curRecordSequenceNumber = "";

        for (KinesisEvent.KinesisEventRecord kinesisEventRecord : input.getRecords()) {
            try {
                //Process your record
                KinesisEvent.Record kinesisRecord = kinesisEventRecord.getKinesis();
                curRecordSequenceNumber = kinesisRecord.getSequenceNumber();

            } catch (Exception e) {
                /* Since we are working with streams, we can return the failed item immediately.
                   Lambda will immediately begin to retry processing from this failed item onwards. */
                batchItemFailures.add(new StreamsEventResponse.BatchItemFailure(curRecordSequenceNumber));
                return new StreamsEventResponse(batchItemFailures);
            }
        }

       return new StreamsEventResponse(batchItemFailures);
    }
}
```
