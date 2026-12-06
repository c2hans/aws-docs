---
source_url: https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/use-the-solution.html
---

# Use the solution

This section explains how to use Secure AI Foundations' configuration capabilities to manage your data platform architecture.

## Using configuration files
<a name="use-config-files"></a>

Secure AI Foundations is configured using YAML configuration files. The main CLI configuration file (typically 'mdaa.yaml') specifies:
+ Global settings
+ Domains
+ Environments
+ Modules to be deployed

Configuration layouts are flexible and can be:
+ Concentrated in a single Secure AI Foundations config file
+ Spread across multiple config files by domain
+ Organized by line of business
+ Separated by environment
