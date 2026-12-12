---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/index.html
---

---
title: 'Amazon Bedrock AgentCore Documentation'
canonical_url: https://docs.aws.amazon.com/bedrock-agentcore/
source: aws-documentation
generated_on: 2026-12-11
---

# Amazon Bedrock AgentCore Documentation

Amazon Bedrock AgentCore is a fully managed service that enables you to deploy and operate highly capable agents securely, at scale using any framework and model.

## Get started

- [Get started with AgentCore](/bedrock-agentcore/latest/devguide/agentcore-get-started-cli.html): Build your first agent in minutes with the AgentCore CLI.
- [Code examples](https://github.com/awslabs/amazon-bedrock-agentcore-samples/blob/main): Explore tutorials, use cases, and integrations in this GitHub repository.
- [Integrations](https://github.com/awslabs/amazon-bedrock-agentcore-samples/blob/main/03-integrations): Explore AgentCore integrations with popular frameworks.
- [AgentCore MCP server](/bedrock-agentcore/latest/devguide/mcp-getting-started.html): Vibe coding with your coding assistant.

## Console and SDKs

- [AgentCore Console](https://console.aws.amazon.com/bedrock-agentcore/home#): Access the AgentCore console.
- [AgentCore SDK](https://github.com/aws/bedrock-agentcore-sdk-python): AgentCore Python SDK on GitHub.
- [AWS SDK](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html): AWS SDK for Python (boto3) for AgentCore.

## Documentation

- [AgentCore Developer Guide](/bedrock-agentcore/latest/devguide/): Describes how to use the AgentCore console, API, and CLI.
- [AgentCore Data Plane API Reference](/bedrock-agentcore/latest/APIReference/): Describes the AgentCore data plane API operations and parameters.
- [AgentCore Control Plane API Reference](/bedrock-agentcore-control/latest/APIReference/): Describes the AgentCore control plane API operations and parameters.

## AgentCore harness

- [Get started with AgentCore harness](/bedrock-agentcore/latest/devguide/harness-get-started.html): Define and invoke AI agents with a single API call using AgentCore Harness.
- [AgentCore harness in the Developer Guide](/bedrock-agentcore/latest/devguide/harness.html): Learn more about the managed agent loop with built-in memory, tools, and isolated execution environments.

## AgentCore Runtime

- [Get started with AgentCore Runtime](/bedrock-agentcore/latest/devguide/runtime-get-started-cli.html): Deploy your first agent to AgentCore Runtime in minutes.
- [AgentCore Runtime tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/02-host-your-agent/01-runtime): Tutorials for hosting MCP servers and agents (supports A2A) using AgentCore Runtime.
- [AgentCore Runtime in the Developer Guide](/bedrock-agentcore/latest/devguide/agents-tools-runtime.html): Learn more about hosting your AI agents and tools in secure, purpose-built hosting environments.

## AgentCore Memory

- [Get started with AgentCore Memory](/bedrock-agentcore/latest/devguide/memory-get-started.html): Get started creating and managing memory resources with AgentCore Memory.
- [AgentCore Memory tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/04-manage-context-of-your-agent/memory): Tutorials showing long term and short term memory usage and other applications.
- [AgentCore Memory in the Developer Guide](/bedrock-agentcore/latest/devguide/memory.html): Learn more about delivering intelligent, context-aware interactions using AgentCore Memory.

## AgentCore Gateway

- [Get started with AgentCore Gateway](/bedrock-agentcore/latest/devguide/gateway-quick-start.html): Securely build, deploy, discover, and connect to tools at scale using AgentCore Gateway.
- [AgentCore Gateway tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/07-centralize-and-govern-your-ai-infrastructure/01-gateway): Tutorials for configuring your gateway for applications such as discovering MCP tools and developing real-time interactive agents.
- [AgentCore Gateway in the Developer Guide](/bedrock-agentcore/latest/devguide/gateway.html): Learn more about making APIs, Lambda functions, and MCP servers available to AI Agents at scale.

## AgentCore Identity

- [Get started with AgentCore Identity](/bedrock-agentcore/latest/devguide/identity-getting-started.html): Enable your agents to securely access third party and AWS services at scale.
- [AgentCore Identity tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/05-authenticate-and-authorize): Tutorials for AgentCore identity including examples for configuring inbound and outbound Auth.
- [AgentCore Identity in the Developer Guide](/bedrock-agentcore/latest/devguide/identity.html): Learn more about managing agent identities, securing credentials, and enabling seamless integration with AWS and third party services.

## AgentCore Browser

- [Get started with AgentCore Browser](/bedrock-agentcore/latest/devguide/browser-onboarding.html): Get started creating a browser runtime session using AgentCore Browser.
- [AgentCore Browser tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/03-connect-your-agent-to-anything/02-browser): Tutorials showing how to use the Browser tool with Nova Act such as for live view applications.
- [AgentCore Browser in the Developer Guide](/bedrock-agentcore/latest/devguide/browser-tool.html): Learn more about enabling your AI agents to securely and seamlessly interact with websites  at scale.

## AgentCore Code Interpreter

- [Get started with AgentCore Code Interpreter](/bedrock-agentcore/latest/devguide/code-interpreter-getting-started.html): Equip your AI agent with secure code execution capability using AgentCore Code Interpreter.
- [AgentCore Code Interpreter tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/03-connect-your-agent-to-anything/01-code-interpreter): Tutorials showing how to perform code execution and file operations.
- [AgentCore Code Interpreter in the Developer Guide](/bedrock-agentcore/latest/devguide/code-interpreter-tool.html): Learn more about enabling AI Agents to write and execute code securely in sandbox environments.

## AgentCore Observability

- [Get started with AgentCore Observability](/bedrock-agentcore/latest/devguide/observability-get-started.html): Get started with tracing, debugging, and monitoring agent performance in production environments.
- [AgentCore Observability tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/06-observe-evaluate-optimize-your-agent/01-observe): Tutorials showing how to implement observability for GenAI applications and using the dashboards.
- [AgentCore Observability in the Developer Guide](/bedrock-agentcore/latest/devguide/observability.html): Learn more about visualizing each step in an agent workflow, such as for inspecting execution path.

## AgentCore payments

- [Get started with AgentCore payments](/bedrock-agentcore/latest/devguide/payments-getting-started.html): Create a Payment Manager and a connector for your wallet or payment provider, then pay for a resource or accept a payment from buyers.
- [AgentCore payments tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/08-agents-that-transact): Tutorials showing how agents pay for APIs, MCP servers, and content with microtransactions over the x402 protocol and the Machine Payments Protocol (MPP). For agentic e-commerce, follow the step-by-step guide in the Developer Guide.
- [AgentCore payments in the Developer Guide](/bedrock-agentcore/latest/devguide/payments.html): Learn more about letting AI agents pay for resources within spending limits, using Coinbase or Stripe (Privy) wallets, or AWS Billing for AWS Marketplace purchases, and accept payments from buyers for agentic e-commerce through Amazon Pay, Stripe, or PayPal, with buyer approval and observability.

## AgentCore Evaluations

- [Get started with AgentCore Evaluations](/bedrock-agentcore/latest/devguide/getting-started-on-demand.html): Run your first on-demand evaluation with built-in evaluators. To evaluate live traffic or many sessions at once, use online or batch evaluation.
- [AgentCore Evaluations tutorials](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/06-observe-evaluate-optimize-your-agent/02-evaluate): Tutorials showing how to evaluate agents with LLM-as-a-judge and custom code evaluators, with and without ground truth, including quality gates in CI/CD.
- [AgentCore Evaluations in the Developer Guide](/bedrock-agentcore/latest/devguide/evaluations.html): Learn more about measuring agent quality with built-in and custom evaluators, using online, on-demand, and batch evaluation.

## AgentCore Optimization

- [How AgentCore Optimization works](/bedrock-agentcore/latest/devguide/optimization-how-it-works.html): Find recurring failures with Insights, generate a recommendation to fix them, then validate it with an A/B test.
- [AgentCore Optimization tutorial](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/01-features/06-observe-evaluate-optimize-your-agent/03-optimize): End-to-end tutorial covering Insights, baseline evaluation, recommendations, and A/B testing.
- [AgentCore Optimization in the Developer Guide](/bedrock-agentcore/latest/devguide/optimization.html): Learn more about finding recurring failures with Insights, fixing them with recommendations, and validating the fix with A/B tests.

## Resources

- [AgentCore FAQs](https://aws.amazon.com/bedrock/agentcore/faqs/#topic-0): Find answers to frequently asked questions.
- [AgentCore product page](https://aws.amazon.com/bedrock/agentcore/): Get more information about Amazon Bedrock AgentCore.

---

## Related Links

- [AWS Glossary](https://docs.aws.amazon.com/general/latest/gr/glos-chap.html)
- [Getting Started with AWS](https://aws.amazon.com/documentation/gettingstarted/)
- [SDKs & Tools](https://aws.amazon.com/tools/)
- [AWS General Reference](https://docs.aws.amazon.com/general/latest/gr/Welcome.html)
- [AWS Training](https://aws.amazon.com/training/)
- [AWS Case Studies](https://aws.amazon.com/solutions/case-studies/)
- [AWS Whitepapers](https://aws.amazon.com/whitepapers/)
