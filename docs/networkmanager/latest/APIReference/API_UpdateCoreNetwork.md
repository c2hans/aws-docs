---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_UpdateCoreNetwork.html
---

# UpdateCoreNetwork

Updates the description of a core network.

## Request Syntax
<a name="API_UpdateCoreNetwork_RequestSyntax"></a>

```
PATCH /core-networks/{{coreNetworkId}} HTTP/1.1
Content-type: application/json

{
   "Description": "{{string}}"
}
```

## URI Request Parameters
<a name="API_UpdateCoreNetwork_RequestParameters"></a>

The request uses the following URI parameters.

 ** [coreNetworkId](#API_UpdateCoreNetwork_RequestSyntax) **   <a name="networkmanager-UpdateCoreNetwork-request-uri-CoreNetworkId"></a>
The ID of a core network.
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `^core-network-([0-9a-f]{8,17})$`
Required: Yes

## Request Body
<a name="API_UpdateCoreNetwork_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Description](#API_UpdateCoreNetwork_RequestSyntax) **   <a name="networkmanager-UpdateCoreNetwork-request-Description"></a>
The description of the update.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

## Response Syntax
<a name="API_UpdateCoreNetwork_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "CoreNetwork": {
      "CoreNetworkArn": "string",
      "CoreNetworkId": "string",
      "CreatedAt": number,
      "Description": "string",
      "Edges": [
         {
            "Asn": number,
            "EdgeLocation": "string",
            "InsideCidrBlocks": [ "string" ]
         }
      ],
      "GlobalNetworkId": "string",
      "NetworkFunctionGroups": [
         {
            "EdgeLocations": [ "string" ],
            "Name": "string",
            "Segments": {
               "SendTo": [ "string" ],
               "SendVia": [ "string" ]
            }
         }
      ],
      "Segments": [
         {
            "EdgeLocations": [ "string" ],
            "Name": "string",
            "SharedSegments": [ "string" ]
         }
      ],
      "State": "string",
      "Tags": [
         {
            "Key": "string",
            "Value": "string"
         }
      ]
   }
}
```

## Response Elements
<a name="API_UpdateCoreNetwork_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [CoreNetwork](#API_UpdateCoreNetwork_ResponseSyntax) **   <a name="networkmanager-UpdateCoreNetwork-response-CoreNetwork"></a>
Returns information about a core network update.
Type: [CoreNetwork](API_CoreNetwork.md) object

## Errors
<a name="API_UpdateCoreNetwork_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 403

 ** ConflictException **
There was a conflict processing the request. Updating or deleting the resource can cause an inconsistent state.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 409

 ** InternalServerException **
The request has failed due to an internal error.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource could not be found.
 ** Context **
The specified resource could not be found.
 ** ResourceId **
The ID of the resource.
 ** ResourceType **
The resource type.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** RetryAfterSeconds **
Indicates when to retry the request.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints.
 ** Fields **
The fields that caused the error, if applicable.
 ** Reason **
The reason for the error.
 ** ReasonCode **
A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on `Message`. These are the same codes that a network scope and a network scope principal carry in `StateReason`, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.
HTTP Status Code: 400

## See Also
<a name="API_UpdateCoreNetwork_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/networkmanager-2019-07-05/UpdateCoreNetwork)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/UpdateCoreNetwork)
