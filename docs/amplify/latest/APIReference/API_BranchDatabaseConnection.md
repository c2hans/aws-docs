---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BranchDatabaseConnection.html
---

# BranchDatabaseConnection

The connection details for a branch's database. The password isn't part of the details. It is an AWS Sign-In access token that you create with your own credentials (signin:CreateOAuth2Token) for the Region of the branch. None of these values is a credential.

## Contents
<a name="API_BranchDatabaseConnection_Contents"></a>

 ** DatabaseName **   <a name="amplifygen3-Type-BranchDatabaseConnection-DatabaseName"></a>
The name of the database to connect to.
Type: String
Required: Yes

 ** Host **   <a name="amplifygen3-Type-BranchDatabaseConnection-Host"></a>
The host name to connect to. Connect to this name, not to an IP address, because the TLS server name routes the session.
Type: String
Required: Yes

 ** Port **   <a name="amplifygen3-Type-BranchDatabaseConnection-Port"></a>
The port to connect to.
Type: Integer
Required: Yes

 ** Username **   <a name="amplifygen3-Type-BranchDatabaseConnection-Username"></a>
The user name to connect as.
Type: String
Required: Yes

## See Also
<a name="API_BranchDatabaseConnection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BranchDatabaseConnection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BranchDatabaseConnection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BranchDatabaseConnection)
