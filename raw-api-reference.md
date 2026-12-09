# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonOpensearchClient](amazon_opensearch/client.py)

## AccessPolicy

> Source: [AccessPolicy](amazon_opensearch/apis/access_policy.py)

<details>
<summary><code>def create_access_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the resources within them, and allow a user to access that data irrespective of the access mechanism or network source. For more information, see Data access control for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy.with_raw_response.create_access_policy(
    XAmzTarget.OPEN_SEARCH_SERVERLESS_CREATE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy.with_raw_response.create_access_policy(
    XAmzTarget.OPEN_SEARCH_SERVERLESS_CREATE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_opensearch/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateAccessPolicyErrorBody](amazon_opensearch/errors/create_access_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAccessPolicyErrorBody](amazon_opensearch/errors/create_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_policy(x_amz_target: XAmzTargetDeleteAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch Serverless access policy. For more information, see Data access control for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy.with_raw_response.delete_access_policy(
    XAmzTargetDeleteAccessPolicy.OPEN_SEARCH_SERVERLESS_DELETE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy.with_raw_response.delete_access_policy(
    XAmzTargetDeleteAccessPolicy.OPEN_SEARCH_SERVERLESS_DELETE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAccessPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_delete_access_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteAccessPolicyErrorBody](amazon_opensearch/errors/delete_access_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessPolicyErrorBody](amazon_opensearch/errors/delete_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_policy(x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an OpenSearch Serverless access policy. For more information, see Data access control for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy.with_raw_response.get_access_policy(
    XAmzTargetGetAccessPolicy.OPEN_SEARCH_SERVERLESS_GET_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy.with_raw_response.get_access_policy(
    XAmzTargetGetAccessPolicy.OPEN_SEARCH_SERVERLESS_GET_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccessPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_get_access_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetAccessPolicyErrorBody](amazon_opensearch/errors/get_access_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccessPolicyErrorBody](amazon_opensearch/errors/get_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_policies(x_amz_target: XAmzTargetListAccessPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccessPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a list of OpenSearch Serverless access policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy.with_raw_response.list_access_policies(
    XAmzTargetListAccessPolicies.OPEN_SEARCH_SERVERLESS_LIST_ACCESS_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPoliciesErrorBody
```

**Async**

```python
result = await async_client.access_policy.with_raw_response.list_access_policies(
    XAmzTargetListAccessPolicies.OPEN_SEARCH_SERVERLESS_LIST_ACCESS_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccessPoliciesOrStr](amazon_opensearch/models/enums/x_amz_target_list_access_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListAccessPoliciesErrorBody](amazon_opensearch/errors/list_access_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccessPoliciesErrorBody](amazon_opensearch/errors/list_access_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_access_policy(x_amz_target: XAmzTargetUpdateAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an OpenSearch Serverless access policy. For more information, see Data access control for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_policy.with_raw_response.update_access_policy(
    XAmzTargetUpdateAccessPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessPolicyErrorBody
```

**Async**

```python
result = await async_client.access_policy.with_raw_response.update_access_policy(
    XAmzTargetUpdateAccessPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_ACCESS_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAccessPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_update_access_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateAccessPolicyErrorBody](amazon_opensearch/errors/update_access_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAccessPolicyErrorBody](amazon_opensearch/errors/update_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Capability

> Source: [Capability](amazon_opensearch/apis/capability.py)

<details>
<summary><code>def deregister_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeregisterCapabilityResponse, DeregisterCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its associated configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capability.with_raw_response.deregister_capability("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterCapabilityErrorBody
```

**Async**

```python
result = await async_client.capability.with_raw_response.deregister_capability(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeregisterCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the OpenSearch UI application to deregister the capability from. |
| <code>capability_name</code> | <code>str</code> | The name of the capability to deregister. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeregisterCapabilityResponse](amazon_opensearch/models/deregister_capability_response.py), [DeregisterCapabilityErrorBody](amazon_opensearch/errors/deregister_capability_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeregisterCapabilityResponse](amazon_opensearch/models/deregister_capability_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeregisterCapabilityErrorBody](amazon_opensearch/errors/deregister_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCapabilityResponse, GetCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a registered capability for an OpenSearch UI application, including its configuration and current status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capability.with_raw_response.get_capability("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapabilityErrorBody
```

**Async**

```python
result = await async_client.capability.with_raw_response.get_capability("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the OpenSearch UI application. |
| <code>capability_name</code> | <code>str</code> | The name of the capability to retrieve information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetCapabilityResponse](amazon_opensearch/models/get_capability_response.py), [GetCapabilityErrorBody](amazon_opensearch/errors/get_capability_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCapabilityResponse](amazon_opensearch/models/get_capability_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCapabilityErrorBody](amazon_opensearch/errors/get_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_capability(application_id: str, *, body: OpensearchApplicationCapabilityRegister202111Request | OpensearchApplicationCapabilityRegister202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterCapabilityResponse, RegisterCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities, such as AI features, for a given application. The capability configuration defines the type and settings of the capability to register. For more information about the AI features, see Agentic AI for OpenSearch UI.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capability.with_raw_response.register_capability("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCapabilityErrorBody
```

**Async**

```python
result = await async_client.capability.with_raw_response.register_capability("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCapabilityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the OpenSearch UI application to register the capability for. |
| <code>body</code> | <code>[OpensearchApplicationCapabilityRegister202111Request](amazon_opensearch/models/opensearch_application_capability_register202111_request.py) \| [OpensearchApplicationCapabilityRegister202111RequestDict](amazon_opensearch/models/opensearch_application_capability_register202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RegisterCapabilityResponse](amazon_opensearch/models/register_capability_response.py), [RegisterCapabilityErrorBody](amazon_opensearch/errors/register_capability_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterCapabilityResponse](amazon_opensearch/models/register_capability_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterCapabilityErrorBody](amazon_opensearch/errors/register_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_opensearch/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Collection

> Source: [Collection](amazon_opensearch/apis/collection.py)

<details>
<summary><code>def batch_get_collection(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards endpoint, and FIPS-compliant endpoints. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection.with_raw_response.batch_get_collection(
    XAmzTargetAmazonOpenSearchServiceCollectionApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollectionErrorBody
```

**Async**

```python
result = await async_client.collection.with_raw_response.batch_get_collection(
    XAmzTargetAmazonOpenSearchServiceCollectionApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_collection_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [BatchGetCollectionErrorBody](amazon_opensearch/errors/batch_get_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetCollectionErrorBody](amazon_opensearch/errors/batch_get_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_collection(x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new OpenSearch Serverless collection. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection.with_raw_response.create_collection(
    XAmzTargetCreateCollection.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollectionErrorBody
```

**Async**

```python
result = await async_client.collection.with_raw_response.create_collection(
    XAmzTargetCreateCollection.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCollectionOrStr](amazon_opensearch/models/enums/x_amz_target_create_collection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateCollectionErrorBody](amazon_opensearch/errors/create_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCollectionErrorBody](amazon_opensearch/errors/create_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_collection(x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch Serverless collection. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection.with_raw_response.delete_collection(
    XAmzTargetDeleteCollection.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollectionErrorBody
```

**Async**

```python
result = await async_client.collection.with_raw_response.delete_collection(
    XAmzTargetDeleteCollection.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCollectionOrStr](amazon_opensearch/models/enums/x_amz_target_delete_collection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteCollectionErrorBody](amazon_opensearch/errors/delete_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCollectionErrorBody](amazon_opensearch/errors/delete_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collections(x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCollectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all OpenSearch Serverless collections. For more information, see Creating and managing Amazon OpenSearch Serverless collections. Make sure to include an empty request body {} if you don't include any collection filters in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection.with_raw_response.list_collections(
    XAmzTargetListCollections.OPEN_SEARCH_SERVERLESS_LIST_COLLECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollectionsErrorBody
```

**Async**

```python
result = await async_client.collection.with_raw_response.list_collections(
    XAmzTargetListCollections.OPEN_SEARCH_SERVERLESS_LIST_COLLECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCollectionsOrStr](amazon_opensearch/models/enums/x_amz_target_list_collections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListCollectionsErrorBody](amazon_opensearch/errors/list_collections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCollectionsErrorBody](amazon_opensearch/errors/list_collections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_collection(x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an OpenSearch Serverless collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection.with_raw_response.update_collection(
    XAmzTargetUpdateCollection.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollectionErrorBody
```

**Async**

```python
result = await async_client.collection.with_raw_response.update_collection(
    XAmzTargetUpdateCollection.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCollectionOrStr](amazon_opensearch/models/enums/x_amz_target_update_collection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateCollectionErrorBody](amazon_opensearch/errors/update_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCollectionErrorBody](amazon_opensearch/errors/update_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CollectionGroup

> Source: [CollectionGroup](amazon_opensearch/apis/collection_group.py)

<details>
<summary><code>def batch_get_collection_group(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetCollectionGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns attributes for one or more collection groups, including capacity limits and the number of collections in each group. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection_group.with_raw_response.batch_get_collection_group(
    XAmzTargetAmazonOpenSearchServiceCollectionGroupApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollectionGroupErrorBody
```

**Async**

```python
result = await async_client.collection_group.with_raw_response.batch_get_collection_group(
    XAmzTargetAmazonOpenSearchServiceCollectionGroupApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCollectionGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_collection_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [BatchGetCollectionGroupErrorBody](amazon_opensearch/errors/batch_get_collection_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetCollectionGroupErrorBody](amazon_opensearch/errors/batch_get_collection_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_collection_group(x_amz_target: XAmzTargetCreateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCollectionGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits. For more information, see Managing collection groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection_group.with_raw_response.create_collection_group(
    XAmzTargetCreateCollectionGroup.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollectionGroupErrorBody
```

**Async**

```python
result = await async_client.collection_group.with_raw_response.create_collection_group(
    XAmzTargetCreateCollectionGroup.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCollectionGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCollectionGroupOrStr](amazon_opensearch/models/enums/x_amz_target_create_collection_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateCollectionGroupErrorBody](amazon_opensearch/errors/create_collection_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCollectionGroupErrorBody](amazon_opensearch/errors/create_collection_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_collection_group(x_amz_target: XAmzTargetDeleteCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCollectionGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a collection group. You can only delete empty collection groups that contain no collections. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection_group.with_raw_response.delete_collection_group(
    XAmzTargetDeleteCollectionGroup.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollectionGroupErrorBody
```

**Async**

```python
result = await async_client.collection_group.with_raw_response.delete_collection_group(
    XAmzTargetDeleteCollectionGroup.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCollectionGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCollectionGroupOrStr](amazon_opensearch/models/enums/x_amz_target_delete_collection_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteCollectionGroupErrorBody](amazon_opensearch/errors/delete_collection_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCollectionGroupErrorBody](amazon_opensearch/errors/delete_collection_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_collection_groups(x_amz_target: XAmzTargetListCollectionGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCollectionGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of collection groups. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection_group.with_raw_response.list_collection_groups(
    XAmzTargetListCollectionGroups.OPEN_SEARCH_SERVERLESS_LIST_COLLECTION_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollectionGroupsErrorBody
```

**Async**

```python
result = await async_client.collection_group.with_raw_response.list_collection_groups(
    XAmzTargetListCollectionGroups.OPEN_SEARCH_SERVERLESS_LIST_COLLECTION_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCollectionGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCollectionGroupsOrStr](amazon_opensearch/models/enums/x_amz_target_list_collection_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListCollectionGroupsErrorBody](amazon_opensearch/errors/list_collection_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCollectionGroupsErrorBody](amazon_opensearch/errors/list_collection_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_collection_group(x_amz_target: XAmzTargetUpdateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCollectionGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description and capacity limits of a collection group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.collection_group.with_raw_response.update_collection_group(
    XAmzTargetUpdateCollectionGroup.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollectionGroupErrorBody
```

**Async**

```python
result = await async_client.collection_group.with_raw_response.update_collection_group(
    XAmzTargetUpdateCollectionGroup.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCollectionGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCollectionGroupOrStr](amazon_opensearch/models/enums/x_amz_target_update_collection_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateCollectionGroupErrorBody](amazon_opensearch/errors/update_collection_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCollectionGroupErrorBody](amazon_opensearch/errors/update_collection_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Config

> Source: [Config](amazon_opensearch/apis/config.py)

<details>
<summary><code>def cancel_domain_config_change(domain_name: str, *, body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChangeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a pending configuration change on an Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.cancel_domain_config_change("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDomainConfigChangeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDomainConfigChangeErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.cancel_domain_config_change("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDomainConfigChangeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDomainConfigChangeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainConfigCancel202111Request](amazon_opensearch/models/opensearch_domain_config_cancel202111_request.py) \| [OpensearchDomainConfigCancel202111RequestDict](amazon_opensearch/models/opensearch_domain_config_cancel202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py), [CancelDomainConfigChangeErrorBody](amazon_opensearch/errors/cancel_domain_config_change_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelDomainConfigChangeErrorBody](amazon_opensearch/errors/cancel_domain_config_change_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_domain_config_change1(domain_name: str, *, body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChange1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a pending configuration change on an Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.cancel_domain_config_change1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDomainConfigChangeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDomainConfigChange1ErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.cancel_domain_config_change1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDomainConfigChangeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDomainConfigChange1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Name of the OpenSearch Service domain configuration request to cancel. |
| <code>body</code> | <code>[EsDomainConfigCancel201511Request](amazon_opensearch/models/es_domain_config_cancel201511_request.py) \| [EsDomainConfigCancel201511RequestDict](amazon_opensearch/models/es_domain_config_cancel201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py), [CancelDomainConfigChange1ErrorBody](amazon_opensearch/errors/cancel_domain_config_change1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelDomainConfigChange1ErrorBody](amazon_opensearch/errors/cancel_domain_config_change1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainConfigResponse, DescribeDomainConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the configuration of an Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.describe_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainConfigErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.describe_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Name of the OpenSearch Service domain configuration that you want to describe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainConfigResponse](amazon_opensearch/models/describe_domain_config_response.py), [DescribeDomainConfigErrorBody](amazon_opensearch/errors/describe_domain_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainConfigResponse](amazon_opensearch/models/describe_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainConfigErrorBody](amazon_opensearch/errors/describe_domain_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_elasticsearch_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides cluster configuration information about the specified Elasticsearch domain, such as the state, creation date, update version, and update date for cluster options.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.describe_elasticsearch_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainConfigErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.describe_elasticsearch_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The Elasticsearch domain that you want to get information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py), [DescribeElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_config(domain_name: str, *, body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainConfigResponse, UpdateDomainConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.update_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainConfigErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.update_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain that you're updating. |
| <code>body</code> | <code>[OpensearchDomainConfig202111Request](amazon_opensearch/models/opensearch_domain_config202111_request.py) \| [OpensearchDomainConfig202111RequestDict](amazon_opensearch/models/opensearch_domain_config202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateDomainConfigResponse](amazon_opensearch/models/update_domain_config_response.py), [UpdateDomainConfigErrorBody](amazon_opensearch/errors/update_domain_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainConfigResponse](amazon_opensearch/models/update_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainConfigErrorBody](amazon_opensearch/errors/update_domain_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_elasticsearch_domain_config(domain_name: str, *, body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance type and the number of instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.config.with_raw_response.update_elasticsearch_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateElasticsearchDomainConfigErrorBody
```

**Async**

```python
result = await async_client.config.with_raw_response.update_elasticsearch_domain_config("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateElasticsearchDomainConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the Elasticsearch domain that you are updating. |
| <code>body</code> | <code>[EsDomainConfig201511Request](amazon_opensearch/models/es_domain_config201511_request.py) \| [EsDomainConfig201511RequestDict](amazon_opensearch/models/es_domain_config201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py), [UpdateElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataSourceApi

> Source: [DataSourceApi](amazon_opensearch/apis/data_source_api.py)

<details>
<summary><code>def add_data_source(domain_name: str, *, body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddDataSourceResponse, AddDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new direct-query data source to the specified domain. For more information, see Creating Amazon OpenSearch Service data source integrations with Amazon S3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_api.with_raw_response.add_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_source_api.with_raw_response.add_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain to add the data source to. |
| <code>body</code> | <code>[OpensearchDomainDataSource202111Request](amazon_opensearch/models/opensearch_domain_data_source202111_request.py) \| [OpensearchDomainDataSource202111RequestDict](amazon_opensearch/models/opensearch_domain_data_source202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AddDataSourceResponse](amazon_opensearch/models/add_data_source_response.py), [AddDataSourceErrorBody](amazon_opensearch/errors/add_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddDataSourceResponse](amazon_opensearch/models/add_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddDataSourceErrorBody](amazon_opensearch/errors/add_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a direct-query data source. For more information, see Deleting an Amazon OpenSearch Service data source with Amazon S3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_api.with_raw_response.delete_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_source_api.with_raw_response.delete_data_source(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>name</code> | <code>str</code> | The name of the data source to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteDataSourceResponse](amazon_opensearch/models/delete_data_source_response.py), [DeleteDataSourceErrorBody](amazon_opensearch/errors/delete_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDataSourceResponse](amazon_opensearch/models/delete_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataSourceErrorBody](amazon_opensearch/errors/delete_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a direct query data source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_api.with_raw_response.get_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_source_api.with_raw_response.get_data_source(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>name</code> | <code>str</code> | The name of the data source to get information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetDataSourceResponse](amazon_opensearch/models/get_data_source_response.py), [GetDataSourceErrorBody](amazon_opensearch/errors/get_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSourceResponse](amazon_opensearch/models/get_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSourceErrorBody](amazon_opensearch/errors/get_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_sources(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists direct-query data sources for a specific domain. For more information, see For more information, see Working with Amazon OpenSearch Service direct queries with Amazon S3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_api.with_raw_response.list_data_sources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

**Async**

```python
result = await async_client.data_source_api.with_raw_response.list_data_sources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDataSourcesResponse](amazon_opensearch/models/list_data_sources_response.py), [ListDataSourcesErrorBody](amazon_opensearch/errors/list_data_sources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSourcesResponse](amazon_opensearch/models/list_data_sources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSourcesErrorBody](amazon_opensearch/errors/list_data_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_source(domain_name: str, name: str, *, body: OpensearchDomainDataSource202111RequestUpdateDataSource | OpensearchDomainDataSource202111RequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a direct-query data source. For more information, see Working with Amazon OpenSearch Service data source integrations with Amazon S3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_api.with_raw_response.update_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_source_api.with_raw_response.update_data_source(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>name</code> | <code>str</code> | The name of the data source to modify. |
| <code>body</code> | <code>[OpensearchDomainDataSource202111RequestUpdateDataSource](amazon_opensearch/models/opensearch_domain_data_source202111_request_update_data_source.py) \| [OpensearchDomainDataSource202111RequestUpdateDataSourceDict](amazon_opensearch/models/opensearch_domain_data_source202111_request_update_data_source.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateDataSourceResponse](amazon_opensearch/models/update_data_source_response.py), [UpdateDataSourceErrorBody](amazon_opensearch/errors/update_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDataSourceResponse](amazon_opensearch/models/update_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDataSourceErrorBody](amazon_opensearch/errors/update_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domain

> Source: [Domain](amazon_opensearch/apis/domain.py)

<details>
<summary><code>def list_domain_names(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainNamesResponse, ListDomainNamesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_domain_names()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNamesErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_domain_names()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>engine_type</code> | <code>[EngineTypeListDomainNamesOrStr](amazon_opensearch/models/enums/engine_type_list_domain_names.py) \| None</code> | Filters the output by domain engine type.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDomainNamesResponse](amazon_opensearch/models/list_domain_names_response.py), [ListDomainNamesErrorBody](amazon_opensearch/errors/list_domain_names_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainNamesResponse](amazon_opensearch/models/list_domain_names_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainNamesErrorBody](amazon_opensearch/errors/list_domain_names_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_names1(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListDomainNamesResponse, ListDomainNames1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the name of all Elasticsearch domains owned by the current user's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_domain_names1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNames1ErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_domain_names1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNames1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>engine_type</code> | <code>[EngineTypeListDomainNamesOrStr](amazon_opensearch/models/enums/engine_type_list_domain_names.py) \| None</code> | Optional parameter to filter the output by domain engine type. Acceptable values are 'Elasticsearch' and 'OpenSearch'.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListDomainNamesResponse](amazon_opensearch/models/es_list_domain_names_response.py), [ListDomainNames1ErrorBody](amazon_opensearch/errors/list_domain_names1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListDomainNamesResponse](amazon_opensearch/models/es_list_domain_names_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainNames1ErrorBody](amazon_opensearch/errors/list_domain_names1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains_for_package(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_domains_for_package("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackageErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_domains_for_package("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The unique identifier of the package for which to list associated domains. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListDomainsForPackage operation returns a nextToken, you can include the returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py), [ListDomainsForPackageErrorBody](amazon_opensearch/errors/list_domains_for_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsForPackageErrorBody](amazon_opensearch/errors/list_domains_for_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains_for_package1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Amazon ES domains associated with the package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_domains_for_package1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage1ErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_domains_for_package1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The package for which to list domains. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of domains.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py), [ListDomainsForPackage1ErrorBody](amazon_opensearch/errors/list_domains_for_package1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsForPackage1ErrorBody](amazon_opensearch/errors/list_domains_for_package1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_packages_for_domain(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_packages_for_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomainErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_packages_for_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain for which you want to list associated packages. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListPackagesForDomain operation returns a nextToken, you can include the returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py), [ListPackagesForDomainErrorBody](amazon_opensearch/errors/list_packages_for_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackagesForDomainErrorBody](amazon_opensearch/errors/list_packages_for_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_packages_for_domain1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all packages associated with the Amazon ES domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain.with_raw_response.list_packages_for_domain1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain1ErrorBody
```

**Async**

```python
result = await async_client.domain.with_raw_response.list_packages_for_domain1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain for which you want to list associated packages. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of packages.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py), [ListPackagesForDomain1ErrorBody](amazon_opensearch/errors/list_packages_for_domain1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackagesForDomain1ErrorBody](amazon_opensearch/errors/list_packages_for_domain1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Es

> Source: [Es](amazon_opensearch/apis/es.py)

<details>
<summary><code>def accept_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination domain owner to accept an inbound cross-cluster search connection request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.accept_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.accept_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundCrossClusterSearchConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the inbound connection that you want to accept. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py), [AcceptInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def authorize_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainAuthorizeVpcEndpointAccess202111Request | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.authorize_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizeVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeVpcEndpointAccessErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.authorize_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizeVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeVpcEndpointAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain to provide access to. |
| <code>body</code> | <code>[OpensearchDomainAuthorizeVpcEndpointAccess202111Request](amazon_opensearch/models/opensearch_domain_authorize_vpc_endpoint_access202111_request.py) \| [OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict](amazon_opensearch/models/opensearch_domain_authorize_vpc_endpoint_access202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py), [AuthorizeVpcEndpointAccessErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AuthorizeVpcEndpointAccessErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def authorize_vpc_endpoint_access1(domain_name: str, *, body: EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccess1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.authorize_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizeVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeVpcEndpointAccess1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.authorize_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorizeVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AuthorizeVpcEndpointAccess1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain to provide access to. |
| <code>body</code> | <code>[EsDomainAuthorizeVpcEndpointAccess201511Request](amazon_opensearch/models/es_domain_authorize_vpc_endpoint_access201511_request.py) \| [EsDomainAuthorizeVpcEndpointAccess201511RequestDict](amazon_opensearch/models/es_domain_authorize_vpc_endpoint_access201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py), [AuthorizeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AuthorizeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelElasticsearchServiceSoftwareUpdateResponse, CancelElasticsearchServiceSoftwareUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation before the AutomatedUpdateDate and when the UpdateStatus is in the PENDING_UPDATE state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.cancel_elasticsearch_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelElasticsearchServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelElasticsearchServiceSoftwareUpdateErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.cancel_elasticsearch_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelElasticsearchServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelElasticsearchServiceSoftwareUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsServiceSoftwareUpdateCancel201511Request](amazon_opensearch/models/es_service_software_update_cancel201511_request.py) \| [EsServiceSoftwareUpdateCancel201511RequestDict](amazon_opensearch/models/es_service_software_update_cancel201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CancelElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_elasticsearch_service_software_update_response.py), [CancelElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_elasticsearch_service_software_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_elasticsearch_service_software_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_elasticsearch_service_software_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_elasticsearch_domain(*, body: EsDomain201511Request | EsDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateElasticsearchDomainResponse, CreateElasticsearchDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Elasticsearch domain. For more information, see Creating Elasticsearch Domains in the Amazon Elasticsearch Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.create_elasticsearch_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateElasticsearchDomainErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.create_elasticsearch_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateElasticsearchDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsDomain201511Request](amazon_opensearch/models/es_domain201511_request.py) \| [EsDomain201511RequestDict](amazon_opensearch/models/es_domain201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateElasticsearchDomainResponse](amazon_opensearch/models/create_elasticsearch_domain_response.py), [CreateElasticsearchDomainErrorBody](amazon_opensearch/errors/create_elasticsearch_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateElasticsearchDomainResponse](amazon_opensearch/models/create_elasticsearch_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateElasticsearchDomainErrorBody](amazon_opensearch/errors/create_elasticsearch_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_outbound_cross_cluster_search_connection(*, body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateOutboundCrossClusterSearchConnectionResponse, CreateOutboundCrossClusterSearchConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cross-cluster search connection from a source domain to a destination domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.create_outbound_cross_cluster_search_connection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOutboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOutboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.create_outbound_cross_cluster_search_connection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOutboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOutboundCrossClusterSearchConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsCcsOutboundConnection201511Request](amazon_opensearch/models/es_ccs_outbound_connection201511_request.py) \| [EsCcsOutboundConnection201511RequestDict](amazon_opensearch/models/es_ccs_outbound_connection201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/create_outbound_cross_cluster_search_connection_response.py), [CreateOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/create_outbound_cross_cluster_search_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/create_outbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/create_outbound_cross_cluster_search_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpc_endpoint(*, body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon OpenSearch Service-managed VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.create_vpc_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpointErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.create_vpc_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsVpcEndpoints201511Request](amazon_opensearch/models/es_vpc_endpoints201511_request.py) \| [EsVpcEndpoints201511RequestDict](amazon_opensearch/models/es_vpc_endpoints201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py), [CreateVpcEndpointErrorBody](amazon_opensearch/errors/create_vpc_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVpcEndpointErrorBody](amazon_opensearch/errors/create_vpc_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteElasticsearchDomainResponse, DeleteElasticsearchDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it cannot be recovered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.delete_elasticsearch_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteElasticsearchDomainErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.delete_elasticsearch_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteElasticsearchDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the Elasticsearch domain that you want to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteElasticsearchDomainResponse](amazon_opensearch/models/delete_elasticsearch_domain_response.py), [DeleteElasticsearchDomainErrorBody](amazon_opensearch/errors/delete_elasticsearch_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteElasticsearchDomainResponse](amazon_opensearch/models/delete_elasticsearch_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteElasticsearchDomainErrorBody](amazon_opensearch/errors/delete_elasticsearch_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_elasticsearch_service_role(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteElasticsearchServiceRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains before deleting the role. See Deleting Elasticsearch Service Role in VPC Endpoints for Amazon Elasticsearch Service Domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.delete_elasticsearch_service_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteElasticsearchServiceRoleErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.delete_elasticsearch_service_role()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteElasticsearchServiceRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [DeleteElasticsearchServiceRoleErrorBody](amazon_opensearch/errors/delete_elasticsearch_service_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteElasticsearchServiceRoleErrorBody](amazon_opensearch/errors/delete_elasticsearch_service_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInboundCrossClusterSearchConnectionResponse, DeleteInboundCrossClusterSearchConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination domain owner to delete an existing inbound cross-cluster search connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.delete_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.delete_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInboundCrossClusterSearchConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the inbound connection that you want to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_inbound_cross_cluster_search_connection_response.py), [DeleteInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_inbound_cross_cluster_search_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_inbound_cross_cluster_search_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_outbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteOutboundCrossClusterSearchConnectionResponse, DeleteOutboundCrossClusterSearchConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the source domain owner to delete an existing outbound cross-cluster search connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.delete_outbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteOutboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.delete_outbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteOutboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutboundCrossClusterSearchConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the outbound connection that you want to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_outbound_cross_cluster_search_connection_response.py), [DeleteOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_outbound_cross_cluster_search_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_outbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_outbound_cross_cluster_search_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_endpoint(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.delete_vpc_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpointErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.delete_vpc_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_endpoint_id</code> | <code>str</code> | The unique identifier of the endpoint to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py), [DeleteVpcEndpointErrorBody](amazon_opensearch/errors/delete_vpc_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVpcEndpointErrorBody](amazon_opensearch/errors/delete_vpc_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_auto_tunes(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainAutoTunesResponse, DescribeDomainAutoTunesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more information, see Auto-Tune for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_domain_auto_tunes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainAutoTunesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainAutoTunesErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_domain_auto_tunes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainAutoTunesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainAutoTunesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Name of the domain that you want Auto-Tune details about. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial DescribeDomainAutoTunes operation returns a nextToken, you can include the returned nextToken in subsequent DescribeDomainAutoTunes operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainAutoTunesResponse](amazon_opensearch/models/describe_domain_auto_tunes_response.py), [DescribeDomainAutoTunesErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainAutoTunesResponse](amazon_opensearch/models/describe_domain_auto_tunes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainAutoTunesErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_auto_tunes1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsDescribeDomainAutoTunesResponse, DescribeDomainAutoTunes1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type, description, severity, and scheduled date.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_domain_auto_tunes1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsDescribeDomainAutoTunesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainAutoTunes1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_domain_auto_tunes1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsDescribeDomainAutoTunesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainAutoTunes1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Specifies the domain name for which you want Auto-Tune action details. |
| <code>max_results</code> | <code>int \| None</code> | Set this value to limit the number of results returned. If not specified, defaults to 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsDescribeDomainAutoTunesResponse](amazon_opensearch/models/es_describe_domain_auto_tunes_response.py), [DescribeDomainAutoTunes1ErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsDescribeDomainAutoTunesResponse](amazon_opensearch/models/es_describe_domain_auto_tunes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainAutoTunes1ErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_change_progress(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain. For more information, see Making configuration changes in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_domain_change_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainChangeProgressErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_domain_change_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainChangeProgressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain to get progress information for. |
| <code>changeid</code> | <code>str \| None</code> | The specific change ID for which you want to get progress information. If omitted, the request returns information about the most recent configuration change.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py), [DescribeDomainChangeProgressErrorBody](amazon_opensearch/errors/describe_domain_change_progress_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainChangeProgressErrorBody](amazon_opensearch/errors/describe_domain_change_progress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_change_progress1(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgress1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the current blue/green deployment happening on a domain, including a change ID, status, and progress stages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_domain_change_progress1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainChangeProgress1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_domain_change_progress1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainChangeProgress1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain you want to get the progress information about. |
| <code>changeid</code> | <code>str \| None</code> | The specific change ID for which you want to get progress information. This is an optional parameter. If omitted, the service returns information about the most recent configuration change.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py), [DescribeDomainChangeProgress1ErrorBody](amazon_opensearch/errors/describe_domain_change_progress1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainChangeProgress1ErrorBody](amazon_opensearch/errors/describe_domain_change_progress1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeElasticsearchDomainResponse, DescribeElasticsearchDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns domain configuration information about the specified Elasticsearch domain, including the domain ID, domain endpoint, and domain ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_elasticsearch_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_elasticsearch_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the Elasticsearch domain for which you want information. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeElasticsearchDomainResponse](amazon_opensearch/models/describe_elasticsearch_domain_response.py), [DescribeElasticsearchDomainErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeElasticsearchDomainResponse](amazon_opensearch/models/describe_elasticsearch_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeElasticsearchDomainErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_elasticsearch_domain_config2(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfig2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides cluster configuration information about the specified Elasticsearch domain, such as the state, creation date, update version, and update date for cluster options.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_elasticsearch_domain_config2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainConfig2ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_elasticsearch_domain_config2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainConfig2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The Elasticsearch domain that you want to get information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py), [DescribeElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_elasticsearch_domains(*, body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeElasticsearchDomainsResponse, DescribeElasticsearchDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns domain configuration information about the specified Elasticsearch domains, including the domain ID, domain endpoint, and domain ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_elasticsearch_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_elasticsearch_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsDomainInfo201511Request](amazon_opensearch/models/es_domain_info201511_request.py) \| [EsDomainInfo201511RequestDict](amazon_opensearch/models/es_domain_info201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeElasticsearchDomainsResponse](amazon_opensearch/models/describe_elasticsearch_domains_response.py), [DescribeElasticsearchDomainsErrorBody](amazon_opensearch/errors/describe_elasticsearch_domains_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeElasticsearchDomainsResponse](amazon_opensearch/models/describe_elasticsearch_domains_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeElasticsearchDomainsErrorBody](amazon_opensearch/errors/describe_elasticsearch_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_elasticsearch_instance_type_limits(instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr, elasticsearch_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeElasticsearchInstanceTypeLimitsResponse, DescribeElasticsearchInstanceTypeLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing Domain, specify the DomainName to know what Limits are supported for modifying.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_elasticsearch_instance_type_limits(
    InstanceTypeDescribeElasticsearchInstanceTypeLimits.M3_MEDIUM_ELASTICSEARCH, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchInstanceTypeLimitsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchInstanceTypeLimitsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_elasticsearch_instance_type_limits(
    InstanceTypeDescribeElasticsearchInstanceTypeLimits.M3_MEDIUM_ELASTICSEARCH, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeElasticsearchInstanceTypeLimitsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeElasticsearchInstanceTypeLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>instance_type</code> | <code>[InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr](amazon_opensearch/models/enums/instance_type_describe_elasticsearch_instance_type_limits.py)</code> | The instance type for an Elasticsearch cluster for which Elasticsearch Limits are needed. |
| <code>elasticsearch_version</code> | <code>str</code> | Version of Elasticsearch for which Limits are needed. |
| <code>domain_name</code> | <code>str \| None</code> | DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for Elasticsearch Limits for existing domain.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeElasticsearchInstanceTypeLimitsResponse](amazon_opensearch/models/describe_elasticsearch_instance_type_limits_response.py), [DescribeElasticsearchInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_elasticsearch_instance_type_limits_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeElasticsearchInstanceTypeLimitsResponse](amazon_opensearch/models/describe_elasticsearch_instance_type_limits_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeElasticsearchInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_elasticsearch_instance_type_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_inbound_cross_cluster_search_connections(*, body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeInboundCrossClusterSearchConnectionsResponse, DescribeInboundCrossClusterSearchConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the inbound cross-cluster search connections for a destination domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_inbound_cross_cluster_search_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInboundCrossClusterSearchConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInboundCrossClusterSearchConnectionsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_inbound_cross_cluster_search_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInboundCrossClusterSearchConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInboundCrossClusterSearchConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsCcsInboundConnectionSearch201511Request](amazon_opensearch/models/es_ccs_inbound_connection_search201511_request.py) \| [EsCcsInboundConnectionSearch201511RequestDict](amazon_opensearch/models/es_ccs_inbound_connection_search201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeInboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_inbound_cross_cluster_search_connections_response.py), [DescribeInboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_cross_cluster_search_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeInboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_inbound_cross_cluster_search_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeInboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_cross_cluster_search_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPaginationTokenException](amazon_opensearch/models/invalid_pagination_token_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_outbound_cross_cluster_search_connections(*, body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOutboundCrossClusterSearchConnectionsResponse, DescribeOutboundCrossClusterSearchConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the outbound cross-cluster search connections for a source domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_outbound_cross_cluster_search_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOutboundCrossClusterSearchConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOutboundCrossClusterSearchConnectionsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_outbound_cross_cluster_search_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOutboundCrossClusterSearchConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOutboundCrossClusterSearchConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsCcsOutboundConnectionSearch201511Request](amazon_opensearch/models/es_ccs_outbound_connection_search201511_request.py) \| [EsCcsOutboundConnectionSearch201511RequestDict](amazon_opensearch/models/es_ccs_outbound_connection_search201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeOutboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_outbound_cross_cluster_search_connections_response.py), [DescribeOutboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_cross_cluster_search_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOutboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_outbound_cross_cluster_search_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOutboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_cross_cluster_search_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPaginationTokenException](amazon_opensearch/models/invalid_pagination_token_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_elasticsearch_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeReservedElasticsearchInstanceOfferingsResponse, DescribeReservedElasticsearchInstanceOfferingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists available reserved Elasticsearch instance offerings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_reserved_elasticsearch_instance_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedElasticsearchInstanceOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedElasticsearchInstanceOfferingsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_reserved_elasticsearch_instance_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedElasticsearchInstanceOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedElasticsearchInstanceOfferingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offering_id</code> | <code>str \| None</code> | The offering identifier filter value. Use this parameter to show only the available offering that matches the specified reservation identifier.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Set this value to limit the number of results returned. If not specified, defaults to 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeReservedElasticsearchInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instance_offerings_response.py), [DescribeReservedElasticsearchInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instance_offerings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeReservedElasticsearchInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instance_offerings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeReservedElasticsearchInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instance_offerings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_elasticsearch_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeReservedElasticsearchInstancesResponse, DescribeReservedElasticsearchInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about reserved Elasticsearch instances for this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_reserved_elasticsearch_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedElasticsearchInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedElasticsearchInstancesErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_reserved_elasticsearch_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedElasticsearchInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedElasticsearchInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reservation_id</code> | <code>str \| None</code> | The reserved instance identifier filter value. Use this parameter to show only the reservation that matches the specified reserved Elasticsearch instance ID.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Set this value to limit the number of results returned. If not specified, defaults to 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeReservedElasticsearchInstancesResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instances_response.py), [DescribeReservedElasticsearchInstancesErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instances_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeReservedElasticsearchInstancesResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instances_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeReservedElasticsearchInstancesErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_vpc_endpoints(*, body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.describe_vpc_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpointsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.describe_vpc_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsVpcEndpointsDescribe201511Request](amazon_opensearch/models/es_vpc_endpoints_describe201511_request.py) \| [EsVpcEndpointsDescribe201511RequestDict](amazon_opensearch/models/es_vpc_endpoints_describe201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py), [DescribeVpcEndpointsErrorBody](amazon_opensearch/errors/describe_vpc_endpoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeVpcEndpointsErrorBody](amazon_opensearch/errors/describe_vpc_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compatible_elasticsearch_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCompatibleElasticsearchVersionsResponse, GetCompatibleElasticsearchVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a DomainName to get all upgrade compatible Elasticsearch versions for that specific domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.get_compatible_elasticsearch_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompatibleElasticsearchVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompatibleElasticsearchVersionsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.get_compatible_elasticsearch_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompatibleElasticsearchVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompatibleElasticsearchVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetCompatibleElasticsearchVersionsResponse](amazon_opensearch/models/get_compatible_elasticsearch_versions_response.py), [GetCompatibleElasticsearchVersionsErrorBody](amazon_opensearch/errors/get_compatible_elasticsearch_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCompatibleElasticsearchVersionsResponse](amazon_opensearch/models/get_compatible_elasticsearch_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCompatibleElasticsearchVersionsErrorBody](amazon_opensearch/errors/get_compatible_elasticsearch_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_upgrade_history(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUpgradeHistoryResponse, GetUpgradeHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.get_upgrade_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUpgradeHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeHistoryErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.get_upgrade_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUpgradeHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of an existing domain. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial GetUpgradeHistory operation returns a nextToken, you can include the returned nextToken in subsequent GetUpgradeHistory operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetUpgradeHistoryResponse](amazon_opensearch/models/get_upgrade_history_response.py), [GetUpgradeHistoryErrorBody](amazon_opensearch/errors/get_upgrade_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUpgradeHistoryResponse](amazon_opensearch/models/get_upgrade_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUpgradeHistoryErrorBody](amazon_opensearch/errors/get_upgrade_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_upgrade_history1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsGetUpgradeHistoryResponse, GetUpgradeHistory1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the complete history of the last 10 upgrades that were performed on the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.get_upgrade_history1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetUpgradeHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeHistory1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.get_upgrade_history1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetUpgradeHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeHistory1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>max_results</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsGetUpgradeHistoryResponse](amazon_opensearch/models/es_get_upgrade_history_response.py), [GetUpgradeHistory1ErrorBody](amazon_opensearch/errors/get_upgrade_history1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsGetUpgradeHistoryResponse](amazon_opensearch/models/es_get_upgrade_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUpgradeHistory1ErrorBody](amazon_opensearch/errors/get_upgrade_history1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_upgrade_status(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUpgradeStatusResponse, GetUpgradeStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon OpenSearch Service domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.get_upgrade_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUpgradeStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeStatusErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.get_upgrade_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUpgradeStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain of the domain to get upgrade status information for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetUpgradeStatusResponse](amazon_opensearch/models/get_upgrade_status_response.py), [GetUpgradeStatusErrorBody](amazon_opensearch/errors/get_upgrade_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUpgradeStatusResponse](amazon_opensearch/models/get_upgrade_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUpgradeStatusErrorBody](amazon_opensearch/errors/get_upgrade_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_upgrade_status1(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsGetUpgradeStatusResponse, GetUpgradeStatus1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.get_upgrade_status1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetUpgradeStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeStatus1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.get_upgrade_status1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetUpgradeStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUpgradeStatus1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsGetUpgradeStatusResponse](amazon_opensearch/models/es_get_upgrade_status_response.py), [GetUpgradeStatus1ErrorBody](amazon_opensearch/errors/get_upgrade_status1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsGetUpgradeStatusResponse](amazon_opensearch/models/es_get_upgrade_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUpgradeStatus1ErrorBody](amazon_opensearch/errors/get_upgrade_status1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_elasticsearch_instance_types(elasticsearch_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListElasticsearchInstanceTypesResponse, ListElasticsearchInstanceTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all Elasticsearch instance types that are supported for given ElasticsearchVersion

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_elasticsearch_instance_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListElasticsearchInstanceTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListElasticsearchInstanceTypesErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_elasticsearch_instance_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListElasticsearchInstanceTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListElasticsearchInstanceTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>elasticsearch_version</code> | <code>str</code> | Version of Elasticsearch for which list of supported elasticsearch instance types are needed. |
| <code>domain_name</code> | <code>str \| None</code> | DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for list of available Elasticsearch instance types when modifying existing domain.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Set this value to limit the number of results returned. Value provided must be greater than 30 else it wont be honored.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListElasticsearchInstanceTypesResponse](amazon_opensearch/models/list_elasticsearch_instance_types_response.py), [ListElasticsearchInstanceTypesErrorBody](amazon_opensearch/errors/list_elasticsearch_instance_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListElasticsearchInstanceTypesResponse](amazon_opensearch/models/list_elasticsearch_instance_types_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListElasticsearchInstanceTypesErrorBody](amazon_opensearch/errors/list_elasticsearch_instance_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_elasticsearch_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListElasticsearchVersionsResponse, ListElasticsearchVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all supported Elasticsearch versions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_elasticsearch_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListElasticsearchVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListElasticsearchVersionsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_elasticsearch_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListElasticsearchVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListElasticsearchVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Set this value to limit the number of results returned. Value provided must be greater than 10 else it wont be honored.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListElasticsearchVersionsResponse](amazon_opensearch/models/list_elasticsearch_versions_response.py), [ListElasticsearchVersionsErrorBody](amazon_opensearch/errors/list_elasticsearch_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListElasticsearchVersionsResponse](amazon_opensearch/models/list_elasticsearch_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListElasticsearchVersionsErrorBody](amazon_opensearch/errors/list_elasticsearch_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoint_access(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVpcEndpointAccessResponse, ListVpcEndpointAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAccessErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain to retrieve access information for. |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListVpcEndpointAccess operation returns a nextToken, you can include the returned nextToken in subsequent ListVpcEndpointAccess operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListVpcEndpointAccessResponse](amazon_opensearch/models/list_vpc_endpoint_access_response.py), [ListVpcEndpointAccessErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVpcEndpointAccessResponse](amazon_opensearch/models/list_vpc_endpoint_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpointAccessErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoint_access1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListVpcEndpointAccessResponse, ListVpcEndpointAccess1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAccess1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointAccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointAccess1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain to retrieve access information for. |
| <code>next_token</code> | <code>str \| None</code> | Provides an identifier to allow retrieval of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListVpcEndpointAccessResponse](amazon_opensearch/models/es_list_vpc_endpoint_access_response.py), [ListVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListVpcEndpointAccessResponse](amazon_opensearch/models/es_list_vpc_endpoint_access_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoints(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListVpcEndpointsResponse, ListVpcEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_vpc_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_vpc_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | Identifier to allow retrieval of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListVpcEndpointsResponse](amazon_opensearch/models/es_list_vpc_endpoints_response.py), [ListVpcEndpointsErrorBody](amazon_opensearch/errors/list_vpc_endpoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListVpcEndpointsResponse](amazon_opensearch/models/es_list_vpc_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpointsErrorBody](amazon_opensearch/errors/list_vpc_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoints_for_domain(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_vpc_endpoints_for_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointsForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsForDomainErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_vpc_endpoints_for_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointsForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsForDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain to list associated VPC endpoints for. |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListEndpointsForDomain operation returns a nextToken, you can include the returned nextToken in subsequent ListEndpointsForDomain operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListVpcEndpointsForDomainResponse](amazon_opensearch/models/list_vpc_endpoints_for_domain_response.py), [ListVpcEndpointsForDomainErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVpcEndpointsForDomainResponse](amazon_opensearch/models/list_vpc_endpoints_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpointsForDomainErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoints_for_domain1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomain1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.list_vpc_endpoints_for_domain1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointsForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsForDomain1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.list_vpc_endpoints_for_domain1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListVpcEndpointsForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpointsForDomain1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Name of the ElasticSearch domain whose VPC endpoints are to be listed. |
| <code>next_token</code> | <code>str \| None</code> | Provides an identifier to allow retrieval of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListVpcEndpointsForDomainResponse](amazon_opensearch/models/es_list_vpc_endpoints_for_domain_response.py), [ListVpcEndpointsForDomain1ErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListVpcEndpointsForDomainResponse](amazon_opensearch/models/es_list_vpc_endpoints_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpointsForDomain1ErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def purchase_reserved_elasticsearch_instance_offering(*, body: EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PurchaseReservedElasticsearchInstanceOfferingResponse, PurchaseReservedElasticsearchInstanceOfferingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to purchase reserved Elasticsearch instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.purchase_reserved_elasticsearch_instance_offering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PurchaseReservedElasticsearchInstanceOfferingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedElasticsearchInstanceOfferingErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.purchase_reserved_elasticsearch_instance_offering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PurchaseReservedElasticsearchInstanceOfferingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedElasticsearchInstanceOfferingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsPurchaseReservedInstanceOffering201511Request](amazon_opensearch/models/es_purchase_reserved_instance_offering201511_request.py) \| [EsPurchaseReservedInstanceOffering201511RequestDict](amazon_opensearch/models/es_purchase_reserved_instance_offering201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[PurchaseReservedElasticsearchInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_elasticsearch_instance_offering_response.py), [PurchaseReservedElasticsearchInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_elasticsearch_instance_offering_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PurchaseReservedElasticsearchInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_elasticsearch_instance_offering_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PurchaseReservedElasticsearchInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_elasticsearch_instance_offering_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination domain owner to reject an inbound cross-cluster search connection request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.reject_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.reject_inbound_cross_cluster_search_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundCrossClusterSearchConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the inbound connection that you want to reject. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py), [RejectInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainRevokeVpcEndpointAccess202111Request | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.revoke_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeVpcEndpointAccessErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.revoke_vpc_endpoint_access("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeVpcEndpointAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain. |
| <code>body</code> | <code>[OpensearchDomainRevokeVpcEndpointAccess202111Request](amazon_opensearch/models/opensearch_domain_revoke_vpc_endpoint_access202111_request.py) \| [OpensearchDomainRevokeVpcEndpointAccess202111RequestDict](amazon_opensearch/models/opensearch_domain_revoke_vpc_endpoint_access202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [RevokeVpcEndpointAccessErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RevokeVpcEndpointAccessErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_vpc_endpoint_access1(domain_name: str, *, body: EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccess1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.revoke_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeVpcEndpointAccess1ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.revoke_vpc_endpoint_access1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeVpcEndpointAccess1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the OpenSearch Service domain. |
| <code>body</code> | <code>[EsDomainRevokeVpcEndpointAccess201511Request](amazon_opensearch/models/es_domain_revoke_vpc_endpoint_access201511_request.py) \| [EsDomainRevokeVpcEndpointAccess201511RequestDict](amazon_opensearch/models/es_domain_revoke_vpc_endpoint_access201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [RevokeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RevokeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartElasticsearchServiceSoftwareUpdateResponse, StartElasticsearchServiceSoftwareUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules a service software update for an Amazon ES domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.start_elasticsearch_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartElasticsearchServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartElasticsearchServiceSoftwareUpdateErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.start_elasticsearch_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartElasticsearchServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartElasticsearchServiceSoftwareUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsServiceSoftwareUpdateStart201511Request](amazon_opensearch/models/es_service_software_update_start201511_request.py) \| [EsServiceSoftwareUpdateStart201511RequestDict](amazon_opensearch/models/es_service_software_update_start201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StartElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/start_elasticsearch_service_software_update_response.py), [StartElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_elasticsearch_service_software_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/start_elasticsearch_service_software_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_elasticsearch_service_software_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_elasticsearch_domain_config2(domain_name: str, *, body: EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfig2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance type and the number of instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.update_elasticsearch_domain_config2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateElasticsearchDomainConfig2ErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.update_elasticsearch_domain_config2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateElasticsearchDomainConfigResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateElasticsearchDomainConfig2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the Elasticsearch domain that you are updating. |
| <code>body</code> | <code>[EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi](amazon_opensearch/models/es_domain_config201511_request_amazon_open_search_service_es_api.py) \| [EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict](amazon_opensearch/models/es_domain_config201511_request_amazon_open_search_service_es_api.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py), [UpdateElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpc_endpoint(*, body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.update_vpc_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcEndpointErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.update_vpc_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsVpcEndpointsUpdate201511Request](amazon_opensearch/models/es_vpc_endpoints_update201511_request.py) \| [EsVpcEndpointsUpdate201511RequestDict](amazon_opensearch/models/es_vpc_endpoints_update201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py), [UpdateVpcEndpointErrorBody](amazon_opensearch/errors/update_vpc_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVpcEndpointErrorBody](amazon_opensearch/errors/update_vpc_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upgrade_elasticsearch_domain(*, body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpgradeElasticsearchDomainResponse, UpgradeElasticsearchDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible Elasticsearch version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.es.with_raw_response.upgrade_elasticsearch_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpgradeElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeElasticsearchDomainErrorBody
```

**Async**

```python
result = await async_client.es.with_raw_response.upgrade_elasticsearch_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpgradeElasticsearchDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeElasticsearchDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EsUpgradeDomain201511Request](amazon_opensearch/models/es_upgrade_domain201511_request.py) \| [EsUpgradeDomain201511RequestDict](amazon_opensearch/models/es_upgrade_domain201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpgradeElasticsearchDomainResponse](amazon_opensearch/models/upgrade_elasticsearch_domain_response.py), [UpgradeElasticsearchDomainErrorBody](amazon_opensearch/errors/upgrade_elasticsearch_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpgradeElasticsearchDomainResponse](amazon_opensearch/models/upgrade_elasticsearch_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpgradeElasticsearchDomainErrorBody](amazon_opensearch/errors/upgrade_elasticsearch_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Index

> Source: [Index](amazon_opensearch/apis/index.py)

<details>
<summary><code>def create_index(domain_name: str, *, body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIndexResponse, CreateIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the index during indexing. For more information, see Automatic semantic enrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.create_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.create_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainIndex202111Request](amazon_opensearch/models/opensearch_domain_index202111_request.py) \| [OpensearchDomainIndex202111RequestDict](amazon_opensearch/models/opensearch_domain_index202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateIndexResponse](amazon_opensearch/models/create_index_response.py), [CreateIndexErrorBody](amazon_opensearch/errors/create_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIndexResponse](amazon_opensearch/models/create_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIndexErrorBody](amazon_opensearch/errors/create_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_opensearch/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIndexAmazonOpenSearchServiceIndexApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic enrichment in the OpenSearch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.create_index_amazon_open_search_service_index_api(
    XAmzTargetAmazonOpenSearchServiceIndexApi.OPEN_SEARCH_SERVERLESS_CREATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.create_index_amazon_open_search_service_index_api(
    XAmzTargetAmazonOpenSearchServiceIndexApi.OPEN_SEARCH_SERVERLESS_CREATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceIndexApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_index_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/create_index_amazon_open_search_service_index_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/create_index_amazon_open_search_service_index_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteIndexResponse, DeleteIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.delete_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.delete_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>index_name</code> | <code>str</code> | The name of the index to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteIndexResponse](amazon_opensearch/models/delete_index_response.py), [DeleteIndexErrorBody](amazon_opensearch/errors/delete_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteIndexResponse](amazon_opensearch/models/delete_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIndexErrorBody](amazon_opensearch/errors/delete_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_opensearch/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic enrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.delete_index_amazon_open_search_service_index_api(
    XAmzTargetDeleteIndex.OPEN_SEARCH_SERVERLESS_DELETE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.delete_index_amazon_open_search_service_index_api(
    XAmzTargetDeleteIndex.OPEN_SEARCH_SERVERLESS_DELETE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIndexOrStr](amazon_opensearch/models/enums/x_amz_target_delete_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/delete_index_amazon_open_search_service_index_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/delete_index_amazon_open_search_service_index_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIndexResponse, GetIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration. Use this operation to view the current index structure and semantic search settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.get_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.get_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>index_name</code> | <code>str</code> | The name of the index to retrieve information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetIndexResponse](amazon_opensearch/models/get_index_response.py), [GetIndexErrorBody](amazon_opensearch/errors/get_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIndexResponse](amazon_opensearch/models/get_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIndexErrorBody](amazon_opensearch/errors/get_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_opensearch/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIndexAmazonOpenSearchServiceIndexApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition. The index might be configured to conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic enrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.get_index_amazon_open_search_service_index_api(
    XAmzTargetGetIndex.OPEN_SEARCH_SERVERLESS_GET_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.get_index_amazon_open_search_service_index_api(
    XAmzTargetGetIndex.OPEN_SEARCH_SERVERLESS_GET_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexAmazonOpenSearchServiceIndexApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIndexOrStr](amazon_opensearch/models/enums/x_amz_target_get_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/get_index_amazon_open_search_service_index_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/get_index_amazon_open_search_service_index_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_index(domain_name: str, index_name: str, *, body: OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIndexResponse, UpdateIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment configuration will apply to newly ingested documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.update_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.update_index("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>index_name</code> | <code>str</code> | The name of the index to update. |
| <code>body</code> | <code>[OpensearchDomainIndex202111RequestUpdateIndex](amazon_opensearch/models/opensearch_domain_index202111_request_update_index.py) \| [OpensearchDomainIndex202111RequestUpdateIndexDict](amazon_opensearch/models/opensearch_domain_index202111_request_update_index.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateIndexResponse](amazon_opensearch/models/update_index_response.py), [UpdateIndexErrorBody](amazon_opensearch/errors/update_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIndexResponse](amazon_opensearch/models/update_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIndexErrorBody](amazon_opensearch/errors/update_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_opensearch/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the index schema, including adding new fields or changing field mappings. You can also enable automatic semantic enrichment ingestion and search. For more information, see About automatic semantic enrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index.with_raw_response.update_index_amazon_open_search_service_index_api(
    XAmzTargetUpdateIndex.OPEN_SEARCH_SERVERLESS_UPDATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
result = await async_client.index.with_raw_response.update_index_amazon_open_search_service_index_api(
    XAmzTargetUpdateIndex.OPEN_SEARCH_SERVERLESS_UPDATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateIndexOrStr](amazon_opensearch/models/enums/x_amz_target_update_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/update_index_amazon_open_search_service_index_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/update_index_amazon_open_search_service_index_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IngestionJob

> Source: [IngestionJob](amazon_opensearch/apis/ingestion_job.py)

<details>
<summary><code>def cancel_ingestion_job(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelIngestionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in the index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_job.with_raw_response.cancel_ingestion_job(
    XAmzTargetAmazonOpenSearchServiceIngestionJobApi.OPEN_SEARCH_SERVERLESS_CANCEL_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelIngestionJobErrorBody
```

**Async**

```python
result = await async_client.ingestion_job.with_raw_response.cancel_ingestion_job(
    XAmzTargetAmazonOpenSearchServiceIngestionJobApi.OPEN_SEARCH_SERVERLESS_CANCEL_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelIngestionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_ingestion_job_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CancelIngestionJobErrorBody](amazon_opensearch/errors/cancel_ingestion_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelIngestionJobErrorBody](amazon_opensearch/errors/cancel_ingestion_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_ingestion_job(x_amz_target: XAmzTargetCreateIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIngestionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it finds, and then completes. To continuously ingest new data as it arrives, use CreateIngestionStream instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_job.with_raw_response.create_ingestion_job(
    XAmzTargetCreateIngestionJob.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestionJobErrorBody
```

**Async**

```python
result = await async_client.ingestion_job.with_raw_response.create_ingestion_job(
    XAmzTargetCreateIngestionJob.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateIngestionJobOrStr](amazon_opensearch/models/enums/x_amz_target_create_ingestion_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateIngestionJobErrorBody](amazon_opensearch/errors/create_ingestion_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIngestionJobErrorBody](amazon_opensearch/errors/create_ingestion_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ingestion_job(x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIngestionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an ingestion job, including its configuration, status, and processing state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_job.with_raw_response.get_ingestion_job(
    XAmzTargetGetIngestionJob.OPEN_SEARCH_SERVERLESS_GET_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestionJobErrorBody
```

**Async**

```python
result = await async_client.ingestion_job.with_raw_response.get_ingestion_job(
    XAmzTargetGetIngestionJob.OPEN_SEARCH_SERVERLESS_GET_INGESTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIngestionJobOrStr](amazon_opensearch/models/enums/x_amz_target_get_ingestion_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetIngestionJobErrorBody](amazon_opensearch/errors/get_ingestion_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIngestionJobErrorBody](amazon_opensearch/errors/get_ingestion_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ingestion_jobs(x_amz_target: XAmzTargetListIngestionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIngestionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ingestion jobs in a collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_job.with_raw_response.list_ingestion_jobs(
    XAmzTargetListIngestionJobs.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestionJobsErrorBody
```

**Async**

```python
result = await async_client.ingestion_job.with_raw_response.list_ingestion_jobs(
    XAmzTargetListIngestionJobs.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIngestionJobsOrStr](amazon_opensearch/models/enums/x_amz_target_list_ingestion_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListIngestionJobsErrorBody](amazon_opensearch/errors/list_ingestion_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIngestionJobsErrorBody](amazon_opensearch/errors/list_ingestion_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IngestionStream

> Source: [IngestionStream](amazon_opensearch/apis/ingestion_stream.py)

<details>
<summary><code>def create_ingestion_stream(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIngestionStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete it. To perform a one-time bulk ingestion instead, use CreateIngestionJob.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_stream.with_raw_response.create_ingestion_stream(
    XAmzTargetAmazonOpenSearchServiceIngestionStreamApi.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestionStreamErrorBody
```

**Async**

```python
result = await async_client.ingestion_stream.with_raw_response.create_ingestion_stream(
    XAmzTargetAmazonOpenSearchServiceIngestionStreamApi.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestionStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_ingestion_stream_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateIngestionStreamErrorBody](amazon_opensearch/errors/create_ingestion_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIngestionStreamErrorBody](amazon_opensearch/errors/create_ingestion_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ingestion_stream(x_amz_target: XAmzTargetDeleteIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIngestionStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_stream.with_raw_response.delete_ingestion_stream(
    XAmzTargetDeleteIngestionStream.OPEN_SEARCH_SERVERLESS_DELETE_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIngestionStreamErrorBody
```

**Async**

```python
result = await async_client.ingestion_stream.with_raw_response.delete_ingestion_stream(
    XAmzTargetDeleteIngestionStream.OPEN_SEARCH_SERVERLESS_DELETE_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIngestionStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIngestionStreamOrStr](amazon_opensearch/models/enums/x_amz_target_delete_ingestion_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteIngestionStreamErrorBody](amazon_opensearch/errors/delete_ingestion_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIngestionStreamErrorBody](amazon_opensearch/errors/delete_ingestion_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ingestion_stream(x_amz_target: XAmzTargetGetIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIngestionStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an ingestion stream, including its configuration, status, and processing state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_stream.with_raw_response.get_ingestion_stream(
    XAmzTargetGetIngestionStream.OPEN_SEARCH_SERVERLESS_GET_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestionStreamErrorBody
```

**Async**

```python
result = await async_client.ingestion_stream.with_raw_response.get_ingestion_stream(
    XAmzTargetGetIngestionStream.OPEN_SEARCH_SERVERLESS_GET_INGESTION_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestionStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIngestionStreamOrStr](amazon_opensearch/models/enums/x_amz_target_get_ingestion_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetIngestionStreamErrorBody](amazon_opensearch/errors/get_ingestion_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIngestionStreamErrorBody](amazon_opensearch/errors/get_ingestion_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ingestion_streams(x_amz_target: XAmzTargetListIngestionStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIngestionStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ingestion streams in a collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ingestion_stream.with_raw_response.list_ingestion_streams(
    XAmzTargetListIngestionStreams.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestionStreamsErrorBody
```

**Async**

```python
result = await async_client.ingestion_stream.with_raw_response.list_ingestion_streams(
    XAmzTargetListIngestionStreams.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestionStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIngestionStreamsOrStr](amazon_opensearch/models/enums/x_amz_target_list_ingestion_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListIngestionStreamsErrorBody](amazon_opensearch/errors/list_ingestion_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIngestionStreamsErrorBody](amazon_opensearch/errors/list_ingestion_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LifecyclePolicy

> Source: [LifecyclePolicy](amazon_opensearch/apis/lifecycle_policy.py)

<details>
<summary><code>def batch_get_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.batch_get_lifecycle_policy(
    XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.batch_get_lifecycle_policy(
    XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_lifecycle_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [BatchGetLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_lifecycle_policy(x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see Creating data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.create_lifecycle_policy(
    XAmzTargetCreateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_CREATE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.create_lifecycle_policy(
    XAmzTargetCreateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_CREATE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLifecyclePolicyOrStr](amazon_opensearch/models/enums/x_amz_target_create_lifecycle_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateLifecyclePolicyErrorBody](amazon_opensearch/errors/create_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLifecyclePolicyErrorBody](amazon_opensearch/errors/create_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_lifecycle_policy(x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch Serverless lifecycle policy. For more information, see Deleting data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.delete_lifecycle_policy(
    XAmzTargetDeleteLifecyclePolicy.OPEN_SEARCH_SERVERLESS_DELETE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.delete_lifecycle_policy(
    XAmzTargetDeleteLifecyclePolicy.OPEN_SEARCH_SERVERLESS_DELETE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLifecyclePolicyOrStr](amazon_opensearch/models/enums/x_amz_target_delete_lifecycle_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteLifecyclePolicyErrorBody](amazon_opensearch/errors/delete_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLifecyclePolicyErrorBody](amazon_opensearch/errors/delete_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lifecycle_policies(x_amz_target: XAmzTargetListLifecyclePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLifecyclePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.list_lifecycle_policies(
    XAmzTargetListLifecyclePolicies.OPEN_SEARCH_SERVERLESS_LIST_LIFECYCLE_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecyclePoliciesErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.list_lifecycle_policies(
    XAmzTargetListLifecyclePolicies.OPEN_SEARCH_SERVERLESS_LIST_LIFECYCLE_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecyclePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLifecyclePoliciesOrStr](amazon_opensearch/models/enums/x_amz_target_list_lifecycle_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListLifecyclePoliciesErrorBody](amazon_opensearch/errors/list_lifecycle_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLifecyclePoliciesErrorBody](amazon_opensearch/errors/list_lifecycle_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_lifecycle_policy(x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an OpenSearch Serverless access policy. For more information, see Updating data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.update_lifecycle_policy(
    XAmzTargetUpdateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_UPDATE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.update_lifecycle_policy(
    XAmzTargetUpdateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_UPDATE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLifecyclePolicyOrStr](amazon_opensearch/models/enums/x_amz_target_update_lifecycle_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateLifecyclePolicyErrorBody](amazon_opensearch/errors/update_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLifecyclePolicyErrorBody](amazon_opensearch/errors/update_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OpenSearch

> Source: [OpenSearch](amazon_opensearch/apis/open_search.py)

<details>
<summary><code>def add_direct_query_data_source(*, body: OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddDirectQueryDataSourceResponse, AddDirectQueryDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.add_direct_query_data_source()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddDirectQueryDataSourceErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.add_direct_query_data_source()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddDirectQueryDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchDirectQueryDataSource202111Request](amazon_opensearch/models/opensearch_direct_query_data_source202111_request.py) \| [OpensearchDirectQueryDataSource202111RequestDict](amazon_opensearch/models/opensearch_direct_query_data_source202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AddDirectQueryDataSourceResponse](amazon_opensearch/models/add_direct_query_data_source_response.py), [AddDirectQueryDataSourceErrorBody](amazon_opensearch/errors/add_direct_query_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddDirectQueryDataSourceResponse](amazon_opensearch/models/add_direct_query_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddDirectQueryDataSourceErrorBody](amazon_opensearch/errors/add_direct_query_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_service_software_update(*, body: OpensearchServiceSoftwareUpdateCancel202111Request | OpensearchServiceSoftwareUpdateCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelServiceSoftwareUpdateResponse, CancelServiceSoftwareUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform this operation before the AutomatedUpdateDate and when the domain's UpdateStatus is PENDING_UPDATE. For more information, see Service software updates in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.cancel_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelServiceSoftwareUpdateErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.cancel_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelServiceSoftwareUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchServiceSoftwareUpdateCancel202111Request](amazon_opensearch/models/opensearch_service_software_update_cancel202111_request.py) \| [OpensearchServiceSoftwareUpdateCancel202111RequestDict](amazon_opensearch/models/opensearch_service_software_update_cancel202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CancelServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_service_software_update_response.py), [CancelServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_service_software_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_service_software_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_service_software_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def compare_domain_configuration(*, body: OpensearchCompareDomainConfiguration202111Request | OpensearchCompareDomainConfiguration202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CompareDomainConfigurationResponse, CompareDomainConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compares the metadata of two domains and reports where they differ. Use this operation to check that a secondary domain is configured consistently with its primary before you rely on it, because replication copies index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles. You choose which categories to compare. The response reports, for each category, how many items match, how many exist on only one domain, and which fields diverge.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.compare_domain_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompareDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareDomainConfigurationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.compare_domain_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompareDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompareDomainConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchCompareDomainConfiguration202111Request](amazon_opensearch/models/opensearch_compare_domain_configuration202111_request.py) \| [OpensearchCompareDomainConfiguration202111RequestDict](amazon_opensearch/models/opensearch_compare_domain_configuration202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CompareDomainConfigurationResponse](amazon_opensearch/models/compare_domain_configuration_response.py), [CompareDomainConfigurationErrorBody](amazon_opensearch/errors/compare_domain_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CompareDomainConfigurationResponse](amazon_opensearch/models/compare_domain_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CompareDomainConfigurationErrorBody](amazon_opensearch/errors/compare_domain_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_application(*, body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an OpenSearch UI application. For more information, see Using the OpenSearch user interface in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchApplication202111Request](amazon_opensearch/models/opensearch_application202111_request.py) \| [OpensearchApplication202111RequestDict](amazon_opensearch/models/opensearch_application202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateApplicationResponse](amazon_opensearch/models/create_application_response.py), [CreateApplicationErrorBody](amazon_opensearch/errors/create_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateApplicationResponse](amazon_opensearch/models/create_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApplicationErrorBody](amazon_opensearch/errors/create_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_domain(*, body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainResponse, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon OpenSearch Service domain. For more information, see Creating and managing Amazon OpenSearch Service domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.create_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.create_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchDomain202111Request](amazon_opensearch/models/opensearch_domain202111_request.py) \| [OpensearchDomain202111RequestDict](amazon_opensearch/models/opensearch_domain202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateDomainResponse](amazon_opensearch/models/create_domain_response.py), [CreateDomainErrorBody](amazon_opensearch/errors/create_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainResponse](amazon_opensearch/models/create_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](amazon_opensearch/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_outbound_connection(*, body: OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateOutboundConnectionResponse, CreateOutboundConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.create_outbound_connection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOutboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOutboundConnectionErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.create_outbound_connection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOutboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOutboundConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchCcOutboundConnection202111Request](amazon_opensearch/models/opensearch_cc_outbound_connection202111_request.py) \| [OpensearchCcOutboundConnection202111RequestDict](amazon_opensearch/models/opensearch_cc_outbound_connection202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateOutboundConnectionResponse](amazon_opensearch/models/create_outbound_connection_response.py), [CreateOutboundConnectionErrorBody](amazon_opensearch/errors/create_outbound_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateOutboundConnectionResponse](amazon_opensearch/models/create_outbound_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateOutboundConnectionErrorBody](amazon_opensearch/errors/create_outbound_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpc_endpoint2(*, body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon OpenSearch Service-managed VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.create_vpc_endpoint2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.create_vpc_endpoint2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchVpcEndpoints202111Request](amazon_opensearch/models/opensearch_vpc_endpoints202111_request.py) \| [OpensearchVpcEndpoints202111RequestDict](amazon_opensearch/models/opensearch_vpc_endpoints202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py), [CreateVpcEndpoint2ErrorBody](amazon_opensearch/errors/create_vpc_endpoint2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVpcEndpoint2ErrorBody](amazon_opensearch/errors/create_vpc_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified OpenSearch application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier of the OpenSearch application to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteApplicationErrorBody](amazon_opensearch/errors/delete_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApplicationErrorBody](amazon_opensearch/errors/delete_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDirectQueryDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously configured direct query data source from Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectQueryDataSourceErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectQueryDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_source_name</code> | <code>str</code> | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [DeleteDirectQueryDataSourceErrorBody](amazon_opensearch/errors/delete_direct_query_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDirectQueryDataSourceErrorBody](amazon_opensearch/errors/delete_direct_query_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainResponse, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain you want to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteDomainResponse](amazon_opensearch/models/delete_domain_response.py), [DeleteDomainErrorBody](amazon_opensearch/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainResponse](amazon_opensearch/models/delete_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](amazon_opensearch/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInboundConnectionResponse, DeleteInboundConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInboundConnectionErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInboundConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | The ID of the inbound connection to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteInboundConnectionResponse](amazon_opensearch/models/delete_inbound_connection_response.py), [DeleteInboundConnectionErrorBody](amazon_opensearch/errors/delete_inbound_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInboundConnectionResponse](amazon_opensearch/models/delete_inbound_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInboundConnectionErrorBody](amazon_opensearch/errors/delete_inbound_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_outbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteOutboundConnectionResponse, DeleteOutboundConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_outbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteOutboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutboundConnectionErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_outbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteOutboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutboundConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | The ID of the outbound connection you want to permanently delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteOutboundConnectionResponse](amazon_opensearch/models/delete_outbound_connection_response.py), [DeleteOutboundConnectionErrorBody](amazon_opensearch/errors/delete_outbound_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteOutboundConnectionResponse](amazon_opensearch/models/delete_outbound_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteOutboundConnectionErrorBody](amazon_opensearch/errors/delete_outbound_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_endpoint2(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.delete_vpc_endpoint2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.delete_vpc_endpoint2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_endpoint_id</code> | <code>str</code> | The unique identifier of the endpoint. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py), [DeleteVpcEndpoint2ErrorBody](amazon_opensearch/errors/delete_vpc_endpoint2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVpcEndpoint2ErrorBody](amazon_opensearch/errors/delete_vpc_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainResponse, DescribeDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain ID, domain service endpoint, and domain ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain that you want information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainResponse](amazon_opensearch/models/describe_domain_response.py), [DescribeDomainErrorBody](amazon_opensearch/errors/describe_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainResponse](amazon_opensearch/models/describe_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainErrorBody](amazon_opensearch/errors/describe_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domains(*, body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainsResponse, DescribeDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns domain configuration information about the specified Amazon OpenSearch Service domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchDomainInfo202111Request](amazon_opensearch/models/opensearch_domain_info202111_request.py) \| [OpensearchDomainInfo202111RequestDict](amazon_opensearch/models/opensearch_domain_info202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainsResponse](amazon_opensearch/models/describe_domains_response.py), [DescribeDomainsErrorBody](amazon_opensearch/errors/describe_domains_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainsResponse](amazon_opensearch/models/describe_domains_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainsErrorBody](amazon_opensearch/errors/describe_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_inbound_connections(*, body: OpensearchCcInboundConnectionSearch202111Request | OpensearchCcInboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeInboundConnectionsResponse, DescribeInboundConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_inbound_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInboundConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInboundConnectionsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_inbound_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInboundConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInboundConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchCcInboundConnectionSearch202111Request](amazon_opensearch/models/opensearch_cc_inbound_connection_search202111_request.py) \| [OpensearchCcInboundConnectionSearch202111RequestDict](amazon_opensearch/models/opensearch_cc_inbound_connection_search202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeInboundConnectionsResponse](amazon_opensearch/models/describe_inbound_connections_response.py), [DescribeInboundConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeInboundConnectionsResponse](amazon_opensearch/models/describe_inbound_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeInboundConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPaginationTokenException](amazon_opensearch/models/invalid_pagination_token_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_insight_details(*, body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeInsightDetailsResponse, DescribeInsightDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields associated with the specified insight, such as text descriptions and metric data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_insight_details()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInsightDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInsightDetailsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_insight_details()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInsightDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInsightDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchInsightDetails202111Request](amazon_opensearch/models/opensearch_insight_details202111_request.py) \| [OpensearchInsightDetails202111RequestDict](amazon_opensearch/models/opensearch_insight_details202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeInsightDetailsResponse](amazon_opensearch/models/describe_insight_details_response.py), [DescribeInsightDetailsErrorBody](amazon_opensearch/errors/describe_insight_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeInsightDetailsResponse](amazon_opensearch/models/describe_insight_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeInsightDetailsErrorBody](amazon_opensearch/errors/describe_insight_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance_type_limits(instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr, engine_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeInstanceTypeLimitsResponse, DescribeInstanceTypeLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version and instance type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_instance_type_limits(
    InstanceTypeDescribeInstanceTypeLimits.M3_MEDIUM_SEARCH, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInstanceTypeLimitsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceTypeLimitsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_instance_type_limits(
    InstanceTypeDescribeInstanceTypeLimits.M3_MEDIUM_SEARCH, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeInstanceTypeLimitsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceTypeLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>instance_type</code> | <code>[InstanceTypeDescribeInstanceTypeLimitsOrStr](amazon_opensearch/models/enums/instance_type_describe_instance_type_limits.py)</code> | The OpenSearch Service instance type for which you need limit information. |
| <code>engine_version</code> | <code>str</code> | Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch. |
| <code>domain_name</code> | <code>str \| None</code> | The name of the domain. Only specify if you need the limits for an existing domain.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeInstanceTypeLimitsResponse](amazon_opensearch/models/describe_instance_type_limits_response.py), [DescribeInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_instance_type_limits_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeInstanceTypeLimitsResponse](amazon_opensearch/models/describe_instance_type_limits_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_instance_type_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_outbound_connections(*, body: OpensearchCcOutboundConnectionSearch202111Request | OpensearchCcOutboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOutboundConnectionsResponse, DescribeOutboundConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_outbound_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOutboundConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOutboundConnectionsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_outbound_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOutboundConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOutboundConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchCcOutboundConnectionSearch202111Request](amazon_opensearch/models/opensearch_cc_outbound_connection_search202111_request.py) \| [OpensearchCcOutboundConnectionSearch202111RequestDict](amazon_opensearch/models/opensearch_cc_outbound_connection_search202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeOutboundConnectionsResponse](amazon_opensearch/models/describe_outbound_connections_response.py), [DescribeOutboundConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOutboundConnectionsResponse](amazon_opensearch/models/describe_outbound_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOutboundConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPaginationTokenException](amazon_opensearch/models/invalid_pagination_token_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeReservedInstanceOfferingsResponse, DescribeReservedInstanceOfferingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more information, see Reserved Instances in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_reserved_instance_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedInstanceOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedInstanceOfferingsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_reserved_instance_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedInstanceOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedInstanceOfferingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>offering_id</code> | <code>str \| None</code> | The Reserved Instance identifier filter value. Use this parameter to show only the available instance types that match the specified reservation identifier.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial DescribeReservedInstanceOfferings operation returns a nextToken, you can include the returned nextToken in subsequent DescribeReservedInstanceOfferings operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeReservedInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_instance_offerings_response.py), [DescribeReservedInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_instance_offerings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeReservedInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_instance_offerings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeReservedInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_instance_offerings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_reserved_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeReservedInstancesResponse, DescribeReservedInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more information, see Reserved Instances in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_reserved_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedInstancesErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_reserved_instances()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReservedInstancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReservedInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reservation_id</code> | <code>str \| None</code> | The reserved instance identifier filter value. Use this parameter to show only the reservation that matches the specified reserved OpenSearch instance ID.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial DescribeReservedInstances operation returns a nextToken, you can include the returned nextToken in subsequent DescribeReservedInstances operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeReservedInstancesResponse](amazon_opensearch/models/describe_reserved_instances_response.py), [DescribeReservedInstancesErrorBody](amazon_opensearch/errors/describe_reserved_instances_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeReservedInstancesResponse](amazon_opensearch/models/describe_reserved_instances_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeReservedInstancesErrorBody](amazon_opensearch/errors/describe_reserved_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_vpc_endpoints2(*, body: OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpoints2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.describe_vpc_endpoints2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpoints2ErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.describe_vpc_endpoints2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcEndpoints2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchVpcEndpointsDescribe202111Request](amazon_opensearch/models/opensearch_vpc_endpoints_describe202111_request.py) \| [OpensearchVpcEndpointsDescribe202111RequestDict](amazon_opensearch/models/opensearch_vpc_endpoints_describe202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py), [DescribeVpcEndpoints2ErrorBody](amazon_opensearch/errors/describe_vpc_endpoints2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeVpcEndpoints2ErrorBody](amazon_opensearch/errors/describe_vpc_endpoints2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration and status of an existing OpenSearch application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier of the OpenSearch application to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetApplicationResponse](amazon_opensearch/models/get_application_response.py), [GetApplicationErrorBody](amazon_opensearch/errors/get_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApplicationResponse](amazon_opensearch/models/get_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApplicationErrorBody](amazon_opensearch/errors/get_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compatible_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCompatibleVersionsResponse, GetCompatibleVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.get_compatible_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompatibleVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompatibleVersionsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.get_compatible_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompatibleVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompatibleVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str \| None</code> | The name of an existing domain. Provide this parameter to limit the results to a single domain.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetCompatibleVersionsResponse](amazon_opensearch/models/get_compatible_versions_response.py), [GetCompatibleVersionsErrorBody](amazon_opensearch/errors/get_compatible_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCompatibleVersionsResponse](amazon_opensearch/models/get_compatible_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCompatibleVersionsErrorBody](amazon_opensearch/errors/get_compatible_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_default_application_setting(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDefaultApplicationSettingResponse, GetDefaultApplicationSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the ARN of the current default application. If the default application isn't set, the operation returns a resource not found error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.get_default_application_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDefaultApplicationSettingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDefaultApplicationSettingErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.get_default_application_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDefaultApplicationSettingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDefaultApplicationSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetDefaultApplicationSettingResponse](amazon_opensearch/models/get_default_application_setting_response.py), [GetDefaultApplicationSettingErrorBody](amazon_opensearch/errors/get_default_application_setting_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDefaultApplicationSettingResponse](amazon_opensearch/models/get_default_application_setting_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDefaultApplicationSettingErrorBody](amazon_opensearch/errors/get_default_application_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDirectQueryDataSourceResponse, GetDirectQueryDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.get_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectQueryDataSourceErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.get_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectQueryDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_source_name</code> | <code>str</code> | A unique, user-defined label that identifies the data source within your OpenSearch Service environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetDirectQueryDataSourceResponse](amazon_opensearch/models/get_direct_query_data_source_response.py), [GetDirectQueryDataSourceErrorBody](amazon_opensearch/errors/get_direct_query_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDirectQueryDataSourceResponse](amazon_opensearch/models/get_direct_query_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDirectQueryDataSourceErrorBody](amazon_opensearch/errors/get_direct_query_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_migration(migration_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMigrationResponse, GetMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current status and progress of a migration job, including the number of exported and imported objects and error details if the migration failed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.get_migration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMigrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMigrationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.get_migration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMigrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>migration_id</code> | <code>str</code> | The unique identifier of the migration job to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetMigrationResponse](amazon_opensearch/models/get_migration_response.py), [GetMigrationErrorBody](amazon_opensearch/errors/get_migration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMigrationResponse](amazon_opensearch/models/get_migration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMigrationErrorBody](amazon_opensearch/errors/get_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def insight_feedback(*, body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InsightFeedbackResponse, InsightFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a thumbs up or thumbs down rating and optional text feedback for a specific insight.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.insight_feedback()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsightFeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InsightFeedbackErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.insight_feedback()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsightFeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InsightFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchInsightFeedback202111Request](amazon_opensearch/models/opensearch_insight_feedback202111_request.py) \| [OpensearchInsightFeedback202111RequestDict](amazon_opensearch/models/opensearch_insight_feedback202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[InsightFeedbackResponse](amazon_opensearch/models/insight_feedback_response.py), [InsightFeedbackErrorBody](amazon_opensearch/errors/insight_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InsightFeedbackResponse](amazon_opensearch/models/insight_feedback_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[InsightFeedbackErrorBody](amazon_opensearch/errors/insight_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(*, next_token: str | None = None, statuses: list[StatusListApplicationsOrStr] | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all OpenSearch applications under your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>statuses</code> | <code>list&#91;[StatusListApplicationsOrStr](amazon_opensearch/models/enums/status_list_applications.py)&#93; \| None</code> | Filters the list of OpenSearch applications by status. Possible values: CREATING, UPDATING, DELETING, FAILED, ACTIVE, and DELETED.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListApplicationsResponse](amazon_opensearch/models/list_applications_response.py), [ListApplicationsErrorBody](amazon_opensearch/errors/list_applications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListApplicationsResponse](amazon_opensearch/models/list_applications_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListApplicationsErrorBody](amazon_opensearch/errors/list_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_direct_query_data_sources(*, nexttoken: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDirectQueryDataSourcesResponse, ListDirectQueryDataSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_direct_query_data_sources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDirectQueryDataSourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDirectQueryDataSourcesErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_direct_query_data_sources()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDirectQueryDataSourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDirectQueryDataSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>nexttoken</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDirectQueryDataSourcesResponse](amazon_opensearch/models/list_direct_query_data_sources_response.py), [ListDirectQueryDataSourcesErrorBody](amazon_opensearch/errors/list_direct_query_data_sources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDirectQueryDataSourcesResponse](amazon_opensearch/models/list_direct_query_data_sources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDirectQueryDataSourcesErrorBody](amazon_opensearch/errors/list_direct_query_data_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_insights(*, body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInsightsResponse, ListInsightsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated list of insights based on the specified entity, filters, time range, and sort order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_insights()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInsightsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_insights()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInsightsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchInsights202111Request](amazon_opensearch/models/opensearch_insights202111_request.py) \| [OpensearchInsights202111RequestDict](amazon_opensearch/models/opensearch_insights202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListInsightsResponse](amazon_opensearch/models/list_insights_response.py), [ListInsightsErrorBody](amazon_opensearch/errors/list_insights_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInsightsResponse](amazon_opensearch/models/list_insights_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInsightsErrorBody](amazon_opensearch/errors/list_insights_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_type_details(engine_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, retrieve_azs: bool | None = None, instance_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInstanceTypeDetailsResponse, ListInstanceTypeDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_instance_type_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstanceTypeDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceTypeDetailsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_instance_type_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstanceTypeDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceTypeDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>engine_version</code> | <code>str</code> | The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch. |
| <code>domain_name</code> | <code>str \| None</code> | The name of the domain.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListInstanceTypeDetails operation returns a nextToken, you can include the returned nextToken in subsequent ListInstanceTypeDetails operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>retrieve_azs</code> | <code>bool \| None</code> | An optional parameter that specifies the Availability Zones for the domain.<br>**Default**: <code>None</code> |
| <code>instance_type</code> | <code>str \| None</code> | An optional parameter that lists information for a given instance type.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListInstanceTypeDetailsResponse](amazon_opensearch/models/list_instance_type_details_response.py), [ListInstanceTypeDetailsErrorBody](amazon_opensearch/errors/list_instance_type_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInstanceTypeDetailsResponse](amazon_opensearch/models/list_instance_type_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInstanceTypeDetailsErrorBody](amazon_opensearch/errors/list_instance_type_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_migrations(application_id: str, *, status: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMigrationsResponse, ListMigrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration status. Use pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_migrations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMigrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMigrationsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_migrations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMigrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMigrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The unique identifier of the OpenSearch application to list migrations for. |
| <code>status</code> | <code>str \| None</code> | Filters the results by migration status. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and FAILED.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single call.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListMigrationsResponse](amazon_opensearch/models/list_migrations_response.py), [ListMigrationsErrorBody](amazon_opensearch/errors/list_migrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMigrationsResponse](amazon_opensearch/models/list_migrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMigrationsErrorBody](amazon_opensearch/errors/list_migrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVersionsErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListVersions operation returns a nextToken, you can include the returned nextToken in subsequent ListVersions operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListVersionsResponse](amazon_opensearch/models/list_versions_response.py), [ListVersionsErrorBody](amazon_opensearch/errors/list_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVersionsResponse](amazon_opensearch/models/list_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVersionsErrorBody](amazon_opensearch/errors/list_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpc_endpoints2(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVpcEndpointsResponse, ListVpcEndpoints2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.list_vpc_endpoints2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpoints2ErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.list_vpc_endpoints2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVpcEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpcEndpoints2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListVpcEndpoints operation returns a nextToken, you can include the returned nextToken in subsequent ListVpcEndpoints operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListVpcEndpointsResponse](amazon_opensearch/models/list_vpc_endpoints_response.py), [ListVpcEndpoints2ErrorBody](amazon_opensearch/errors/list_vpc_endpoints2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVpcEndpointsResponse](amazon_opensearch/models/list_vpc_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVpcEndpoints2ErrorBody](amazon_opensearch/errors/list_vpc_endpoints2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def purchase_reserved_instance_offering(*, body: OpensearchPurchaseReservedInstanceOffering202111Request | OpensearchPurchaseReservedInstanceOffering202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PurchaseReservedInstanceOfferingResponse, PurchaseReservedInstanceOfferingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to purchase Amazon OpenSearch Service Reserved Instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.purchase_reserved_instance_offering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PurchaseReservedInstanceOfferingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedInstanceOfferingErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.purchase_reserved_instance_offering()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PurchaseReservedInstanceOfferingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseReservedInstanceOfferingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchPurchaseReservedInstanceOffering202111Request](amazon_opensearch/models/opensearch_purchase_reserved_instance_offering202111_request.py) \| [OpensearchPurchaseReservedInstanceOffering202111RequestDict](amazon_opensearch/models/opensearch_purchase_reserved_instance_offering202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[PurchaseReservedInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_instance_offering_response.py), [PurchaseReservedInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_instance_offering_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PurchaseReservedInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_instance_offering_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PurchaseReservedInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_instance_offering_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_default_application_setting(*, body: OpensearchDefaultApplicationSetting202111Request | OpensearchDefaultApplicationSetting202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutDefaultApplicationSettingResponse, PutDefaultApplicationSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the default application to the application with the specified ARN. To remove the default application, use the GetDefaultApplicationSetting operation to get the current default and then call the PutDefaultApplicationSetting with the current applications ARN and the setAsDefault parameter set to false.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.put_default_application_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDefaultApplicationSettingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDefaultApplicationSettingErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.put_default_application_setting()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutDefaultApplicationSettingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDefaultApplicationSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchDefaultApplicationSetting202111Request](amazon_opensearch/models/opensearch_default_application_setting202111_request.py) \| [OpensearchDefaultApplicationSetting202111RequestDict](amazon_opensearch/models/opensearch_default_application_setting202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[PutDefaultApplicationSettingResponse](amazon_opensearch/models/put_default_application_setting_response.py), [PutDefaultApplicationSettingErrorBody](amazon_opensearch/errors/put_default_application_setting_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutDefaultApplicationSettingResponse](amazon_opensearch/models/put_default_application_setting_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutDefaultApplicationSettingErrorBody](amazon_opensearch/errors/put_default_application_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rollback_service_software_update(*, body: OpensearchServiceSoftwareUpdateRollback202111Request | OpensearchServiceSoftwareUpdateRollback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RollbackServiceSoftwareUpdateResponse, RollbackServiceSoftwareUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rolls back a service software update for a domain to the previous version. For more information, see Service software updates in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.rollback_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RollbackServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackServiceSoftwareUpdateErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.rollback_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RollbackServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackServiceSoftwareUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchServiceSoftwareUpdateRollback202111Request](amazon_opensearch/models/opensearch_service_software_update_rollback202111_request.py) \| [OpensearchServiceSoftwareUpdateRollback202111RequestDict](amazon_opensearch/models/opensearch_service_software_update_rollback202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RollbackServiceSoftwareUpdateResponse](amazon_opensearch/models/rollback_service_software_update_response.py), [RollbackServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/rollback_service_software_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RollbackServiceSoftwareUpdateResponse](amazon_opensearch/models/rollback_service_software_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RollbackServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/rollback_service_software_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_migration(*, body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartMigrationResponse, StartMigrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can specify export filters to control the scope of the migration and a conflict resolution strategy for handling existing objects in the target workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.start_migration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMigrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMigrationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.start_migration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMigrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMigrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchAppMigrations202111Request](amazon_opensearch/models/opensearch_app_migrations202111_request.py) \| [OpensearchAppMigrations202111RequestDict](amazon_opensearch/models/opensearch_app_migrations202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StartMigrationResponse](amazon_opensearch/models/start_migration_response.py), [StartMigrationErrorBody](amazon_opensearch/errors/start_migration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartMigrationResponse](amazon_opensearch/models/start_migration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartMigrationErrorBody](amazon_opensearch/errors/start_migration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_service_software_update(*, body: OpensearchServiceSoftwareUpdateStart202111Request | OpensearchServiceSoftwareUpdateStart202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartServiceSoftwareUpdateResponse, StartServiceSoftwareUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see Service software updates in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.start_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartServiceSoftwareUpdateErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.start_service_software_update()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartServiceSoftwareUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartServiceSoftwareUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchServiceSoftwareUpdateStart202111Request](amazon_opensearch/models/opensearch_service_software_update_start202111_request.py) \| [OpensearchServiceSoftwareUpdateStart202111RequestDict](amazon_opensearch/models/opensearch_service_software_update_start202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StartServiceSoftwareUpdateResponse](amazon_opensearch/models/start_service_software_update_response.py), [StartServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_service_software_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartServiceSoftwareUpdateResponse](amazon_opensearch/models/start_service_software_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_service_software_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(id_: str, *, body: OpensearchApplication202111RequestUpdateApplication | OpensearchApplication202111RequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration and settings of an existing OpenSearch application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier for the OpenSearch application to be updated. |
| <code>body</code> | <code>[OpensearchApplication202111RequestUpdateApplication](amazon_opensearch/models/opensearch_application202111_request_update_application.py) \| [OpensearchApplication202111RequestUpdateApplicationDict](amazon_opensearch/models/opensearch_application202111_request_update_application.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateApplicationResponse](amazon_opensearch/models/update_application_response.py), [UpdateApplicationErrorBody](amazon_opensearch/errors/update_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateApplicationResponse](amazon_opensearch/models/update_application_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApplicationErrorBody](amazon_opensearch/errors/update_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_direct_query_data_source(data_source_name: str, *, body: OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDirectQueryDataSourceResponse, UpdateDirectQueryDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.update_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectQueryDataSourceErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.update_direct_query_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDirectQueryDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectQueryDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>data_source_name</code> | <code>str</code> | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| <code>body</code> | <code>[OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource](amazon_opensearch/models/opensearch_direct_query_data_source202111_request_update_direct_query_data_source.py) \| [OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict](amazon_opensearch/models/opensearch_direct_query_data_source202111_request_update_direct_query_data_source.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateDirectQueryDataSourceResponse](amazon_opensearch/models/update_direct_query_data_source_response.py), [UpdateDirectQueryDataSourceErrorBody](amazon_opensearch/errors/update_direct_query_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDirectQueryDataSourceResponse](amazon_opensearch/models/update_direct_query_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDirectQueryDataSourceErrorBody](amazon_opensearch/errors/update_direct_query_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpc_endpoint2(*, body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpoint2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.update_vpc_endpoint2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcEndpoint2ErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.update_vpc_endpoint2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchVpcEndpointsUpdate202111Request](amazon_opensearch/models/opensearch_vpc_endpoints_update202111_request.py) \| [OpensearchVpcEndpointsUpdate202111RequestDict](amazon_opensearch/models/opensearch_vpc_endpoints_update202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py), [UpdateVpcEndpoint2ErrorBody](amazon_opensearch/errors/update_vpc_endpoint2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVpcEndpoint2ErrorBody](amazon_opensearch/errors/update_vpc_endpoint2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upgrade_domain(*, body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpgradeDomainResponse, UpgradeDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to a compatible version of OpenSearch or Elasticsearch.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_search.with_raw_response.upgrade_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpgradeDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeDomainErrorBody
```

**Async**

```python
result = await async_client.open_search.with_raw_response.upgrade_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpgradeDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpensearchUpgradeDomain202111Request](amazon_opensearch/models/opensearch_upgrade_domain202111_request.py) \| [OpensearchUpgradeDomain202111RequestDict](amazon_opensearch/models/opensearch_upgrade_domain202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpgradeDomainResponse](amazon_opensearch/models/upgrade_domain_response.py), [UpgradeDomainErrorBody](amazon_opensearch/errors/upgrade_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpgradeDomainResponse](amazon_opensearch/models/upgrade_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpgradeDomainErrorBody](amazon_opensearch/errors/upgrade_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_opensearch/apis/operations.py)

<details>
<summary><code>def accept_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptInboundConnectionResponse, AcceptInboundConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search connection request. For more information, see Cross-cluster search for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.accept_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundConnectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | The ID of the inbound connection to accept. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AcceptInboundConnectionResponse](amazon_opensearch/models/accept_inbound_connection_response.py), [AcceptInboundConnectionErrorBody](amazon_opensearch/errors/accept_inbound_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptInboundConnectionResponse](amazon_opensearch/models/accept_inbound_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInboundConnectionErrorBody](amazon_opensearch/errors/accept_inbound_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def accept_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination domain owner to accept an inbound cross-cluster search connection request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.accept_inbound_cross_cluster_search_connection2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundCrossClusterSearchConnection2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_inbound_cross_cluster_search_connection2(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInboundCrossClusterSearchConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the inbound connection that you want to accept. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py), [AcceptInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_data_source(id_: str, *, body: OpensearchApplicationAttachDataSource202111Request | OpensearchApplicationAttachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AttachDataSourceResponse, AttachDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service domain. If both the application and the data source are active, the attachment completes immediately with a status of ATTACHED. Otherwise, the operation returns PENDING and completes the attachment automatically once both become active. If the attachment cannot be completed, its status becomes FAILED. This operation is idempotent: If the data source is already attached or pending, the operation returns the existing attachment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.attach_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AttachDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachDataSourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.attach_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AttachDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier or name of the OpenSearch application to attach the data source to. This is the same identifier used with UpdateApplication, GetApplication, and DeleteApplication. |
| <code>body</code> | <code>[OpensearchApplicationAttachDataSource202111Request](amazon_opensearch/models/opensearch_application_attach_data_source202111_request.py) \| [OpensearchApplicationAttachDataSource202111RequestDict](amazon_opensearch/models/opensearch_application_attach_data_source202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AttachDataSourceResponse](amazon_opensearch/models/attach_data_source_response.py), [AttachDataSourceErrorBody](amazon_opensearch/errors/attach_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AttachDataSourceResponse](amazon_opensearch/models/attach_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AttachDataSourceErrorBody](amazon_opensearch/errors/attach_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_effective_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetEffectiveLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more information, see Viewing data lifecycle policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_effective_lifecycle_policy(
    XAmzTargetAmazonOpenSearchServiceOperationsApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_EFFECTIVE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetEffectiveLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_effective_lifecycle_policy(
    XAmzTargetAmazonOpenSearchServiceOperationsApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_EFFECTIVE_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetEffectiveLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [BatchGetEffectiveLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_effective_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetEffectiveLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_effective_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_vpc_endpoint(x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetVpcEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns attributes for one or more VPC endpoints associated with the current account. For more information, see Access Amazon OpenSearch Serverless using an interface endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_vpc_endpoint(
    XAmzTargetBatchGetVpcEndpoint.OPEN_SEARCH_SERVERLESS_BATCH_GET_VPC_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetVpcEndpointErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_vpc_endpoint(
    XAmzTargetBatchGetVpcEndpoint.OPEN_SEARCH_SERVERLESS_BATCH_GET_VPC_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetVpcEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetVpcEndpointOrStr](amazon_opensearch/models/enums/x_amz_target_batch_get_vpc_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [BatchGetVpcEndpointErrorBody](amazon_opensearch/errors/batch_get_vpc_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetVpcEndpointErrorBody](amazon_opensearch/errors/batch_get_vpc_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_data_source_attachment(id_: str, *, body: OpensearchApplicationDescribeDataSourceAttachment202111Request | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDataSourceAttachmentResponse, DescribeDataSourceAttachmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status and details of a specific data source attachment for an OpenSearch application. Throws a ResourceNotFoundException if no attachment record exists for the specified application and data source combination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_data_source_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDataSourceAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataSourceAttachmentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_data_source_attachment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDataSourceAttachmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataSourceAttachmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier or name of the OpenSearch application. |
| <code>body</code> | <code>[OpensearchApplicationDescribeDataSourceAttachment202111Request](amazon_opensearch/models/opensearch_application_describe_data_source_attachment202111_request.py) \| [OpensearchApplicationDescribeDataSourceAttachment202111RequestDict](amazon_opensearch/models/opensearch_application_describe_data_source_attachment202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDataSourceAttachmentResponse](amazon_opensearch/models/describe_data_source_attachment_response.py), [DescribeDataSourceAttachmentErrorBody](amazon_opensearch/errors/describe_data_source_attachment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDataSourceAttachmentResponse](amazon_opensearch/models/describe_data_source_attachment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDataSourceAttachmentErrorBody](amazon_opensearch/errors/describe_data_source_attachment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_health(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainHealthResponse, DescribeDomainHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about domain and node health, the standby Availability Zone, number of nodes per Availability Zone, and shard count per node.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_domain_health("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainHealthErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_domain_health("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainHealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainHealthResponse](amazon_opensearch/models/describe_domain_health_response.py), [DescribeDomainHealthErrorBody](amazon_opensearch/errors/describe_domain_health_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainHealthResponse](amazon_opensearch/models/describe_domain_health_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainHealthErrorBody](amazon_opensearch/errors/describe_domain_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_nodes(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainNodesResponse, DescribeDomainNodesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability Zone(s), standby nodes, node configurations, and node states.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_domain_nodes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainNodesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainNodesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_domain_nodes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainNodesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainNodesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainNodesResponse](amazon_opensearch/models/describe_domain_nodes_response.py), [DescribeDomainNodesErrorBody](amazon_opensearch/errors/describe_domain_nodes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainNodesResponse](amazon_opensearch/models/describe_domain_nodes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainNodesErrorBody](amazon_opensearch/errors/describe_domain_nodes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 424 | <code>[DependencyFailureException](amazon_opensearch/models/dependency_failure_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dry_run_progress(domain_name: str, *, dry_run_id: str | None = None, load_dry_run_config: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDryRunProgressResponse, DescribeDryRunProgressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more information, see Determining whether a change will cause a blue/green deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_dry_run_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDryRunProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDryRunProgressErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_dry_run_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDryRunProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDryRunProgressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>dry_run_id</code> | <code>str \| None</code> | The unique identifier of the dry run.<br>**Default**: <code>None</code> |
| <code>load_dry_run_config</code> | <code>bool \| None</code> | Whether to include the configuration of the dry run in the response. The configuration specifies the updates that you're planning to make on the domain.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDryRunProgressResponse](amazon_opensearch/models/describe_dry_run_progress_response.py), [DescribeDryRunProgressErrorBody](amazon_opensearch/errors/describe_dry_run_progress_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDryRunProgressResponse](amazon_opensearch/models/describe_dry_run_progress_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDryRunProgressErrorBody](amazon_opensearch/errors/describe_dry_run_progress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_data_source(id_: str, *, body: OpensearchApplicationDetachDataSource202111Request | OpensearchApplicationDetachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DetachDataSourceResponse, DetachDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a data source from an OpenSearch application. The application must be in the ACTIVE state. This operation removes the data source saved object from the application and deletes the attachment record. Throws a ConflictException if the specified data source has a PENDING attachment, and a ResourceNotFoundException if the data source is not currently attached to the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detach_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DetachDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachDataSourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detach_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DetachDataSourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier or name of the OpenSearch application to detach the data source from. |
| <code>body</code> | <code>[OpensearchApplicationDetachDataSource202111Request](amazon_opensearch/models/opensearch_application_detach_data_source202111_request.py) \| [OpensearchApplicationDetachDataSource202111RequestDict](amazon_opensearch/models/opensearch_application_detach_data_source202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DetachDataSourceResponse](amazon_opensearch/models/detach_data_source_response.py), [DetachDataSourceErrorBody](amazon_opensearch/errors/detach_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DetachDataSourceResponse](amazon_opensearch/models/detach_data_source_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DetachDataSourceErrorBody](amazon_opensearch/errors/detach_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns account-level settings related to OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_settings(
    XAmzTargetGetAccountSettings.OPEN_SEARCH_SERVERLESS_GET_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_settings(
    XAmzTargetGetAccountSettings.OPEN_SEARCH_SERVERLESS_GET_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccountSettingsOrStr](amazon_opensearch/models/enums/x_amz_target_get_account_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetAccountSettingsErrorBody](amazon_opensearch/errors/get_account_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountSettingsErrorBody](amazon_opensearch/errors/get_account_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_maintenance_status(domain_name: str, maintenance_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainMaintenanceStatusResponse, GetDomainMaintenanceStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The status of the maintenance action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_domain_maintenance_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainMaintenanceStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainMaintenanceStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_domain_maintenance_status(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainMaintenanceStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainMaintenanceStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>maintenance_id</code> | <code>str</code> | The request ID of the maintenance action. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetDomainMaintenanceStatusResponse](amazon_opensearch/models/get_domain_maintenance_status_response.py), [GetDomainMaintenanceStatusErrorBody](amazon_opensearch/errors/get_domain_maintenance_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainMaintenanceStatusResponse](amazon_opensearch/models/get_domain_maintenance_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainMaintenanceStatusErrorBody](amazon_opensearch/errors/get_domain_maintenance_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_history(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message, and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_package_version_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_package_version_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The unique identifier of the package. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial GetPackageVersionHistory operation returns a nextToken, you can include the returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py), [GetPackageVersionHistoryErrorBody](amazon_opensearch/errors/get_package_version_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionHistoryErrorBody](amazon_opensearch/errors/get_package_version_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_history1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of versions of the package, along with their creation time and commit message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_package_version_history1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_package_version_history1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Returns an audit history of versions of the package. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of versions.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py), [GetPackageVersionHistory1ErrorBody](amazon_opensearch/errors/get_package_version_history1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionHistory1ErrorBody](amazon_opensearch/errors/get_package_version_history1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policies_stats(x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPoliciesStatsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns statistical information about your OpenSearch Serverless access policies, security configurations, and security policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_policies_stats(
    XAmzTargetGetPoliciesStats.OPEN_SEARCH_SERVERLESS_GET_POLICIES_STATS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPoliciesStatsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_policies_stats(
    XAmzTargetGetPoliciesStats.OPEN_SEARCH_SERVERLESS_GET_POLICIES_STATS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPoliciesStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPoliciesStatsOrStr](amazon_opensearch/models/enums/x_amz_target_get_policies_stats.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetPoliciesStatsErrorBody](amazon_opensearch/errors/get_policies_stats_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPoliciesStatsErrorBody](amazon_opensearch/errors/get_policies_stats_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_source_attachments(id_: str, *, body: OpensearchApplicationListDataSourceAttachments202111Request | OpensearchApplicationListDataSourceAttachments202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSourceAttachmentsResponse, ListDataSourceAttachmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of all data source attachments for an OpenSearch application, including attachments in all states (PENDING, ATTACHED, and FAILED).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_data_source_attachments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceAttachmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceAttachmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_data_source_attachments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceAttachmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceAttachmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The unique identifier or name of the OpenSearch application to list attachments for. |
| <code>body</code> | <code>[OpensearchApplicationListDataSourceAttachments202111Request](amazon_opensearch/models/opensearch_application_list_data_source_attachments202111_request.py) \| [OpensearchApplicationListDataSourceAttachments202111RequestDict](amazon_opensearch/models/opensearch_application_list_data_source_attachments202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDataSourceAttachmentsResponse](amazon_opensearch/models/list_data_source_attachments_response.py), [ListDataSourceAttachmentsErrorBody](amazon_opensearch/errors/list_data_source_attachments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSourceAttachmentsResponse](amazon_opensearch/models/list_data_source_attachments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSourceAttachmentsErrorBody](amazon_opensearch/errors/list_data_source_attachments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_maintenances(domain_name: str, *, action: ActionListDomainMaintenancesOrStr | None = None, status: StatusListDomainMaintenancesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainMaintenancesResponse, ListDomainMaintenancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of maintenance actions for the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_domain_maintenances("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainMaintenancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainMaintenancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_domain_maintenances("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainMaintenancesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainMaintenancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>action</code> | <code>[ActionListDomainMaintenancesOrStr](amazon_opensearch/models/enums/action_list_domain_maintenances.py) \| None</code> | The name of the action.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListDomainMaintenancesOrStr](amazon_opensearch/models/enums/status_list_domain_maintenances.py) \| None</code> | The status of the action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListDomainMaintenances operation returns a nextToken, include the returned nextToken in subsequent ListDomainMaintenances operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDomainMaintenancesResponse](amazon_opensearch/models/list_domain_maintenances_response.py), [ListDomainMaintenancesErrorBody](amazon_opensearch/errors/list_domain_maintenances_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainMaintenancesResponse](amazon_opensearch/models/list_domain_maintenances_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainMaintenancesErrorBody](amazon_opensearch/errors/list_domain_maintenances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_scheduled_actions(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListScheduledActionsResponse, ListScheduledActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of configuration changes that are scheduled for a domain. These changes can be service software updates or blue/green Auto-Tune enhancements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_scheduled_actions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListScheduledActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledActionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_scheduled_actions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListScheduledActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListScheduledActions operation returns a nextToken, you can include the returned nextToken in subsequent ListScheduledActions operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListScheduledActionsResponse](amazon_opensearch/models/list_scheduled_actions_response.py), [ListScheduledActionsErrorBody](amazon_opensearch/errors/list_scheduled_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListScheduledActionsResponse](amazon_opensearch/models/list_scheduled_actions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListScheduledActionsErrorBody](amazon_opensearch/errors/list_scheduled_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectInboundConnectionResponse, RejectInboundConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reject_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundConnectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_inbound_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | The unique identifier of the inbound connection to reject. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RejectInboundConnectionResponse](amazon_opensearch/models/reject_inbound_connection_response.py), [RejectInboundConnectionErrorBody](amazon_opensearch/errors/reject_inbound_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectInboundConnectionResponse](amazon_opensearch/models/reject_inbound_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectInboundConnectionErrorBody](amazon_opensearch/errors/reject_inbound_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnection2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the destination domain owner to reject an inbound cross-cluster search connection request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reject_inbound_cross_cluster_search_connection2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundCrossClusterSearchConnection2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_inbound_cross_cluster_search_connection2(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectInboundCrossClusterSearchConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectInboundCrossClusterSearchConnection2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cross_cluster_search_connection_id</code> | <code>str</code> | The id of the inbound connection that you want to reject. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py), [RejectInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_domain_maintenance(domain_name: str, *, body: OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDomainMaintenanceResponse, StartDomainMaintenanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the node maintenance process on the data node. These processes can include a node reboot, an Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_domain_maintenance("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDomainMaintenanceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDomainMaintenanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_domain_maintenance("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDomainMaintenanceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDomainMaintenanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain. |
| <code>body</code> | <code>[OpensearchDomainDomainMaintenance202111Request](amazon_opensearch/models/opensearch_domain_domain_maintenance202111_request.py) \| [OpensearchDomainDomainMaintenance202111RequestDict](amazon_opensearch/models/opensearch_domain_domain_maintenance202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StartDomainMaintenanceResponse](amazon_opensearch/models/start_domain_maintenance_response.py), [StartDomainMaintenanceErrorBody](amazon_opensearch/errors/start_domain_maintenance_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDomainMaintenanceResponse](amazon_opensearch/models/start_domain_maintenance_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDomainMaintenanceErrorBody](amazon_opensearch/errors/start_domain_maintenance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates tags with an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.OPEN_SEARCH_SERVERLESS_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.OPEN_SEARCH_SERVERLESS_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_opensearch/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [TagResourceErrorBody](amazon_opensearch/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_opensearch/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceAmazonOpenSearchServiceOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource_amazon_open_search_service_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource_amazon_open_search_service_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the pipeline to tag. |
| <code>body</code> | <code>[OsisTagResource202211Request](amazon_opensearch/models/osis_tag_resource202211_request.py) \| [OsisTagResource202211RequestDict](amazon_opensearch/models/osis_tag_resource202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/tag_resource_amazon_open_search_service_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/tag_resource_amazon_open_search_service_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.OPEN_SEARCH_SERVERLESS_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.OPEN_SEARCH_SERVERLESS_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_opensearch/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_opensearch/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_opensearch/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource_amazon_open_search_service_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource_amazon_open_search_service_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the pipeline to remove tags from. |
| <code>body</code> | <code>[OsisUntagResource202211Request](amazon_opensearch/models/osis_untag_resource202211_request.py) \| [OsisUntagResource202211RequestDict](amazon_opensearch/models/osis_untag_resource202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/untag_resource_amazon_open_search_service_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/untag_resource_amazon_open_search_service_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account_settings(x_amz_target: XAmzTargetUpdateAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAccountSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information, see Managing capacity limits for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_account_settings(
    XAmzTargetUpdateAccountSettings.OPEN_SEARCH_SERVERLESS_UPDATE_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_account_settings(
    XAmzTargetUpdateAccountSettings.OPEN_SEARCH_SERVERLESS_UPDATE_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAccountSettingsOrStr](amazon_opensearch/models/enums/x_amz_target_update_account_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateAccountSettingsErrorBody](amazon_opensearch/errors/update_account_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAccountSettingsErrorBody](amazon_opensearch/errors/update_account_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_clone(domain_name: str, *, body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCloneResponse, UpdateCloneErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_clone("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCloneResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCloneErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_clone("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCloneResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCloneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain that has a cloned blue/green upgrade in progress. |
| <code>body</code> | <code>[OpensearchDomainClone202111Request](amazon_opensearch/models/opensearch_domain_clone202111_request.py) \| [OpensearchDomainClone202111RequestDict](amazon_opensearch/models/opensearch_domain_clone202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py), [UpdateCloneErrorBody](amazon_opensearch/errors/update_clone_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCloneErrorBody](amazon_opensearch/errors/update_clone_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_clone1(domain_name: str, *, body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCloneResponse, UpdateClone1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_clone1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCloneResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClone1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_clone1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCloneResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClone1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain that has a cloned blue/green upgrade in progress. |
| <code>body</code> | <code>[EsDomainClone201511Request](amazon_opensearch/models/es_domain_clone201511_request.py) \| [EsDomainClone201511RequestDict](amazon_opensearch/models/es_domain_clone201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py), [UpdateClone1ErrorBody](amazon_opensearch/errors/update_clone1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateClone1ErrorBody](amazon_opensearch/errors/update_clone1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scheduled_action(domain_name: str, *, body: OpensearchDomainScheduledActionUpdate202111Request | OpensearchDomainScheduledActionUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateScheduledActionResponse, UpdateScheduledActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reschedules a planned domain configuration change for a later time. This change can be a scheduled service software update or a blue/green Auto-Tune enhancement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_scheduled_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateScheduledActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_scheduled_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateScheduledActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain to reschedule an action for. |
| <code>body</code> | <code>[OpensearchDomainScheduledActionUpdate202111Request](amazon_opensearch/models/opensearch_domain_scheduled_action_update202111_request.py) \| [OpensearchDomainScheduledActionUpdate202111RequestDict](amazon_opensearch/models/opensearch_domain_scheduled_action_update202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdateScheduledActionResponse](amazon_opensearch/models/update_scheduled_action_response.py), [UpdateScheduledActionErrorBody](amazon_opensearch/errors/update_scheduled_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateScheduledActionResponse](amazon_opensearch/models/update_scheduled_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateScheduledActionErrorBody](amazon_opensearch/errors/update_scheduled_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Osis

> Source: [Osis](amazon_opensearch/apis/osis.py)

<details>
<summary><code>def create_pipeline(*, body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePipelineResponse, CreatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an OpenSearch Ingestion pipeline. For more information, see Creating Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.create_pipeline()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.create_pipeline()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OsisCreatePipeline202211Request](amazon_opensearch/models/osis_create_pipeline202211_request.py) \| [OsisCreatePipeline202211RequestDict](amazon_opensearch/models/osis_create_pipeline202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreatePipelineResponse](amazon_opensearch/models/create_pipeline_response.py), [CreatePipelineErrorBody](amazon_opensearch/errors/create_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePipelineResponse](amazon_opensearch/models/create_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePipelineErrorBody](amazon_opensearch/errors/create_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_pipeline_endpoint(*, body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePipelineEndpointResponse, CreatePipelineEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from your VPC into pipelines that you have access to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.create_pipeline_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipelineEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineEndpointErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.create_pipeline_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipelineEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipelineEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OsisCreatePipelineEndpoint202211Request](amazon_opensearch/models/osis_create_pipeline_endpoint202211_request.py) \| [OsisCreatePipelineEndpoint202211RequestDict](amazon_opensearch/models/osis_create_pipeline_endpoint202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreatePipelineEndpointResponse](amazon_opensearch/models/create_pipeline_endpoint_response.py), [CreatePipelineEndpointErrorBody](amazon_opensearch/errors/create_pipeline_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePipelineEndpointResponse](amazon_opensearch/models/create_pipeline_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePipelineEndpointErrorBody](amazon_opensearch/errors/create_pipeline_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch Ingestion pipeline. For more information, see Deleting Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.delete_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.delete_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePipelineErrorBody](amazon_opensearch/errors/delete_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePipelineErrorBody](amazon_opensearch/errors/delete_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisConflictException](amazon_opensearch/models/osis_conflict_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipeline_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePipelineEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.delete_pipeline_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineEndpointErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.delete_pipeline_endpoint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipelineEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_id</code> | <code>str</code> | The unique identifier of the pipeline endpoint to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePipelineEndpointErrorBody](amazon_opensearch/errors/delete_pipeline_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePipelineEndpointErrorBody](amazon_opensearch/errors/delete_pipeline_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource-based policy from an OpenSearch Ingestion resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource from which to delete the policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteResourcePolicyErrorBody](amazon_opensearch/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_opensearch/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPipelineResponse, GetPipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an OpenSearch Ingestion pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.get_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.get_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetPipelineResponse](amazon_opensearch/models/get_pipeline_response.py), [GetPipelineErrorBody](amazon_opensearch/errors/get_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPipelineResponse](amazon_opensearch/models/get_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPipelineErrorBody](amazon_opensearch/errors/get_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline_blueprint(blueprint_name: str, *, format_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPipelineBlueprintResponse, GetPipelineBlueprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the configuration needed for a CreatePipeline request. For more information, see Using blueprints to create a pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.get_pipeline_blueprint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineBlueprintResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineBlueprintErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.get_pipeline_blueprint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineBlueprintResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineBlueprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>blueprint_name</code> | <code>str</code> | The name of the blueprint to retrieve. |
| <code>format_</code> | <code>str \| None</code> | The format format of the blueprint to retrieve.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetPipelineBlueprintResponse](amazon_opensearch/models/get_pipeline_blueprint_response.py), [GetPipelineBlueprintErrorBody](amazon_opensearch/errors/get_pipeline_blueprint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPipelineBlueprintResponse](amazon_opensearch/models/get_pipeline_blueprint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPipelineBlueprintErrorBody](amazon_opensearch/errors/get_pipeline_blueprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline_change_progress(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPipelineChangeProgressResponse, GetPipelineChangeProgressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently, this operation only returns information when a pipeline is being created. For more information, see Tracking the status of pipeline creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.get_pipeline_change_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineChangeProgressErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.get_pipeline_change_progress("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPipelineChangeProgressResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPipelineChangeProgressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetPipelineChangeProgressResponse](amazon_opensearch/models/get_pipeline_change_progress_response.py), [GetPipelineChangeProgressErrorBody](amazon_opensearch/errors/get_pipeline_change_progress_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPipelineChangeProgressResponse](amazon_opensearch/models/get_pipeline_change_progress_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPipelineChangeProgressErrorBody](amazon_opensearch/errors/get_pipeline_change_progress_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource for which to retrieve the policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetResourcePolicyResponse](amazon_opensearch/models/get_resource_policy_response.py), [GetResourcePolicyErrorBody](amazon_opensearch/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourcePolicyResponse](amazon_opensearch/models/get_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_opensearch/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipeline_blueprints(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPipelineBlueprintsResponse, ListPipelineBlueprintsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all available blueprints for Data Prepper. For more information, see Using blueprints to create a pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.list_pipeline_blueprints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineBlueprintsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineBlueprintsErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.list_pipeline_blueprints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineBlueprintsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineBlueprintsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPipelineBlueprintsResponse](amazon_opensearch/models/list_pipeline_blueprints_response.py), [ListPipelineBlueprintsErrorBody](amazon_opensearch/errors/list_pipeline_blueprints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPipelineBlueprintsResponse](amazon_opensearch/models/list_pipeline_blueprints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPipelineBlueprintsErrorBody](amazon_opensearch/errors/list_pipeline_blueprints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisInvalidPaginationTokenException](amazon_opensearch/models/osis_invalid_pagination_token_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipeline_endpoint_connections(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPipelineEndpointConnectionsResponse, ListPipelineEndpointConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the pipeline endpoints connected to pipelines in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.list_pipeline_endpoint_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineEndpointConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineEndpointConnectionsErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.list_pipeline_endpoint_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineEndpointConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineEndpointConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of pipeline endpoint connections to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListPipelineEndpointConnections operation returns a nextToken, you can include the returned nextToken in subsequent ListPipelineEndpointConnections operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPipelineEndpointConnectionsResponse](amazon_opensearch/models/list_pipeline_endpoint_connections_response.py), [ListPipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/list_pipeline_endpoint_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPipelineEndpointConnectionsResponse](amazon_opensearch/models/list_pipeline_endpoint_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/list_pipeline_endpoint_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipeline_endpoints(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPipelineEndpointsResponse, ListPipelineEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all pipeline endpoints in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.list_pipeline_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineEndpointsErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.list_pipeline_endpoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelineEndpointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelineEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of pipeline endpoints to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListPipelineEndpoints operation returns a NextToken, you can include the returned NextToken in subsequent ListPipelineEndpoints operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPipelineEndpointsResponse](amazon_opensearch/models/list_pipeline_endpoints_response.py), [ListPipelineEndpointsErrorBody](amazon_opensearch/errors/list_pipeline_endpoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPipelineEndpointsResponse](amazon_opensearch/models/list_pipeline_endpoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPipelineEndpointsErrorBody](amazon_opensearch/errors/list_pipeline_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipelines(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPipelinesResponse, ListPipelinesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more information, see Viewing Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.list_pipelines()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelinesErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.list_pipelines()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipelinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListPipelines operation returns a nextToken, you can include the returned nextToken in subsequent ListPipelines operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPipelinesResponse](amazon_opensearch/models/list_pipelines_response.py), [ListPipelinesErrorBody](amazon_opensearch/errors/list_pipelines_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPipelinesResponse](amazon_opensearch/models/list_pipelines_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPipelinesErrorBody](amazon_opensearch/errors/list_pipelines_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisInvalidPaginationTokenException](amazon_opensearch/models/osis_invalid_pagination_token_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OsisListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OsisListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OsisListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the pipeline to retrieve tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[OsisListTagsForResourceResponse](amazon_opensearch/models/osis_list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_opensearch/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OsisListTagsForResourceResponse](amazon_opensearch/models/osis_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_opensearch/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(resource_arn: str, *, body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant permissions to principals to perform actions on the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to attach the policy to. |
| <code>body</code> | <code>[OsisResourcePolicy202211Request](amazon_opensearch/models/osis_resource_policy202211_request.py) \| [OsisResourcePolicy202211RequestDict](amazon_opensearch/models/osis_resource_policy202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[PutResourcePolicyResponse](amazon_opensearch/models/put_resource_policy_response.py), [PutResourcePolicyErrorBody](amazon_opensearch/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutResourcePolicyResponse](amazon_opensearch/models/put_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_opensearch/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_pipeline_endpoint_connections(*, body: OsisRevokePipelineEndpointConnections202211Request | OsisRevokePipelineEndpointConnections202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RevokePipelineEndpointConnectionsResponse, RevokePipelineEndpointConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes pipeline endpoints from specified endpoint IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.revoke_pipeline_endpoint_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokePipelineEndpointConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokePipelineEndpointConnectionsErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.revoke_pipeline_endpoint_connections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokePipelineEndpointConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokePipelineEndpointConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OsisRevokePipelineEndpointConnections202211Request](amazon_opensearch/models/osis_revoke_pipeline_endpoint_connections202211_request.py) \| [OsisRevokePipelineEndpointConnections202211RequestDict](amazon_opensearch/models/osis_revoke_pipeline_endpoint_connections202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RevokePipelineEndpointConnectionsResponse](amazon_opensearch/models/revoke_pipeline_endpoint_connections_response.py), [RevokePipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/revoke_pipeline_endpoint_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RevokePipelineEndpointConnectionsResponse](amazon_opensearch/models/revoke_pipeline_endpoint_connections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RevokePipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/revoke_pipeline_endpoint_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartPipelineResponse, StartPipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an OpenSearch Ingestion pipeline. For more information, see Starting an OpenSearch Ingestion pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.start_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.start_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline to start. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StartPipelineResponse](amazon_opensearch/models/start_pipeline_response.py), [StartPipelineErrorBody](amazon_opensearch/errors/start_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartPipelineResponse](amazon_opensearch/models/start_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartPipelineErrorBody](amazon_opensearch/errors/start_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisConflictException](amazon_opensearch/models/osis_conflict_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopPipelineResponse, StopPipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an OpenSearch Ingestion pipeline. For more information, see Stopping an OpenSearch Ingestion pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.stop_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.stop_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopPipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline to stop. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[StopPipelineResponse](amazon_opensearch/models/stop_pipeline_response.py), [StopPipelineErrorBody](amazon_opensearch/errors/stop_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopPipelineResponse](amazon_opensearch/models/stop_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopPipelineErrorBody](amazon_opensearch/errors/stop_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisConflictException](amazon_opensearch/models/osis_conflict_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the pipeline to tag. |
| <code>body</code> | <code>[OsisTagResource202211Request](amazon_opensearch/models/osis_tag_resource202211_request.py) \| [OsisTagResource202211RequestDict](amazon_opensearch/models/osis_tag_resource202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource2ErrorBody](amazon_opensearch/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_opensearch/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.untag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.untag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the pipeline to remove tags from. |
| <code>body</code> | <code>[OsisUntagResource202211Request](amazon_opensearch/models/osis_untag_resource202211_request.py) \| [OsisUntagResource202211RequestDict](amazon_opensearch/models/osis_untag_resource202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResource2ErrorBody](amazon_opensearch/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_opensearch/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pipeline(pipeline_name: str, *, body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePipelineResponse, UpdatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an OpenSearch Ingestion pipeline. For more information, see Updating Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.update_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.update_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pipeline_name</code> | <code>str</code> | The name of the pipeline to update. |
| <code>body</code> | <code>[OsisUpdatePipeline202211Request](amazon_opensearch/models/osis_update_pipeline202211_request.py) \| [OsisUpdatePipeline202211RequestDict](amazon_opensearch/models/osis_update_pipeline202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdatePipelineResponse](amazon_opensearch/models/update_pipeline_response.py), [UpdatePipelineErrorBody](amazon_opensearch/errors/update_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePipelineResponse](amazon_opensearch/models/update_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePipelineErrorBody](amazon_opensearch/errors/update_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 404 | <code>[OsisResourceNotFoundException](amazon_opensearch/models/osis_resource_not_found_exception.py)</code> |
| 409 | <code>[OsisConflictException](amazon_opensearch/models/osis_conflict_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_pipeline(*, body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ValidatePipelineResponse, ValidatePipelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more information, see Creating Amazon OpenSearch Ingestion pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.osis.with_raw_response.validate_pipeline()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePipelineErrorBody
```

**Async**

```python
result = await async_client.osis.with_raw_response.validate_pipeline()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidatePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OsisValidatePipeline202211Request](amazon_opensearch/models/osis_validate_pipeline202211_request.py) \| [OsisValidatePipeline202211RequestDict](amazon_opensearch/models/osis_validate_pipeline202211_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ValidatePipelineResponse](amazon_opensearch/models/validate_pipeline_response.py), [ValidatePipelineErrorBody](amazon_opensearch/errors/validate_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ValidatePipelineResponse](amazon_opensearch/models/validate_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ValidatePipelineErrorBody](amazon_opensearch/errors/validate_pipeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OsisValidationException](amazon_opensearch/models/osis_validation_exception.py)</code> |
| 403 | <code>[OsisAccessDeniedException](amazon_opensearch/models/osis_access_denied_exception.py)</code> |
| 409 | <code>[OsisDisabledOperationException](amazon_opensearch/models/osis_disabled_operation_exception.py)</code> |
| 500 | <code>[OsisInternalException](amazon_opensearch/models/osis_internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Packages

> Source: [Packages](amazon_opensearch/apis/packages.py)

<details>
<summary><code>def associate_package(package_id: str, domain_name: str, *, body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociatePackageResponse, AssociatePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a package with an Amazon OpenSearch Service domain. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.associate_package("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackageErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.associate_package("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Internal ID of the package to associate with a domain. Use DescribePackages to find this value. |
| <code>domain_name</code> | <code>str</code> | Name of the domain to associate the package with. |
| <code>body</code> | <code>[PackagesAssociate202111Request](amazon_opensearch/models/packages_associate202111_request.py) \| [PackagesAssociate202111RequestDict](amazon_opensearch/models/packages_associate202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py), [AssociatePackageErrorBody](amazon_opensearch/errors/associate_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociatePackageErrorBody](amazon_opensearch/errors/associate_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_package_amazon_open_search_service_packages_api(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociatePackageResponse, AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a package with an Amazon ES domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.associate_package_amazon_open_search_service_packages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.associate_package_amazon_open_search_service_packages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Internal ID of the package that you want to associate with a domain. Use DescribePackages to find this value. |
| <code>domain_name</code> | <code>str</code> | Name of the domain that you want to associate the package with. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py), [AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody](amazon_opensearch/errors/associate_package_amazon_open_search_service_packages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody](amazon_opensearch/errors/associate_package_amazon_open_search_service_packages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_packages(*, body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociatePackagesResponse, AssociatePackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain simultaneously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.associate_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackagesErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.associate_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesAssociateMultiple202111Request](amazon_opensearch/models/packages_associate_multiple202111_request.py) \| [PackagesAssociateMultiple202111RequestDict](amazon_opensearch/models/packages_associate_multiple202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AssociatePackagesResponse](amazon_opensearch/models/associate_packages_response.py), [AssociatePackagesErrorBody](amazon_opensearch/errors/associate_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociatePackagesResponse](amazon_opensearch/models/associate_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociatePackagesErrorBody](amazon_opensearch/errors/associate_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_package(*, body: Packages202111Request | Packages202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePackageResponse, CreatePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.create_package()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackageErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.create_package()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Packages202111Request](amazon_opensearch/models/packages202111_request.py) \| [Packages202111RequestDict](amazon_opensearch/models/packages202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreatePackageResponse](amazon_opensearch/models/create_package_response.py), [CreatePackageErrorBody](amazon_opensearch/errors/create_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePackageResponse](amazon_opensearch/models/create_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePackageErrorBody](amazon_opensearch/errors/create_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_package1(*, body: Packages201511Request | Packages201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePackageResponse, CreatePackage1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a package for use with Amazon ES domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.create_package1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackage1ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.create_package1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePackage1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Packages201511Request](amazon_opensearch/models/packages201511_request.py) \| [Packages201511RequestDict](amazon_opensearch/models/packages201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[CreatePackageResponse](amazon_opensearch/models/create_package_response.py), [CreatePackage1ErrorBody](amazon_opensearch/errors/create_package1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePackageResponse](amazon_opensearch/models/create_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePackage1ErrorBody](amazon_opensearch/errors/create_package1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[InvalidTypeException](amazon_opensearch/models/invalid_type_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package(package_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageResponse, DeletePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon OpenSearch Service package. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.delete_package("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.delete_package("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The internal ID of the package you want to delete. Use DescribePackages to find this value. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py), [DeletePackageErrorBody](amazon_opensearch/errors/delete_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackageErrorBody](amazon_opensearch/errors/delete_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_package1(package_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePackageResponse, DeletePackage1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete the package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.delete_package1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackage1ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.delete_package1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePackage1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Internal ID of the package that you want to delete. Use DescribePackages to find this value. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py), [DeletePackage1ErrorBody](amazon_opensearch/errors/delete_package1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePackage1ErrorBody](amazon_opensearch/errors/delete_package1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_packages(*, body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePackagesResponse, DescribePackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all packages available to OpenSearch Service. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.describe_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackagesErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.describe_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesDescribe202111Request](amazon_opensearch/models/packages_describe202111_request.py) \| [PackagesDescribe202111RequestDict](amazon_opensearch/models/packages_describe202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribePackagesResponse](amazon_opensearch/models/describe_packages_response.py), [DescribePackagesErrorBody](amazon_opensearch/errors/describe_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePackagesResponse](amazon_opensearch/models/describe_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackagesErrorBody](amazon_opensearch/errors/describe_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_packages1(*, body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsDescribePackagesResponse, DescribePackages1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of results, and pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.describe_packages1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsDescribePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackages1ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.describe_packages1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsDescribePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePackages1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesDescribe201511Request](amazon_opensearch/models/packages_describe201511_request.py) \| [PackagesDescribe201511RequestDict](amazon_opensearch/models/packages_describe201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsDescribePackagesResponse](amazon_opensearch/models/es_describe_packages_response.py), [DescribePackages1ErrorBody](amazon_opensearch/errors/describe_packages1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsDescribePackagesResponse](amazon_opensearch/models/es_describe_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePackages1ErrorBody](amazon_opensearch/errors/describe_packages1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def dissociate_package(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DissociatePackageResponse, DissociatePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for association later. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.dissociate_package("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackageErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.dissociate_package("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Internal ID of the package to dissociate from the domain. Use ListPackagesForDomain to find this value. |
| <code>domain_name</code> | <code>str</code> | Name of the domain to dissociate the package from. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py), [DissociatePackageErrorBody](amazon_opensearch/errors/dissociate_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DissociatePackageErrorBody](amazon_opensearch/errors/dissociate_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def dissociate_package1(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DissociatePackageResponse, DissociatePackage1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dissociates a package from the Amazon ES domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.dissociate_package1("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackage1ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.dissociate_package1("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackage1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Internal ID of the package that you want to associate with a domain. Use DescribePackages to find this value. |
| <code>domain_name</code> | <code>str</code> | Name of the domain that you want to associate the package with. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py), [DissociatePackage1ErrorBody](amazon_opensearch/errors/dissociate_package1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DissociatePackage1ErrorBody](amazon_opensearch/errors/dissociate_package1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def dissociate_packages(*, body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DissociatePackagesResponse, DissociatePackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dissociates multiple packages from a domain simultaneously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.dissociate_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackagesErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.dissociate_packages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DissociatePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DissociatePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesDissociateMultiple202111Request](amazon_opensearch/models/packages_dissociate_multiple202111_request.py) \| [PackagesDissociateMultiple202111RequestDict](amazon_opensearch/models/packages_dissociate_multiple202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DissociatePackagesResponse](amazon_opensearch/models/dissociate_packages_response.py), [DissociatePackagesErrorBody](amazon_opensearch/errors/dissociate_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DissociatePackagesResponse](amazon_opensearch/models/dissociate_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DissociatePackagesErrorBody](amazon_opensearch/errors/dissociate_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ConflictException](amazon_opensearch/models/conflict_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_history12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory12ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of versions of the package, along with their creation time and commit message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.get_package_version_history12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory12ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.get_package_version_history12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsGetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory12ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | Returns an audit history of versions of the package. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of versions.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py), [GetPackageVersionHistory12ErrorBody](amazon_opensearch/errors/get_package_version_history12_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionHistory12ErrorBody](amazon_opensearch/errors/get_package_version_history12_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_package_version_history2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistory2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message, and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.get_package_version_history2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.get_package_version_history2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPackageVersionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPackageVersionHistory2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The unique identifier of the package. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial GetPackageVersionHistory operation returns a nextToken, you can include the returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py), [GetPackageVersionHistory2ErrorBody](amazon_opensearch/errors/get_package_version_history2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPackageVersionHistory2ErrorBody](amazon_opensearch/errors/get_package_version_history2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains_for_package12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage12ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Amazon ES domains associated with the package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_domains_for_package12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage12ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_domains_for_package12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage12ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The package for which to list domains. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of domains.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py), [ListDomainsForPackage12ErrorBody](amazon_opensearch/errors/list_domains_for_package12_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsForPackage12ErrorBody](amazon_opensearch/errors/list_domains_for_package12_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains_for_package2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackage2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_domains_for_package2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_domains_for_package2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsForPackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsForPackage2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>package_id</code> | <code>str</code> | The unique identifier of the package for which to list associated domains. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListDomainsForPackage operation returns a nextToken, you can include the returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py), [ListDomainsForPackage2ErrorBody](amazon_opensearch/errors/list_domains_for_package2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsForPackage2ErrorBody](amazon_opensearch/errors/list_domains_for_package2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_packages_for_domain12(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain12ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all packages associated with the Amazon ES domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_packages_for_domain12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain12ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_packages_for_domain12("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain12ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain for which you want to list associated packages. |
| <code>max_results</code> | <code>int \| None</code> | Limits results to a maximum number of packages.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py), [ListPackagesForDomain12ErrorBody](amazon_opensearch/errors/list_packages_for_domain12_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackagesForDomain12ErrorBody](amazon_opensearch/errors/list_packages_for_domain12_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_packages_for_domain2(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomain2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.list_packages_for_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain2ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.list_packages_for_domain2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPackagesForDomainResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPackagesForDomain2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the domain for which you want to list associated packages. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to get the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListPackagesForDomain operation returns a nextToken, you can include the returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py), [ListPackagesForDomain2ErrorBody](amazon_opensearch/errors/list_packages_for_domain2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPackagesForDomain2ErrorBody](amazon_opensearch/errors/list_packages_for_domain2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package(*, body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageResponse, UpdatePackageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages for Amazon OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.update_package()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.update_package()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesUpdate202111Request](amazon_opensearch/models/packages_update202111_request.py) \| [PackagesUpdate202111RequestDict](amazon_opensearch/models/packages_update202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py), [UpdatePackageErrorBody](amazon_opensearch/errors/update_package_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageErrorBody](amazon_opensearch/errors/update_package_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[LimitExceededException](amazon_opensearch/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package1(*, body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageResponse, UpdatePackage1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a package for use with Amazon ES domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.update_package1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackage1ErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.update_package1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackage1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesUpdate201511Request](amazon_opensearch/models/packages_update201511_request.py) \| [PackagesUpdate201511RequestDict](amazon_opensearch/models/packages_update201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py), [UpdatePackage1ErrorBody](amazon_opensearch/errors/update_package1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackage1ErrorBody](amazon_opensearch/errors/update_package1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_opensearch/models/access_denied_exception.py)</code> |
| 409 | <code>[LimitExceededException](amazon_opensearch/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_package_scope(*, body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePackageScopeResponse, UpdatePackageScopeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the scope of a package. Scope of the package defines users who can view and associate a package.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.packages.with_raw_response.update_package_scope()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageScopeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageScopeErrorBody
```

**Async**

```python
result = await async_client.packages.with_raw_response.update_package_scope()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePackageScopeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePackageScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PackagesUpdateScope202111Request](amazon_opensearch/models/packages_update_scope202111_request.py) \| [PackagesUpdateScope202111RequestDict](amazon_opensearch/models/packages_update_scope202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[UpdatePackageScopeResponse](amazon_opensearch/models/update_package_scope_response.py), [UpdatePackageScopeErrorBody](amazon_opensearch/errors/update_package_scope_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePackageScopeResponse](amazon_opensearch/models/update_package_scope_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePackageScopeErrorBody](amazon_opensearch/errors/update_package_scope_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Replication

> Source: [Replication](amazon_opensearch/apis/replication.py)

<details>
<summary><code>def add_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddReplicationPeerResponse, AddReplicationPeerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes and serves read requests. Replication is established asynchronously. Use the DescribeDomainReplication operation to check whether the relationship has reached the ACTIVE state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication.with_raw_response.add_replication_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddReplicationPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddReplicationPeerErrorBody
```

**Async**

```python
result = await async_client.replication.with_raw_response.add_replication_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddReplicationPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddReplicationPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainReplicationAddPeer202111Request](amazon_opensearch/models/opensearch_domain_replication_add_peer202111_request.py) \| [OpensearchDomainReplicationAddPeer202111RequestDict](amazon_opensearch/models/opensearch_domain_replication_add_peer202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[AddReplicationPeerResponse](amazon_opensearch/models/add_replication_peer_response.py), [AddReplicationPeerErrorBody](amazon_opensearch/errors/add_replication_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddReplicationPeerResponse](amazon_opensearch/models/add_replication_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddReplicationPeerErrorBody](amazon_opensearch/errors/add_replication_peer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_replication(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainReplicationResponse, DescribeDomainReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the replication arrangement that a domain participates in, including the domain's role and the state of its relationship with each peer. A domain that is not replicating is returned with an empty Peers list and no Role. Returns ResourceNotFoundException if the domain does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication.with_raw_response.describe_domain_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainReplicationErrorBody
```

**Async**

```python
result = await async_client.replication.with_raw_response.describe_domain_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[DescribeDomainReplicationResponse](amazon_opensearch/models/describe_domain_replication_response.py), [DescribeDomainReplicationErrorBody](amazon_opensearch/errors/describe_domain_replication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainReplicationResponse](amazon_opensearch/models/describe_domain_replication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainReplicationErrorBody](amazon_opensearch/errors/describe_domain_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_replication(domain_name: str, *, body: OpensearchDomainReplicationFailover202111Request | OpensearchDomainReplicationFailover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FailoverReplicationResponse, FailoverReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when the primary is unreachable and you cannot wait for it to recover. Writes that had not yet replicated when the primary became unreachable are lost. You must set AllowDataLoss to acknowledge this. To promote a domain without losing writes, use the SwitchoverReplication operation instead. Call this operation in the Region of the domain you want to promote.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication.with_raw_response.failover_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FailoverReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverReplicationErrorBody
```

**Async**

```python
result = await async_client.replication.with_raw_response.failover_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FailoverReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainReplicationFailover202111Request](amazon_opensearch/models/opensearch_domain_replication_failover202111_request.py) \| [OpensearchDomainReplicationFailover202111RequestDict](amazon_opensearch/models/opensearch_domain_replication_failover202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[FailoverReplicationResponse](amazon_opensearch/models/failover_replication_response.py), [FailoverReplicationErrorBody](amazon_opensearch/errors/failover_replication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FailoverReplicationResponse](amazon_opensearch/models/failover_replication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[FailoverReplicationErrorBody](amazon_opensearch/errors/failover_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationRemovePeer202111Request | OpensearchDomainReplicationRemovePeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RemoveReplicationPeerResponse, RemoveReplicationPeerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it holds at that point. Neither domain is deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication.with_raw_response.remove_replication_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveReplicationPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveReplicationPeerErrorBody
```

**Async**

```python
result = await async_client.replication.with_raw_response.remove_replication_peer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveReplicationPeerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveReplicationPeerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainReplicationRemovePeer202111Request](amazon_opensearch/models/opensearch_domain_replication_remove_peer202111_request.py) \| [OpensearchDomainReplicationRemovePeer202111RequestDict](amazon_opensearch/models/opensearch_domain_replication_remove_peer202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[RemoveReplicationPeerResponse](amazon_opensearch/models/remove_replication_peer_response.py), [RemoveReplicationPeerErrorBody](amazon_opensearch/errors/remove_replication_peer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RemoveReplicationPeerResponse](amazon_opensearch/models/remove_replication_peer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RemoveReplicationPeerErrorBody](amazon_opensearch/errors/remove_replication_peer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def switchover_replication(domain_name: str, *, body: OpensearchDomainReplicationSwitchover202111Request | OpensearchDomainReplicationSwitchover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SwitchoverReplicationResponse, SwitchoverReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use this operation for planned role changes, such as testing your recovery procedure or moving write traffic to another Region. Call this operation in the Region of the domain you want to promote. If the current primary is unreachable, use the FailoverReplication operation instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication.with_raw_response.switchover_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SwitchoverReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverReplicationErrorBody
```

**Async**

```python
result = await async_client.replication.with_raw_response.switchover_replication("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SwitchoverReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[OpensearchDomainReplicationSwitchover202111Request](amazon_opensearch/models/opensearch_domain_replication_switchover202111_request.py) \| [OpensearchDomainReplicationSwitchover202111RequestDict](amazon_opensearch/models/opensearch_domain_replication_switchover202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[SwitchoverReplicationResponse](amazon_opensearch/models/switchover_replication_response.py), [SwitchoverReplicationErrorBody](amazon_opensearch/errors/switchover_replication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SwitchoverReplicationResponse](amazon_opensearch/models/switchover_replication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SwitchoverReplicationErrorBody](amazon_opensearch/errors/switchover_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_opensearch/models/validation_exception.py)</code> |
| 409 | <code>[DisabledOperationException](amazon_opensearch/models/disabled_operation_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityConfig

> Source: [SecurityConfig](amazon_opensearch/apis/security_config.py)

<details>
<summary><code>def create_security_config(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSecurityConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies a security configuration for OpenSearch Serverless. For more information, see SAML authentication for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_config.with_raw_response.create_security_config(
    XAmzTargetAmazonOpenSearchServiceSecurityConfigApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityConfigErrorBody
```

**Async**

```python
result = await async_client.security_config.with_raw_response.create_security_config(
    XAmzTargetAmazonOpenSearchServiceSecurityConfigApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_security_config_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateSecurityConfigErrorBody](amazon_opensearch/errors/create_security_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSecurityConfigErrorBody](amazon_opensearch/errors/create_security_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_security_config(x_amz_target: XAmzTargetDeleteSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSecurityConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a security configuration for OpenSearch Serverless. For more information, see SAML authentication for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_config.with_raw_response.delete_security_config(
    XAmzTargetDeleteSecurityConfig.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityConfigErrorBody
```

**Async**

```python
result = await async_client.security_config.with_raw_response.delete_security_config(
    XAmzTargetDeleteSecurityConfig.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSecurityConfigOrStr](amazon_opensearch/models/enums/x_amz_target_delete_security_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteSecurityConfigErrorBody](amazon_opensearch/errors/delete_security_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSecurityConfigErrorBody](amazon_opensearch/errors/delete_security_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_security_config(x_amz_target: XAmzTargetGetSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSecurityConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an OpenSearch Serverless security configuration. For more information, see SAML authentication for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_config.with_raw_response.get_security_config(
    XAmzTargetGetSecurityConfig.OPEN_SEARCH_SERVERLESS_GET_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSecurityConfigErrorBody
```

**Async**

```python
result = await async_client.security_config.with_raw_response.get_security_config(
    XAmzTargetGetSecurityConfig.OPEN_SEARCH_SERVERLESS_GET_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSecurityConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSecurityConfigOrStr](amazon_opensearch/models/enums/x_amz_target_get_security_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetSecurityConfigErrorBody](amazon_opensearch/errors/get_security_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSecurityConfigErrorBody](amazon_opensearch/errors/get_security_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_security_configs(x_amz_target: XAmzTargetListSecurityConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSecurityConfigsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about configured OpenSearch Serverless security configurations. For more information, see SAML authentication for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_config.with_raw_response.list_security_configs(
    XAmzTargetListSecurityConfigs.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_CONFIGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityConfigsErrorBody
```

**Async**

```python
result = await async_client.security_config.with_raw_response.list_security_configs(
    XAmzTargetListSecurityConfigs.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_CONFIGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityConfigsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSecurityConfigsOrStr](amazon_opensearch/models/enums/x_amz_target_list_security_configs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListSecurityConfigsErrorBody](amazon_opensearch/errors/list_security_configs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSecurityConfigsErrorBody](amazon_opensearch/errors/list_security_configs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_security_config(x_amz_target: XAmzTargetUpdateSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSecurityConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a security configuration for OpenSearch Serverless. For more information, see SAML authentication for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_config.with_raw_response.update_security_config(
    XAmzTargetUpdateSecurityConfig.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityConfigErrorBody
```

**Async**

```python
result = await async_client.security_config.with_raw_response.update_security_config(
    XAmzTargetUpdateSecurityConfig.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSecurityConfigOrStr](amazon_opensearch/models/enums/x_amz_target_update_security_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateSecurityConfigErrorBody](amazon_opensearch/errors/update_security_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSecurityConfigErrorBody](amazon_opensearch/errors/update_security_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityPolicy

> Source: [SecurityPolicy](amazon_opensearch/apis/security_policy.py)

<details>
<summary><code>def create_security_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSecurityPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_policy.with_raw_response.create_security_policy(
    XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityPolicyErrorBody
```

**Async**

```python
result = await async_client.security_policy.with_raw_response.create_security_policy(
    XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_security_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [CreateSecurityPolicyErrorBody](amazon_opensearch/errors/create_security_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSecurityPolicyErrorBody](amazon_opensearch/errors/create_security_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_security_policy(x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSecurityPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an OpenSearch Serverless security policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_policy.with_raw_response.delete_security_policy(
    XAmzTargetDeleteSecurityPolicy.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityPolicyErrorBody
```

**Async**

```python
result = await async_client.security_policy.with_raw_response.delete_security_policy(
    XAmzTargetDeleteSecurityPolicy.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSecurityPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_delete_security_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [DeleteSecurityPolicyErrorBody](amazon_opensearch/errors/delete_security_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSecurityPolicyErrorBody](amazon_opensearch/errors/delete_security_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_security_policy(x_amz_target: XAmzTargetGetSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSecurityPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a configured OpenSearch Serverless security policy. For more information, see Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_policy.with_raw_response.get_security_policy(
    XAmzTargetGetSecurityPolicy.OPEN_SEARCH_SERVERLESS_GET_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSecurityPolicyErrorBody
```

**Async**

```python
result = await async_client.security_policy.with_raw_response.get_security_policy(
    XAmzTargetGetSecurityPolicy.OPEN_SEARCH_SERVERLESS_GET_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSecurityPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSecurityPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_get_security_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [GetSecurityPolicyErrorBody](amazon_opensearch/errors/get_security_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSecurityPolicyErrorBody](amazon_opensearch/errors/get_security_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_security_policies(x_amz_target: XAmzTargetListSecurityPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSecurityPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about configured OpenSearch Serverless security policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_policy.with_raw_response.list_security_policies(
    XAmzTargetListSecurityPolicies.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityPoliciesErrorBody
```

**Async**

```python
result = await async_client.security_policy.with_raw_response.list_security_policies(
    XAmzTargetListSecurityPolicies.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSecurityPoliciesOrStr](amazon_opensearch/models/enums/x_amz_target_list_security_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListSecurityPoliciesErrorBody](amazon_opensearch/errors/list_security_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSecurityPoliciesErrorBody](amazon_opensearch/errors/list_security_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_security_policy(x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSecurityPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an OpenSearch Serverless security policy. For more information, see Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_policy.with_raw_response.update_security_policy(
    XAmzTargetUpdateSecurityPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityPolicyErrorBody
```

**Async**

```python
result = await async_client.security_policy.with_raw_response.update_security_policy(
    XAmzTargetUpdateSecurityPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSecurityPolicyOrStr](amazon_opensearch/models/enums/x_amz_target_update_security_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [UpdateSecurityPolicyErrorBody](amazon_opensearch/errors/update_security_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSecurityPolicyErrorBody](amazon_opensearch/errors/update_security_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404, 409, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_opensearch/apis/tags.py)

<details>
<summary><code>def add_tags(*, body: Tags202111Request | Tags202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, AddTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. Tags are a set of case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more information, see Tagging Amazon OpenSearch Service resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.add_tags()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.add_tags()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Tags202111Request](amazon_opensearch/models/tags202111_request.py) \| [Tags202111RequestDict](amazon_opensearch/models/tags202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [AddTagsErrorBody](amazon_opensearch/errors/add_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[AddTagsErrorBody](amazon_opensearch/errors/add_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[LimitExceededException](amazon_opensearch/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_tags1(*, body: Tags201511Request | Tags201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, AddTags1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An Elasticsearch domain may have up to 10 tags. See Tagging Amazon Elasticsearch Service Domains for more information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.add_tags1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTags1ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.add_tags1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTags1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Tags201511Request](amazon_opensearch/models/tags201511_request.py) \| [Tags201511RequestDict](amazon_opensearch/models/tags201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [AddTags1ErrorBody](amazon_opensearch/errors/add_tags1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[AddTags1ErrorBody](amazon_opensearch/errors/add_tags1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[LimitExceededException](amazon_opensearch/models/limit_exceeded_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsResponse, ListTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more information, see Tagging Amazon OpenSearch Service resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | Amazon Resource Name (ARN) for the domain, data source, or application to view tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[ListTagsResponse](amazon_opensearch/models/list_tags_response.py), [ListTagsErrorBody](amazon_opensearch/errors/list_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsResponse](amazon_opensearch/models/list_tags_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsErrorBody](amazon_opensearch/errors/list_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags1(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EsListTagsResponse, ListTags1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all tags for the given Elasticsearch domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTags1ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EsListTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTags1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | Specify the ARN for the Elasticsearch domain to which the tags are attached that you want to view. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;[EsListTagsResponse](amazon_opensearch/models/es_list_tags_response.py), [ListTags1ErrorBody](amazon_opensearch/errors/list_tags1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EsListTagsResponse](amazon_opensearch/models/es_list_tags_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTags1ErrorBody](amazon_opensearch/errors/list_tags1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 409 | <code>[ResourceNotFoundException](amazon_opensearch/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource2(x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the tags for an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch Serverless collections.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource2(
    XAmzTargetAmazonOpenSearchServiceTagsApi.OPEN_SEARCH_SERVERLESS_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource2(
    XAmzTargetAmazonOpenSearchServiceTagsApi.OPEN_SEARCH_SERVERLESS_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonOpenSearchServiceTagsApiOrStr](amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;None, [ListTagsForResource2ErrorBody](amazon_opensearch/errors/list_tags_for_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResource2ErrorBody](amazon_opensearch/errors/list_tags_for_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_opensearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagsRemoval

> Source: [TagsRemoval](amazon_opensearch/apis/tags_removal.py)

<details>
<summary><code>def remove_tags(*, body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RemoveTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For more information, see Tagging Amazon OpenSearch Service resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_removal.with_raw_response.remove_tags()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

**Async**

```python
result = await async_client.tags_removal.with_raw_response.remove_tags()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagsRemoval202111Request](amazon_opensearch/models/tags_removal202111_request.py) \| [TagsRemoval202111RequestDict](amazon_opensearch/models/tags_removal202111_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [RemoveTagsErrorBody](amazon_opensearch/errors/remove_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RemoveTagsErrorBody](amazon_opensearch/errors/remove_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags1(*, body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RemoveTags1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified set of tags from the specified Elasticsearch domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_removal.with_raw_response.remove_tags1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTags1ErrorBody
```

**Async**

```python
result = await async_client.tags_removal.with_raw_response.remove_tags1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTags1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagsRemoval201511Request](amazon_opensearch/models/tags_removal201511_request.py) \| [TagsRemoval201511RequestDict](amazon_opensearch/models/tags_removal201511_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_opensearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_opensearch/core/results.py)&#91;str, [RemoveTags1ErrorBody](amazon_opensearch/errors/remove_tags1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RemoveTags1ErrorBody](amazon_opensearch/errors/remove_tags1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BaseExceptionModel](amazon_opensearch/models/base_exception_model.py)</code> |
| 500 | <code>[InternalException](amazon_opensearch/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_opensearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

