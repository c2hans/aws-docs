---
source_url: https://docs.aws.amazon.com/powershell/v5/userguide/additional-security-considerations.html
---

Version 5 (V5) of the AWS Tools for PowerShell has been released\!

For information about breaking changes and migrating your applications, see the [migration topic](https://docs.aws.amazon.com/powershell/v5/userguide/migrating-v5.html).

 [![Orange button with text "Click here for details".](https://docs.aws.amazon.com/powershell/v5/userguide/images/BannerButton_less-round.png)](https://docs.aws.amazon.com/powershell/v5/userguide/migrating-v5.html)

# Additional security considerations for the Tools for PowerShell

This topic contains security considerations in addition to the security topics covered in earlier sections.

## Logging of sensitive information
<a name="add-sec-cons-sensitive-logs"></a>

Some operations of this tool might return information that could be considered sensitive, including information from environment variables. The exposure of this information might represent a security risk in certain scenarios; for example, the information could be included in continuous integration and continuous deployment (CI/CD) logs. It is therefore important that you review when you are including such output as part of your logs, and suppress the output when not needed. For additional information about protecting sensitive data, see [Data protection in this AWS product or service](pstools-security-data-protection.md).

By default, version 5 (V5) of the AWS Tools for PowerShell hides sensitive values when PowerShell displays cmdlet output. The values that cmdlets return are not changed.

Values are hidden only in a session that has loaded the Tools for PowerShell modules. A session that has not loaded the modules displays results from PowerShell remoting, background jobs, or a child PowerShell process in plain text. To avoid this, import the modules in that session, return only the properties that you need, or assign the result to a variable so that it is not displayed.

In a remoting or job session, a cmdlet whose output contains sensitive values writes a warning. The warning is written once for each cmdlet in a session.

To show sensitive values in the current session, run the following command:

```ps
Set-AWSSensitiveDataConfiguration -ShowSensitiveData $true
```

If you show sensitive values, you increase the risk that sensitive information is logged. In this case, consider the following best practices:
+ Do not use environment variables to store sensitive values for your serverless resources. Instead have your serverless code programmatically retrieve the secret from a secrets store (for example, AWS Secrets Manager).
+ Review the contents of your build logs to ensure they do not contain sensitive information. Consider approaches such as piping to /dev/null or capturing the output as a bash or PowerShell variable to suppress command outputs.
+ Consider the access of your logs and scope the access appropriately for your use case.
