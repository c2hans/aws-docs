---
source_url: https://docs.aws.amazon.com/linux/al2027/ug/ecs.html
---

# AL2027 and the Amazon ECS container agent

**AL2027 Preview**
AL2027 is currently available for preview. It is intended for evaluation and testing only and is not recommended for production workloads.

The Amazon ECS container agent (Amazon ECS Agent) for AL2027 does not install or use Docker. Before AL2027 general availability (GA), a new version of the Amazon ECS Agent replaces the current package and runs containers with `containerd`.

This change affects any image or automation that expects the Amazon ECS Agent package to install Docker. Do not build images or automation that rely on that behavior.

The following list summarizes what the change means for you:
+ With the new Amazon ECS Agent, you run containers using `containerd` instead of Docker.
+ You cannot use the current Amazon ECS Agent on AL2027 GA. It has limited functionality and is not supported.
+ If you need the Docker-based Amazon ECS Agent, you can continue to use the AL2023 Amazon ECS-optimized AMI. AL2023 is supported until June 30, 2029.

For more information about the Amazon ECS-optimized AMI, see the [Amazon ECS-optimized AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html) topic in the *Amazon Elastic Container Service Developer Guide*.

For information about the AL2023 Amazon ECS container host, see [AL2023 for Amazon ECS container hosts](https://docs.aws.amazon.com/linux/al2023/ug/ecs.html).
