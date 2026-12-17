---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/Welcome.html
---

# Welcome

## AWS IAM CODA
<a name="Welcome_AWS_IAM_CODA"></a>

 AWS IAM CODA lets a service provider obtain scoped access to a customer's AWS accounts with the customer's approval. A service provider uses this API to define capabilities (permission templates, or entitlements that provision no IAM role), bundle them into packages, and offer a package as a delegation to a customer account, or to an organization or organizational units (OUs) in AWS Organizations. The customer uses the same API to accept or reject the delegation. After acceptance, IAM CODA creates a capability grant for each capability in the package in each account that the delegation covers (a linked account), and associates the grants with an access group. An operator is a principal that the access group's resource policy allows to use the grants. To use a grant, an operator calls the IssueGrantContext operation of IAM CODA Access and presents the returned grant context to the AWS STS AssumeRole operation. IAM CODA does not issue credentials.

## AWS IAM CODA Access
<a name="Welcome_AWS_IAM_CODA_Access"></a>

 AWS IAM CODA Access provides access to the IAM role that a capability grant has in its linked account. An operator is a principal that an access group's resource policy allows to call IssueGrantContext. The operator specifies an access group and a capability grant. If the access group's resource policy allows the operator, the grant is associated with the access group, the grant is `ACTIVE`, and its delegation is `ACCEPTED`, IAM CODA returns a grant context, which the operator presents to the AWS STS AssumeRole operation to obtain credentials. No grant context is issued for a `DELEGATION_ONLY` grant, which has no role. Capability providers call the IssueGrantContext operation of IAM CODA Capability instead. To manage capabilities, delegations, and access groups, use the IAM CODA API.
