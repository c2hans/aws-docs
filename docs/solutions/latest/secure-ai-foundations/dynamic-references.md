---
source_url: https://docs.aws.amazon.com/solutions/latest/secure-ai-foundations/dynamic-references.html
---

# Working with dynamic references

Secure AI Foundations allows use of dynamic references in configuration files, building on CloudFormation Dynamic References:

```yaml
# Example Config File w/Dynamic References
vpcId: "{{resolve:ssm:/path/to/ssm/param}}"
sensitive_value: "{{resolve:ssm-secure:parameter-name:version}}"
db_username: "{{resolve:secretsmanager:MyRDSSecret:SecretString:username}}"
```
