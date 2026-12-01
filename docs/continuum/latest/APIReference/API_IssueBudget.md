---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_IssueBudget.html
---

# IssueBudget

Per-scan cap on new issues. When a scan produces more pursued findings than the cap, Continuum starts issues for the highest-ranked findings (severity, then CVSS base score) after the scan completes, and records the rest as NOT\_PURSUED with notPursuedReason ISSUE\_BUDGET. Like scan-produced findings not pursued because of the focus mode, those findings are retained by the service but are not returned by GetCodeFinding or ListCodeFindings. The cap applies only to findings a scan produces, never to findings submitted with CreateCodeFinding. 0 removes the cap. The cap in force when a scan starts applies to that scan; a change takes effect at the next scan.

## Contents
<a name="API_IssueBudget_Contents"></a>

 ** maxIssuesPerScan **   <a name="continuum-Type-IssueBudget-maxIssuesPerScan"></a>
Maximum new issues per scan, 1 to 1000. 0 removes the cap.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: Yes

## See Also
<a name="API_IssueBudget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/IssueBudget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/IssueBudget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/IssueBudget)
