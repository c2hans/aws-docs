---
source_url: https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html
---

# GetWebIdentityToken

Returns a signed JSON Web Token (JWT) that represents the calling AWS identity or, if you set `SubjectMode` to `OriginIdentity`, the human user or workload on whose behalf the calling session acts. The returned JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by AWS STS and can be publicly verified using the verification keys published at the issuer's JWKS endpoint.

For a token of type `AWSIdentity` (the default), the `sub` (subject) claim contains the identity that `SubjectMode` selects. Whichever subject mode you use, the `principal_id` claim under the `https://sts.amazonaws.com/` namespace contains the ARN of the principal that requested the token, when that principal has an ARN. For a role session, this is the ARN of the role.

If you set `TokenType` to `JWT_SVID`, AWS STS instead returns a JWT SPIFFE Verifiable Identity Document (JWT-SVID) for the workload identity of the calling session. You can request a JWT-SVID only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. AWS STS sets the `sub` claim to the SPIFFE ID of the workload and the `iss` claim from the workload identity provider, and signs the token with the JWT signer of the provider.

A JWT-SVID contains only the `sub`, `aud`, `iss`, `iat`, `exp`, and `jti` claims. You must specify exactly one audience for a JWT-SVID, and you can't specify `Tags`.

The `iss` claim of a JWT-SVID identifies a public issuer endpoint that publishes OpenID Connect (OIDC) discovery metadata and a JSON Web Key Set (JWKS) for the provider. Services that verify the token (relying parties) can verify a JWT-SVID through standard OIDC discovery from the `iss` value, in the same way as a token of type `AWSIdentity`. They can also verify it with the trust bundle that [GetTrustBundles](API_GetTrustBundles.md) returns.

 `TokenType` is mutually exclusive with `SubjectMode` and `Scope`. If you specify `TokenType`, with either value, you can't also specify `SubjectMode` or `Scope`.

**Note**
The `GetWebIdentityToken` API is not available on the STS Global endpoint.

## Request Parameters
<a name="API_GetWebIdentityToken_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 **Audience.member.N**
The intended recipient of the web identity token. This value populates the `aud` claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use.
If you set `TokenType` to `JWT_SVID`, you must specify exactly one audience.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 1000.
Required: Yes

 ** DurationSeconds **
The duration, in seconds, for which the JSON Web Token (JWT) will remain valid. The value can range from 60 seconds (1 minute) to 3600 seconds (1 hour). If not specified, the default duration is 300 seconds (5 minutes). The token is designed to be short-lived and should be used for proof of identity, then exchanged for credentials or short-lived tokens in the external service.
The token can't remain valid after the calling session expires. If the requested duration ends after the calling session expires, AWS STS rejects the request with `SessionDurationEscalationException`. This applies to both token types. A certificate from [GetCertificate](API_GetCertificate.md), in contrast, can remain valid after the session that requested it expires.
Type: Integer
Valid Range: Minimum value of 60. Maximum value of 3600.
Required: No

 ** Scope **
One or more OAuth 2.0 scope values to include in the JSON Web Token (JWT). AWS STS copies the value exactly as you send it into the top-level `scope` claim of the token. If you don't specify `Scope`, the token doesn't include a `scope` claim.
Separate multiple values with a single space, as defined in [RFC 6749, section 3.3](https://www.rfc-editor.org/rfc/rfc6749#section-3.3) on the IETF website. Don't begin or end `Scope` with a space. Each scope value can contain printable ASCII characters except spaces, double quotation marks (`"`), commas (`,`), and backslashes (`\`).
You can't repeat a scope value. Scope values are case sensitive. This means that `read` and `READ` are separate values.
 `Scope` and `TokenType` are mutually exclusive. If you specify both, AWS STS rejects the request with a validation error, whichever value of `TokenType` you specify.
You can specify `Scope` only when `SubjectMode` is `OriginIdentity` and you request exactly one audience. To specify `Scope`, the calling principal must have permission for the `sts:SetWebIdentityTokenScope` action in addition to `sts:GetWebIdentityToken`. You can use the multivalued `sts:IdentityTokenScope` condition key in a policy to control which scope values a principal can request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\x21\x23-\x2B\x2D-\x5B\x5D-\x7E]+( [\x21\x23-\x2B\x2D-\x5B\x5D-\x7E]+)*`
Required: No

 ** SigningAlgorithm **
The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values are RS256 (RSA with SHA-256) and ES384 (ECDSA using P-384 curve with SHA-384). You can use either algorithm with both token types, `AWSIdentity` and `JWT_SVID`.
Type: String
Length Constraints: Fixed length of 5.
Required: Yes

 ** SubjectMode **
Specifies which identity AWS STS puts in the `sub` (subject) claim of the JSON Web Token (JWT). Valid values are `AWSIdentity` and `OriginIdentity`. If you don't specify a value, AWS STS uses `AWSIdentity`.
 `SubjectMode` and `TokenType` are mutually exclusive. If you specify both, AWS STS rejects the request with a validation error, whichever value of `TokenType` you specify.
+  `AWSIdentity` – The `sub` claim contains the ARN of the calling AWS principal.
+  `OriginIdentity` – The `sub` claim contains the value of the `aws:OriginIdentity/Subject` key in the trusted identity propagation context of the calling session. For example, this can identify the human user or workload on whose behalf the calling session acts. AWS STS also adds a `subject_mode` claim to the token.

  To use `OriginIdentity`, the trusted identity propagation context of the calling session must contain the `aws:OriginIdentity/Subject` key and either the `aws:OriginIdentity/Issuer` key or the `aws:OriginIdentity/FederatedProviderArn` key. If it doesn't, or if the subject is blank, AWS STS rejects the request with a validation error.

   AWS STS denies the request if the subject begins with the text `arn:`, in any combination of uppercase and lowercase letters. AWS STS also denies the request if the subject begins or ends with a space, or contains a control, format, or separator character other than a space.
You can use the `sts:SubjectMode` condition key in a policy to control which subject modes a principal can request.
Type: String
Valid Values: `AWSIdentity | OriginIdentity`
Required: No

 **Tags.member.N**
An optional list of tags to include in the JSON Web Token (JWT). These tags are added as custom claims to the JWT and can be used by the downstream service for authorization decisions.
You can't specify `Tags` if you set `TokenType` to `JWT_SVID`.
Type: Array of [Tag](API_Tag.md) objects
Array Members: Maximum number of 50 items.
Required: No

 ** TokenType **
The type of token to return. Valid values are `AWSIdentity` and `JWT_SVID`. If you don't specify a value, AWS STS uses `AWSIdentity`. Each value returns the following type of token:
AWSIdentity
A JSON Web Token (JWT) that represents the calling AWS identity. You can verify it with the keys at the issuer's JSON Web Key Set (JWKS) endpoint.
JWT\_SVID
A JWT SPIFFE Verifiable Identity Document (JWT-SVID) for the workload identity of the calling session. You can request a JWT-SVID only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. AWS STS sets the `sub` claim to the SPIFFE ID of the workload and the `iss` claim from the workload identity provider. You can't set either value in the request. You can verify a JWT-SVID through OIDC discovery from its `iss` claim, or with the trust bundle that `GetTrustBundles` returns.
With `JWT_SVID`, you must specify exactly one audience, and you can't specify `Tags`.
 `TokenType` is mutually exclusive with `SubjectMode` and `Scope`. If you specify `TokenType`, with either value, and also specify `SubjectMode` or `Scope`, AWS STS rejects the request with a validation error.
You can use the `sts:TokenType` condition key in a policy to control which token types a principal can request.
Type: String
Valid Values: `AWSIdentity | JWT_SVID`
Required: No

## Response Elements
<a name="API_GetWebIdentityToken_ResponseElements"></a>

The following elements are returned by the service.

 ** Expiration **
The date and time when the web identity token expires, in UTC. The expiration is determined by adding the `DurationSeconds` value to the time the token was issued. After this time, the token should no longer be considered valid.
Type: Timestamp

 ** WebIdentityToken **
A signed JSON Web Token (JWT) that represents the caller's AWS identity or, if you set `SubjectMode` to `OriginIdentity`, the human user or workload on whose behalf the calling session acts. The token contains standard JWT claims such as subject, audience, expiration time, and additional identity attributes added by STS as custom claims. These can include the `principal_id` claim, which contains the ARN of the principal that requested the token, whichever subject mode you use. You can also add your own custom claims to the token by passing tags as request parameters to the `GetWebIdentityToken` API. The token is signed using the specified signing algorithm and can be verified using the verification keys available at the issuer's JWKS endpoint.
If you set `TokenType` to `JWT_SVID`, the token is a SPIFFE JWT-SVID instead. A JWT-SVID contains only the `sub` (the SPIFFE ID of the workload), `aud`, `iss`, `iat`, `exp`, and `jti` claims. You can verify it through OIDC discovery from its `iss` claim, or with the trust bundle that `GetTrustBundles` returns.
Type: String

## Errors
<a name="API_GetWebIdentityToken_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** JWTPayloadSizeExceeded **
The requested token payload size exceeds the maximum allowed size. Reduce the number of request tags included in the `GetWebIdentityToken` API call to reduce the token payload size.
HTTP Status Code: 400

 ** OutboundWebIdentityFederationDisabled **
The outbound web identity federation feature is not enabled for this account. To use this feature, you must first enable it through the AWS Management Console or API.
HTTP Status Code: 403

 ** RegionalSignerUnavailable **
The workload identity provider has a signer of the requested type, but no signer in the AWS Region that you sent the request to can sign it right now. This can happen for the following reasons:
+ The signer isn't active yet. A newly added signer doesn't start signing until its scheduled start time. Retry the request after that time.
+ The certificate authority (CA) that the signer uses for `GetCertificate` can't issue certificates in this Region, for example because you disabled the CA, it expired, or it doesn't exist in this Region. Make sure that the signing CA is active and properly configured, or ask your administrator to check its status.
+ The account that owns the workload identity provider for `GetCertificate` isn't active. For example, the account is suspended or closed.
HTTP Status Code: 404

 ** SessionDurationEscalation **
The requested token duration would extend the session beyond its original expiration time. You cannot use this operation to extend the lifetime of a session beyond what was granted when the session was originally created.
HTTP Status Code: 403

 ** SignerNotConfigured **
The workload identity provider for the calling session doesn't have a signer for the type of credential that you requested. To call `GetCertificate`, the provider must have an X.509 signer. To call `GetWebIdentityToken` with a `TokenType` of `JWT_SVID`, the provider must have a JWT signer. Add a signer of that type to the provider, or ask your administrator to add one, and then retry the request.
HTTP Status Code: 404

## Examples
<a name="API_GetWebIdentityToken_Examples"></a>

### Example
<a name="API_GetWebIdentityToken_Example_1"></a>

This example illustrates one usage of GetWebIdentityToken.

#### Sample Request
<a name="API_GetWebIdentityToken_Example_1_Request"></a>

```
               aws sts get-web-identity-token \
               --audience test \
               --signing-algorithm RS256 \
               --duration-seconds 300
```

#### Sample Response
<a name="API_GetWebIdentityToken_Example_1_Response"></a>

```
               {
                   "WebIdentityToken": "token",
                   "Expiration": "2025-11-11T22:44:21.703000+00:00"
               }
```

## See Also
<a name="API_GetWebIdentityToken_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/sts-2011-06-15/GetWebIdentityToken)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/sts-2011-06-15/GetWebIdentityToken)
