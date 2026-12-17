---
source_url: https://docs.aws.amazon.com/bedrock/latest/userguide/gateway-monitoring.html
---

# Monitor a gateway

**Note**
Amazon Bedrock Gateway is in preview release and is subject to change. To request access, complete the [Amazon Bedrock Gateway preview access form](https://pages.awscloud.com/Amazon-Bedrock-Gateway-Preview.html).

Amazon Bedrock Gateway gives you four ways to see what your gateway is doing: per-request logs delivered to your own Amazon S3 bucket or OpenTelemetry endpoint, CloudWatch metrics, AWS CloudTrail events, and response headers on every request. Use them to attribute cost to users and teams, audit who called which model, and see why requests were refused.

## Gateway logs
<a name="gateway-monitoring-logs"></a>

For every request a gateway governs, Amazon Bedrock can write a record of who called, which model they asked for and which model served them, the tokens used, the cost in US dollars, and what the request did to each limit it was charged against. Records are OpenTelemetry (OTLP) log records. You choose where they go by setting the gateway's `loggingConfig`.

Logging is a setting of the gateway, not of its policy. Activating a new policy version doesn't change it, and a policy document that contains `observability` is refused.

### Destinations
<a name="gateway-monitoring-destinations"></a>

A gateway has one destination, which is one of:

| Destination | Fields |
| --- | --- |
| s3 | s3Config (bucketName, keyPrefix), roleArn, and optionally kmsKeyArn. |
| otlp | endpointUri (the HTTPS URL of an OTLP/HTTP receiver), credentialProviderArn (an AWS Secrets Manager secret holding the headers the receiver needs, such as an API key), and roleArn (a role that can read the secret). |

Each destination also takes these optional fields:
+ `format`: `OTEL_LOGS` (default) delivers OpenTelemetry log records. `OTEL_TRACES` delivers the same information as OpenTelemetry spans, for observability tools that accept only traces. `GetGateway` answers `format` only where it is `OTEL_TRACES`, so a destination you read back without it is delivering `OTEL_LOGS`, whether you set that value or left it out.
+ `invocationDataDelivery`: include request and response bodies in the records. Without it, records carry no prompt or completion content. It takes `textData`, `imageData`, `embeddingData`, `videoData`, and `audioData`, each `ENABLED` or `DISABLED`. Turning it on writes callers' prompts and the models' completions to your destination, so set the bucket's access controls, encryption, and lifecycle rules accordingly before you enable it. `invocationDataDelivery` controls only gateway log records. Your model invocation logging settings control what model invocation logs keep.

A switch you leave out isn't off. It takes its default, which is `ENABLED` for every type except `audioData`. Setting `invocationDataDelivery` to `{"textData":"ENABLED"}` therefore also delivers image, embedding, and video content. To keep bodies out of your records, set `textData` and `imageData` to `DISABLED` rather than leaving them out, or omit `invocationDataDelivery` entirely. `GetGateway` returns all five switches as they apply, not only the ones you sent, so a configuration you read back can be sent unchanged. A change takes about 5 minutes to reach every server, and while it propagates some records can carry bodies and some not.

**Note**
**Model invocation logging is separate.** Model invocation logging is an account-level setting. When it's on, it records gateway requests as it records any other Amazon Bedrock request, under its own settings, and `invocationDataDelivery` doesn't change that. So prompts and completions can be kept in two places at once, your gateway log destination and your model invocation logging destination, each with its own access controls and retention.
A gateway request's model invocation log record doesn't name the gateway. Find it by its request ID, which is the same value as the gateway's `x-amzn-requestid` response header, and by its operation: `ChatCompletions`, `Messages`, or `Responses`. See [Monitor model invocation using CloudWatch Logs and Amazon S3](model-invocation-logging.md).

### To send gateway logs to Amazon S3
<a name="gateway-monitoring-s3-setup"></a>

1. **Create the gateway** and note its ARN. The role's trust policy names the gateway's ARN, so you need it first.

1. **Create or choose an Amazon S3 general purpose bucket** in the gateway's Region and in the account that will own the role. A bucket policy isn't required. If you have one, make sure it doesn't deny `s3:PutObject` to the role.

1. **Create an IAM role** that Amazon Bedrock assumes to write the records. Its trust policy allows the Amazon Bedrock service principal for this gateway only:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [{
       "Effect": "Allow",
       "Principal": { "Service": "bedrock.amazonaws.com" },
       "Action": "sts:AssumeRole",
       "Condition": {
         "StringEquals": {
           "sts:ExternalId": "arn:aws:bedrock:us-east-1:111122223333:gateway/gw_EXAMPLE1234567890abcd",
           "aws:SourceAccount": "111122223333",
           "aws:SourceArn": "arn:aws:bedrock:us-east-1:111122223333:gateway/gw_EXAMPLE1234567890abcd"
         }
       }
     }]
   }
   ```

   Use `StringEquals`, not `ArnEquals`, for `aws:SourceArn`.

   Its permissions policy allows writing under the gateway's prefixes. Include the second statement only if you use a KMS key:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "s3:PutObject",
         "Resource": [
           "arn:aws:s3:::amzn-s3-demo-bucket/gateway-logs/gateway/gw_EXAMPLE1234567890abcd/*",
           "arn:aws:s3:::amzn-s3-demo-bucket/gateway-logs/gateway-traces/gw_EXAMPLE1234567890abcd/*"
         ]
       },
       {
         "Effect": "Allow",
         "Action": "kms:GenerateDataKey",
         "Resource": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
         "Condition": { "StringEquals": { "kms:ViaService": "s3.us-east-1.amazonaws.com" } }
       }
     ]
   }
   ```

   Whatever the role allows, Amazon Bedrock uses a session limited to writing this gateway's objects.

1. **(Optional) Allow the role to use your KMS key.** Use a symmetric key in the gateway's Region, named by its key ARN, not an alias. Add a key policy statement that allows the role `kms:GenerateDataKey` with `kms:ViaService` set to `s3.<region>.amazonaws.com`.

1. **Set the destination on the gateway.** You need `iam:PassRole` on the role.

   ```http
   PATCH /gateways/gw_EXAMPLE1234567890abcd
   Host: bedrock.us-east-1.amazonaws.com

   {
     "loggingConfig": {
       "destinations": [{
         "s3": {
           "s3Config": { "bucketName": "amzn-s3-demo-bucket", "keyPrefix": "gateway-logs" },
           "roleArn": "arn:aws:iam::111122223333:role/BedrockGatewayLogs",
           "kmsKeyArn": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
         }
       }]
     },
     "clientToken": "0c5b7a3e-1b8f-4c55-9f2e-7d3a8e2b4c61"
   }
   ```

   Before saving an Amazon S3 destination, `UpdateGateway` tests it by assuming the role and writing one empty object to `{keyPrefix}/gateway/{gatewayId}/amazon-bedrock-gateway-logs-permission-check/`. If the write fails, nothing is saved and the call returns a `ValidationException` that names the field to fix (`roleArn`, `bucketName`, or `kmsKeyArn`). These empty objects are left in place.

1. **Confirm** with `GetGateway`, which returns the `loggingConfig`. Records begin within about 5 minutes.

To turn logging off, call `UpdateGateway` with `"loggingConfig": {}`. Records stop within about 5 minutes.

### To send gateway logs to an OTLP endpoint
<a name="gateway-monitoring-otlp-setup"></a>

An `otlp` destination sends each export as an HTTP POST to `endpointUri`. Amazon Bedrock doesn't sign these requests with Signature Version 4. The only credentials an export carries are the headers held in the secret you name in `credentialProviderArn`, so a receiver that requires an API key, a bearer token, or a tenant header rejects your records until that header is in the secret.

**Important**
A destination whose secret is missing a header the receiver requires is still saved. Amazon Bedrock doesn't test an `otlp` destination before saving it, as it does an Amazon S3 one, and a gateway can't yet show you that delivery is failing. Send a request and confirm records arrive before you rely on the destination.

1. **Create the secret.** Use an AWS Secrets Manager secret in the gateway's Region and in the account that owns the role. Its value is the list of request headers to send, in either of two forms:
   + The OpenTelemetry `OTEL_EXPORTER_OTLP_HEADERS` form: `name=value` pairs separated by commas, such as `x-api-key=EXAMPLEKEY,x-team=platform`.
   + A JSON object of header names to string values, such as `{"x-api-key": "EXAMPLEKEY"}`. A value is sent as written, with no percent-decoding.

   A secret holds at most 32 headers in at most 8,192 bytes.

1. **Create an IAM role** with the same trust policy as an Amazon S3 destination's role, shown in [To send gateway logs to Amazon S3](#gateway-monitoring-s3-setup). Its permissions policy needs only `secretsmanager:GetSecretValue` on that one secret. It doesn't need permission to write to the receiver, because what authorizes an export comes from the secret's headers and not from this role.

1. **Set the destination on the gateway.** You need `iam:PassRole` on the role.

   ```http
   PATCH /gateways/gw_EXAMPLE1234567890abcd
   Host: bedrock.us-east-1.amazonaws.com

   {
     "loggingConfig": {
       "destinations": [{
         "otlp": {
           "endpointUri": "https://otlp.example.com/v1/logs",
           "credentialProviderArn": "arn:aws:secretsmanager:us-east-1:111122223333:secret:gateway-otlp-headers-AbCdEf",
           "roleArn": "arn:aws:iam::111122223333:role/BedrockGatewayLogs"
         }
       }]
     },
     "clientToken": "0c5b7a3e-1b8f-4c55-9f2e-7d3a8e2b4c61"
   }
   ```

1. **Send a request through the gateway** and confirm that records reach the receiver. Records begin within about 5 minutes.

Give the endpoint that matches the `format` you chose. Amazon Bedrock sends to the URL exactly as you write it and doesn't check it against `format`. By OpenTelemetry convention a logs URL ends in `/v1/logs` and a traces URL in `/v1/traces`. A receiver that accepts an export of the other kind and ignores it loses your records with no sign.

#### Example: CloudWatch Logs
<a name="gateway-monitoring-otlp-cloudwatch"></a>

CloudWatch Logs takes OTLP log records at its own endpoint in the gateway's Region, authenticated with a bearer API key. Create the log group and the log stream first, and turn on bearer token authentication for the log group. Then set the secret's value to the key and the target:

`Authorization=Bearer {{api-key}},x-aws-log-group={{log-group}},x-aws-log-stream={{log-stream}}`

and name CloudWatch Logs as the endpoint:

```json
"otlp": {
  "endpointUri": "https://logs.us-east-1.amazonaws.com/v1/logs",
  "credentialProviderArn": "arn:aws:secretsmanager:us-east-1:111122223333:secret:gateway-cloudwatch-headers-AbCdEf",
  "roleArn": "arn:aws:iam::111122223333:role/BedrockGatewayLogs"
}
```

Without the `Authorization` header, CloudWatch Logs answers `401` and no records arrive. Give the API key's IAM user only `logs:PutLogEvents` on that log group and `logs:CallWithBearerToken`, and give the key an expiration. Those permissions belong to the key's user, not to the gateway's role. To replace a key, put the new one in the secret: when CloudWatch Logs answers `401` or `403`, Amazon Bedrock reads the secret again once and sends the export again.

### Where records land
<a name="gateway-monitoring-where"></a>

Amazon S3 objects are written under:

```
{keyPrefix}/gateway/{gatewayId}/year=YYYY/month=MM/day=DD/hour=HH/{objectId}.json.zst
```

For the `OTEL_TRACES` format, `gateway` is replaced by `gateway-traces`. Each object is OTLP JSON Lines, compressed with zstd, one line per request. The `year=` and `hour=` folders are Hive-style partitions in UTC, so Amazon Athena can prune by time. A record's event time can fall in the hour before its object's folder, so widen time filters by an hour.
+ A request's records are delivered within about a minute of the request ending.
+ Each record is delivered at most once and is never rewritten or deleted. Your bucket's lifecycle rules decide retention.
+ Order isn't guaranteed across objects.
+ If your destination stops working (for example, the role's trust policy changes), records are dropped while it's broken, with retries backing off from about 1 minute up to 15 minutes. Saving the destination again restores delivery within about 5 minutes. A gateway doesn't yet report delivery failures to you, so a destination that never worked and one that is simply quiet look the same.

### What a record contains
<a name="gateway-monitoring-record-contents"></a>

Each request produces one `bedrock.gateway.request` record and one `bedrock.gateway.policy` record for each limit the request was charged against. The resource attributes name the gateway (`bedrock.gateway.arn`, `bedrock.gateway.id`), your account, and the Region.

A refused request was charged against nothing, so it has no `bedrock.gateway.policy` record, including a request a limit itself refused. Read the refusal from the request record.

Some requests produce no record at all. A request refused where the gateway authenticates the caller writes nothing to any destination, and neither does one that never reached a model or that the gateway couldn't decide (`admission_unavailable`). Those requests appear only in CloudWatch metrics: see `GatewayAuthentications` in [CloudWatch metrics](#gateway-monitoring-metrics).

Commonly used `bedrock.gateway.request` attributes:

| Attribute | Description |
| --- | --- |
| bedrock.request.key | Unique key shared by all of a request's records. Count requests by this. |
| bedrock.request.id | The request ID, for joining to your own client logs. Not guaranteed unique. |
| bedrock.request.status | settled (admitted and ran), refused, or failed. |
| bedrock.request.api | messages, chat\_completions, or responses. |
| bedrock.request.start\_time, bedrock.request.end\_time | When the request was admitted and when it ended. |
| gen\_ai.request.model | The model ID or alias the caller asked for. |
| bedrock.model.served | The model that served the request, for example the model an alias points to. |
| gen\_ai.usage.input\_tokens, gen\_ai.usage.output\_tokens | Token usage. Input tokens include cache reads and writes. Absent on a refusal rather than zero, since no tokens were measured. |
| gen\_ai.usage.cache\_read.input\_tokens, gen\_ai.usage.cache\_creation.input\_tokens | Parts of the input read from and written to a prompt cache. |
| bedrock.request.cost | What the request was charged, in US dollars, when a dollar limit counted the request: the amount charged for a request that ran, and 0 for a refusal that one of those limits decided. Absent when no dollar limit counted the request, such as a refusal that happened before any limit was evaluated (gateway\_model\_not\_served) or a policy whose limits are all request counts. |
| bedrock.request.priced\_cost | What the gateway priced the request's usage at, in US dollars, whether or not a limit charged it. Absent on a refusal. Don't sum this across requests: use bedrock.request.cost to attribute spend. |
| bedrock.service\_tier | The service tier the request was priced in. |
| bedrock.identity.<label> | The value of each identity label in your policy, such as the caller's role ARN or a token claim. Use these to attribute cost. |
| bedrock.request.refusal\_code | For a refusal, the gateway's reason, such as gateway\_spending\_limit\_exceeded. The same on every API, so group and alarm on it. |
| bedrock.request.error\_code | The error code the caller saw, in the called API's vocabulary. |
| http.response.status\_code | The HTTP status returned to the caller. |
| bedrock.request.retries, bedrock.request.failover | Retries the gateway made, and whether this was a failover attempt. See [Improve reliability with retries, failover, and circuit breakers](gateway-reliability.md). |
| bedrock.request.circuit.\* | What a circuit breaker rule did with the request. |
| bedrock.request.rate\_card, bedrock.request.rate\_card\_version | For a third-party endpoint model, the rate card it was priced with. |

**Note**
Count refusals by `bedrock.request.status` or `bedrock.request.refusal_code`, not by `bedrock.request.cost`. Most refusals carry no cost attribute at all, so a query that looks for `bedrock.request.cost = 0` misses them.

Commonly used `bedrock.gateway.policy` attributes:

| Attribute | Description |
| --- | --- |
| bedrock.record.parent\_id | The bedrock.record.id of its request record. |
| bedrock.limit.name | The limit's id in your policy. |
| bedrock.limit.definition\_id | A stable ID for the limit. Group by this when summing, since a name can change. |
| bedrock.limit.bucket | A digest that identifies the bucket charged (one per user for a per-user limit) without revealing whose it is. |
| bedrock.limit.unit | usd or requests. |
| bedrock.limit.capacity | The cap's amount. |
| bedrock.limit.request\_charge | What this request charged the limit. |
| bedrock.limit.used\_after\_request | The limit's usage as it stood when this request was admitted, plus this request's charge. It isn't a running total, so consecutive rows can repeat a value or show a lower one: requests admitted before earlier ones finished all report the same usage. A bucket that isn't grouped per caller is shared, so the figure can also rise by more than request\_charge. Absent when the balance wasn't known. |
| bedrock.limit.estimated | true when the balance behind used\_after\_request was read from the ledger's headroom, which makes that figure approximate. |
| bedrock.limit.window\_rolled | true when the request finished at or after resets\_at, so its charge fell in a later window than the one it was admitted against. |
| bedrock.limit.window\_start, bedrock.limit.window\_end, bedrock.limit.resets\_at | The window the charge fell in and when it resets. |

**Note**
To track a limit's usage, read the newest row for its `bedrock.limit.definition_id`, or sum `bedrock.limit.request_charge` over that `definition_id`. Don't take the difference between two rows' `used_after_request` values: each is measured at its own request's admission, so a difference is not what happened in between. A row is timestamped with its request's start, so when requests overlap the newest row by time isn't the one with the latest balance, and `used_after_request` rises and falls between consecutive rows. Sum `request_charge` instead of reading the newest row wherever requests run in parallel. None of this affects enforcement, which runs against the ledger rather than these records.

**Which requests have a record.** Every settled request has a record, including requests that no limit charged. A refused request has a record when it was refused after the gateway read the model name it asked for, for example a limit refusal. Requests refused earlier, such as a caller who failed authentication or a request with a malformed body, have no record. A request made in the first few minutes after you turn logging on, or change the destination, might have no record.

When `invocationDataDelivery` is set, a `bedrock.gateway.invocation` record carries the request body, the response body, and the status. Without it, the record carries `bedrock.invocation.input.omitted` and `bedrock.invocation.output.omitted` marked `switched_off`, with byte counts but no bodies. In the `OTEL_TRACES` format, each request is a `bedrock.gateway.request` span with a child `bedrock.gateway.policy` span for each limit, and bodies appear as `gen_ai.prompt` and `gen_ai.completion` attributes. A span also carries `gen_ai.usage.cost`, the same amount as `bedrock.request.cost` and on the same spans, under the name observability tools read as the call's cost.

## CloudWatch metrics
<a name="gateway-monitoring-metrics"></a>

Amazon Bedrock publishes gateway metrics to your account in the `AWS/Bedrock` namespace. In the CloudWatch console, they appear under **By GatewayId**. Every metric has the `GatewayId` dimension.

| Metric | Additional dimensions | Statistic | Description |
| --- | --- | --- | --- |
| GatewayRequests | RequestedModel; Api | Sum | Requests that reached the gateway, whatever became of them. |
| GatewayRefusals | RefusalReason | Sum | Requests your policy refused, by reason. |
| GatewayLimitRefusals | LimitId | Sum | Requests a limit refused, by limit. |
| GatewayLimitUtilization | LimitId (published only with LimitId) | Percentiles, Average, Maximum | For each admitted request, how full the caller's bucket of its tightest limit was, in percent. |
| GatewayInvocations | TargetModelId; ProviderId \+ TargetModelId; RequestedModel \+ TargetModelId; Api | Sum | Requests served, by the model and provider that served them. Use RequestedModel \+ TargetModelId to see which model served an alias. |
| GatewayInvocationAttempts | StatusCode; TargetModelId \+ StatusCode; ProviderId \+ TargetModelId \+ StatusCode | Sum | Every attempt at a target, by the HTTP status it answered. 000 means no response, or a stream that started and then failed. |
| GatewayInvocationLatency | TargetModelId; ProviderId \+ TargetModelId | Percentiles, Average | Total time to serve a request, in milliseconds, including the model. |
| GatewayPreProcessingLatency, GatewayPostProcessingLatency | None | Percentiles, Average | Time the gateway spent before the model ran (or before refusing) and after it finished. |
| GatewayAuthenticationLatency | None | Percentiles, Average | Time to authenticate the caller. |
| GatewayAuthentications | AuthorizerType; AuthorizerType \+ StatusCode | Sum | Sign-ins by authorizer type (aws\_iam or custom\_jwt) and the status returned. |
| GatewayInputTokenCount, GatewayOutputTokenCount, GatewayCacheReadInputTokenCount, GatewayCacheWriteInputTokenCount | TargetModelId; ProviderId \+ TargetModelId | Sum | Tokens used. |
| GatewayRequestBytes, GatewayResponseBytes | TargetModelId; ProviderId \+ TargetModelId | Sum | Bytes received from and sent to callers. |
| GatewayFailovers, GatewayFailoverLatency | For GatewayFailoverLatency: TargetModelId; ProviderId \+ TargetModelId | Sum; Percentiles | Requests moved to a backup provider, and the time spent at the backup. |
| GatewayCircuitOpens, GatewayCircuitCloses, GatewayCircuitSkips, GatewayCircuitProbes, GatewayCircuitFailedProbes, GatewayCircuitBlockedOpens | TargetModelId; ProviderId \+ TargetModelId | Sum | What your circuit breaker rules did. |
| GatewayTargetHealth | TargetModelId; ProviderId \+ TargetModelId | Minimum | 1 while a circuit is closed, 0 while it's open or half-open. |

`GatewayRefusals` counts only the refusals that your own gateway policy caused. `RefusalReason` values are `gateway_spending_limit_exceeded`, `gateway_policy_denied`, `gateway_identity_claim_missing`, `gateway_unroutable_request`, `gateway_model_not_served`, and `gateway_not_configured`.

A request refused for any other reason publishes no `GatewayRefusals` datapoint at all, not even under another reason:
+ A caller whose own IAM policy denies it the gateway or the model (`403` `access_denied`) is still counted in `GatewayRequests`, and its refusal is recorded in your gateway logs with `bedrock.request.status` `refused` and `bedrock.request.refusal_code` `access_denied`.
+ A bucket quota refusal (`gateway_bucket_quota_exceeded`) is an account service quota rather than your policy. It is recorded in your gateway logs under that refusal code, with no policy record beside it.
+ A credential the authorizer doesn't accept is refused where the gateway authenticates the caller, so it is counted in `GatewayAuthentications` under the status returned rather than as a refusal, and writes no log record at all.
+ A request on a path that serves no API, or one naming a gateway that doesn't exist, is refused before any gateway is resolved, so none of these metrics count it.

So `GatewayRequests` is more than `GatewayInvocations` plus `GatewayRefusals`, and an alarm on `GatewayRefusals` won't fire for a caller whose IAM permissions are wrong. To alarm on those, use your gateway logs.

Dimension values are always your gateway ID, names and limit IDs from your policy, model IDs, or fixed values. No value a caller supplies becomes a dimension. To break cost down by user or team, use gateway logs.

Requests from callers in other accounts that your gateway admits are counted in the gateway owner's metrics.

## CloudTrail
<a name="gateway-monitoring-cloudtrail"></a>
+ **Management events.** Control plane operations such as `CreateGateway`, `UpdateGateway`, `CreateGatewayPolicyVersion`, `UpdateGatewayLimitBalance`, and `SimulateGatewayPolicy` are recorded as AWS CloudTrail management events. Use them to audit who changed a gateway's policy, logging, or a user's balance.
+ **Data events.** Inference through a gateway (`Messages`, `ChatCompletions`, `Responses`) is recorded as CloudTrail data events on the resource type `AWS::Bedrock::Gateway`. Data events aren't logged by default. To record them, add an advanced event selector for `AWS::Bedrock::Gateway` to your trail or event data store.
+ **Processing Region.** An event records the Region whose gateway path served the request, not the Region that ran the model. A Amazon Bedrock model served through a gateway always runs through a cross-Region inference profile, and Amazon Bedrock chooses a Region within that profile's geography for each model call a request makes, so CloudTrail doesn't identify where a request was processed. What bounds where it can run is the geography the Amazon Bedrock provider declares. See [Amazon Bedrock providers](gateway-routing.md#gateway-routing-bedrock-providers).

For token callers (`CUSTOM_JWT`), CloudTrail records `userIdentity` as anonymous. The caller's `sub` claim is in `additionalEventData.jwt.claims.sub`. To find one person's requests, query that field, or use the `bedrock.identity.<label>` attributes in gateway logs.

## Response headers
<a name="gateway-monitoring-headers"></a>

Every response from a gateway carries headers that describe what the gateway did. Clients can read them without any extra call.

| Header | When present | Description |
| --- | --- | --- |
| x-amzn-gateway-arn | Every governed response | The gateway that governed the request. |
| x-amzn-gateway-refusal | Policy refusals | The refusal code, such as gateway\_spending\_limit\_exceeded. Read this to tell a gateway refusal from a model throttle; the response body uses the called API's own error shape. |
| x-amzn-gateway-limit-name, x-amzn-gateway-limit, x-amzn-gateway-limit-unit, x-amzn-gateway-limit-remaining, x-amzn-gateway-limit-used-percent, x-amzn-gateway-limit-refill, x-amzn-gateway-limit-reset-at | When a limit applied | The limit closest to running out, and its balance. See [Limit headers](gateway-spend.md#gateway-spend-limit-headers). |
| x-amzn-gateway-provider | When the policy has retry, failover, or circuit breaker rules | The provider\_id of the provider that answered the request. |
| x-amzn-gateway-retries, x-amzn-gateway-retries-effective, x-amzn-gateway-retry-reason | When the provider has a retry list | Retries the gateway sent, how many it was allowed, and why it retried fewer times than configured. |
| x-amzn-gateway-circuit | When a circuit breaker rule acted | open or probe. |
| x-amzn-gateway-provider-request-id | Third-party endpoint targets | The request ID the third-party provider returned. |
| retry-after, x-should-retry | Refusals and retryable errors | How long to wait, and whether SDKs should resend automatically. |
| anthropic-ratelimit-unified-\* | Anthropic Messages path, when a limit applied | Limit status in the form Claude Code reads. |
| x-codex-primary-used-percent, x-codex-primary-window-minutes, x-codex-primary-reset-at | Codex callers, when a limit applied | Limit status in the form Codex reads. |

Callers from accounts other than the gateway owner's see limit details only for limits grouped by an identity label. See [Limit headers](gateway-spend.md#gateway-spend-limit-headers).
