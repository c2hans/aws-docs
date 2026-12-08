---
source_url: https://docs.aws.amazon.com/code-library/latest/ug/athena_example_athena_Hello_section.html
---

There are more AWS SDK examples available in the [AWS Doc SDK Examples](https://github.com/awsdocs/aws-doc-sdk-examples) GitHub repo.

# Hello Athena

The following code examples show how to get started using Athena.

------
#### [ Java ]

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

------
#### [ Python ]

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/athena#code-examples).

```python
def hello_athena(athena_client: BaseClient) -> None:
    """
    Lists Amazon Athena workgroups. Demonstrates basic connectivity to the
    Athena service.

    :param athena_client: A Boto3 Athena client.
    """
    print("Listing Athena workgroups...\n")
    try:
        workgroup_count = 0
        next_token = None
        while True:
            kwargs = dict()
            if next_token is not None:
                kwargs["NextToken"] = next_token
            response = athena_client.list_work_groups(**kwargs)
            for wg in response.get("WorkGroups", list()):
                name = wg.get("Name", "Unknown")
                state = wg.get("State", "Unknown")
                print(f"  Workgroup: {name} (State: {state})")
                workgroup_count += 1
            next_token = response.get("NextToken", None)
            if next_token is None:
                break
        print(f"\nFound {workgroup_count} workgroup(s).")
    except ClientError as err:
        logger.error(
            "Error listing Athena workgroups. %s: %s",
            err.response["Error"]["Code"],
            err.response["Error"]["Message"],
        )
        raise

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    hello_athena(boto3.client("athena"))
```
+  For API details, see [ListWorkGroups](https://docs.aws.amazon.com/goto/boto3/athena-2017-05-18/ListWorkGroups) in *AWS SDK for Python (Boto3) API Reference*.

------
