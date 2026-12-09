# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonOpensearchClient](amazon_opensearch/client.py)

## AccessPolicy

> Source: [AccessPolicy](amazon_opensearch/apis/access_policy.py)

<details>
<summary><code>def create_access_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy.create_access_policy(XAmzTarget.OPEN_SEARCH_SERVERLESS_CREATE_ACCESS_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccessPolicyErrorBody
```

**Async**

```python
try:
    await async_client.access_policy.create_access_policy(XAmzTarget.OPEN_SEARCH_SERVERLESS_CREATE_ACCESS_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccessPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateAccessPolicyErrorBody](amazon_opensearch/errors/create_access_policy_error.py)&#93;</code>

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
<summary><code>def delete_access_policy(x_amz_target: XAmzTargetDeleteAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy.delete_access_policy(XAmzTargetDeleteAccessPolicy.OPEN_SEARCH_SERVERLESS_DELETE_ACCESS_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyErrorBody
```

**Async**

```python
try:
    await async_client.access_policy.delete_access_policy(
        XAmzTargetDeleteAccessPolicy.OPEN_SEARCH_SERVERLESS_DELETE_ACCESS_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccessPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteAccessPolicyErrorBody](amazon_opensearch/errors/delete_access_policy_error.py)&#93;</code>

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
<summary><code>def get_access_policy(x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy.get_access_policy(XAmzTargetGetAccessPolicy.OPEN_SEARCH_SERVERLESS_GET_ACCESS_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyErrorBody
```

**Async**

```python
try:
    await async_client.access_policy.get_access_policy(
        XAmzTargetGetAccessPolicy.OPEN_SEARCH_SERVERLESS_GET_ACCESS_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccessPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetAccessPolicyErrorBody](amazon_opensearch/errors/get_access_policy_error.py)&#93;</code>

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
<summary><code>def list_access_policies(x_amz_target: XAmzTargetListAccessPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy.list_access_policies(XAmzTargetListAccessPolicies.OPEN_SEARCH_SERVERLESS_LIST_ACCESS_POLICIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPoliciesErrorBody
```

**Async**

```python
try:
    await async_client.access_policy.list_access_policies(
        XAmzTargetListAccessPolicies.OPEN_SEARCH_SERVERLESS_LIST_ACCESS_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccessPoliciesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListAccessPoliciesErrorBody](amazon_opensearch/errors/list_access_policies_error.py)&#93;</code>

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
<summary><code>def update_access_policy(x_amz_target: XAmzTargetUpdateAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.access_policy.update_access_policy(XAmzTargetUpdateAccessPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_ACCESS_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccessPolicyErrorBody
```

**Async**

```python
try:
    await async_client.access_policy.update_access_policy(
        XAmzTargetUpdateAccessPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_ACCESS_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccessPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateAccessPolicyErrorBody](amazon_opensearch/errors/update_access_policy_error.py)&#93;</code>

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
<summary><code>def deregister_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeregisterCapabilityResponse</code></summary>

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
try:
    response = client.capability.deregister_capability("some example string", "some example string")
    # TODO: Handle 'response' of type DeregisterCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterCapabilityErrorBody
```

**Async**

```python
try:
    response = await async_client.capability.deregister_capability("some example string", "some example string")
    # TODO: Handle 'response' of type DeregisterCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterCapabilityErrorBody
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

**OnSuccess**: <code>[DeregisterCapabilityResponse](amazon_opensearch/models/deregister_capability_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeregisterCapabilityErrorBody](amazon_opensearch/errors/deregister_capability_error.py)&#93;</code>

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
<summary><code>def get_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetCapabilityResponse</code></summary>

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
try:
    response = client.capability.get_capability("some example string", "some example string")
    # TODO: Handle 'response' of type GetCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapabilityErrorBody
```

**Async**

```python
try:
    response = await async_client.capability.get_capability("some example string", "some example string")
    # TODO: Handle 'response' of type GetCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapabilityErrorBody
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

**OnSuccess**: <code>[GetCapabilityResponse](amazon_opensearch/models/get_capability_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetCapabilityErrorBody](amazon_opensearch/errors/get_capability_error.py)&#93;</code>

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
<summary><code>def register_capability(application_id: str, *, body: OpensearchApplicationCapabilityRegister202111Request | OpensearchApplicationCapabilityRegister202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterCapabilityResponse</code></summary>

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
try:
    response = client.capability.register_capability("some example string")
    # TODO: Handle 'response' of type RegisterCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterCapabilityErrorBody
```

**Async**

```python
try:
    response = await async_client.capability.register_capability("some example string")
    # TODO: Handle 'response' of type RegisterCapabilityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterCapabilityErrorBody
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

**OnSuccess**: <code>[RegisterCapabilityResponse](amazon_opensearch/models/register_capability_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RegisterCapabilityErrorBody](amazon_opensearch/errors/register_capability_error.py)&#93;</code>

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
<summary><code>def batch_get_collection(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection.batch_get_collection(
        XAmzTargetAmazonOpenSearchServiceCollectionApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollectionErrorBody
```

**Async**

```python
try:
    await async_client.collection.batch_get_collection(
        XAmzTargetAmazonOpenSearchServiceCollectionApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[BatchGetCollectionErrorBody](amazon_opensearch/errors/batch_get_collection_error.py)&#93;</code>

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
<summary><code>def create_collection(x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection.create_collection(XAmzTargetCreateCollection.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollectionErrorBody
```

**Async**

```python
try:
    await async_client.collection.create_collection(XAmzTargetCreateCollection.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateCollectionErrorBody](amazon_opensearch/errors/create_collection_error.py)&#93;</code>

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
<summary><code>def delete_collection(x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection.delete_collection(XAmzTargetDeleteCollection.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollectionErrorBody
```

**Async**

```python
try:
    await async_client.collection.delete_collection(XAmzTargetDeleteCollection.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteCollectionErrorBody](amazon_opensearch/errors/delete_collection_error.py)&#93;</code>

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
<summary><code>def list_collections(x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection.list_collections(XAmzTargetListCollections.OPEN_SEARCH_SERVERLESS_LIST_COLLECTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollectionsErrorBody
```

**Async**

```python
try:
    await async_client.collection.list_collections(XAmzTargetListCollections.OPEN_SEARCH_SERVERLESS_LIST_COLLECTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollectionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListCollectionsErrorBody](amazon_opensearch/errors/list_collections_error.py)&#93;</code>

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
<summary><code>def update_collection(x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection.update_collection(XAmzTargetUpdateCollection.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollectionErrorBody
```

**Async**

```python
try:
    await async_client.collection.update_collection(XAmzTargetUpdateCollection.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateCollectionErrorBody](amazon_opensearch/errors/update_collection_error.py)&#93;</code>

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
<summary><code>def batch_get_collection_group(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection_group.batch_get_collection_group(
        XAmzTargetAmazonOpenSearchServiceCollectionGroupApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollectionGroupErrorBody
```

**Async**

```python
try:
    await async_client.collection_group.batch_get_collection_group(
        XAmzTargetAmazonOpenSearchServiceCollectionGroupApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCollectionGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[BatchGetCollectionGroupErrorBody](amazon_opensearch/errors/batch_get_collection_group_error.py)&#93;</code>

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
<summary><code>def create_collection_group(x_amz_target: XAmzTargetCreateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection_group.create_collection_group(
        XAmzTargetCreateCollectionGroup.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollectionGroupErrorBody
```

**Async**

```python
try:
    await async_client.collection_group.create_collection_group(
        XAmzTargetCreateCollectionGroup.OPEN_SEARCH_SERVERLESS_CREATE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCollectionGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateCollectionGroupErrorBody](amazon_opensearch/errors/create_collection_group_error.py)&#93;</code>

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
<summary><code>def delete_collection_group(x_amz_target: XAmzTargetDeleteCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection_group.delete_collection_group(
        XAmzTargetDeleteCollectionGroup.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollectionGroupErrorBody
```

**Async**

```python
try:
    await async_client.collection_group.delete_collection_group(
        XAmzTargetDeleteCollectionGroup.OPEN_SEARCH_SERVERLESS_DELETE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCollectionGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteCollectionGroupErrorBody](amazon_opensearch/errors/delete_collection_group_error.py)&#93;</code>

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
<summary><code>def list_collection_groups(x_amz_target: XAmzTargetListCollectionGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection_group.list_collection_groups(
        XAmzTargetListCollectionGroups.OPEN_SEARCH_SERVERLESS_LIST_COLLECTION_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollectionGroupsErrorBody
```

**Async**

```python
try:
    await async_client.collection_group.list_collection_groups(
        XAmzTargetListCollectionGroups.OPEN_SEARCH_SERVERLESS_LIST_COLLECTION_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCollectionGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListCollectionGroupsErrorBody](amazon_opensearch/errors/list_collection_groups_error.py)&#93;</code>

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
<summary><code>def update_collection_group(x_amz_target: XAmzTargetUpdateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.collection_group.update_collection_group(
        XAmzTargetUpdateCollectionGroup.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollectionGroupErrorBody
```

**Async**

```python
try:
    await async_client.collection_group.update_collection_group(
        XAmzTargetUpdateCollectionGroup.OPEN_SEARCH_SERVERLESS_UPDATE_COLLECTION_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCollectionGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateCollectionGroupErrorBody](amazon_opensearch/errors/update_collection_group_error.py)&#93;</code>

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
<summary><code>def cancel_domain_config_change(domain_name: str, *, body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelDomainConfigChangeResponse</code></summary>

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
try:
    response = client.config.cancel_domain_config_change("some example string")
    # TODO: Handle 'response' of type CancelDomainConfigChangeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelDomainConfigChangeErrorBody
```

**Async**

```python
try:
    response = await async_client.config.cancel_domain_config_change("some example string")
    # TODO: Handle 'response' of type CancelDomainConfigChangeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelDomainConfigChangeErrorBody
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

**OnSuccess**: <code>[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CancelDomainConfigChangeErrorBody](amazon_opensearch/errors/cancel_domain_config_change_error.py)&#93;</code>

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
<summary><code>def cancel_domain_config_change1(domain_name: str, *, body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelDomainConfigChangeResponse</code></summary>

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
try:
    response = client.config.cancel_domain_config_change1("some example string")
    # TODO: Handle 'response' of type CancelDomainConfigChangeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelDomainConfigChange1ErrorBody
```

**Async**

```python
try:
    response = await async_client.config.cancel_domain_config_change1("some example string")
    # TODO: Handle 'response' of type CancelDomainConfigChangeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelDomainConfigChange1ErrorBody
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

**OnSuccess**: <code>[CancelDomainConfigChangeResponse](amazon_opensearch/models/cancel_domain_config_change_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CancelDomainConfigChange1ErrorBody](amazon_opensearch/errors/cancel_domain_config_change1_error.py)&#93;</code>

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
<summary><code>def describe_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainConfigResponse</code></summary>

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
try:
    response = client.config.describe_domain_config("some example string")
    # TODO: Handle 'response' of type DescribeDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.describe_domain_config("some example string")
    # TODO: Handle 'response' of type DescribeDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainConfigErrorBody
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

**OnSuccess**: <code>[DescribeDomainConfigResponse](amazon_opensearch/models/describe_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainConfigErrorBody](amazon_opensearch/errors/describe_domain_config_error.py)&#93;</code>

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
<summary><code>def describe_elasticsearch_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeElasticsearchDomainConfigResponse</code></summary>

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
try:
    response = client.config.describe_elasticsearch_domain_config("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.describe_elasticsearch_domain_config("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainConfigErrorBody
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

**OnSuccess**: <code>[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config_error.py)&#93;</code>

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
<summary><code>def update_domain_config(domain_name: str, *, body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDomainConfigResponse</code></summary>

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
try:
    response = client.config.update_domain_config("some example string")
    # TODO: Handle 'response' of type UpdateDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.update_domain_config("some example string")
    # TODO: Handle 'response' of type UpdateDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDomainConfigErrorBody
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

**OnSuccess**: <code>[UpdateDomainConfigResponse](amazon_opensearch/models/update_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateDomainConfigErrorBody](amazon_opensearch/errors/update_domain_config_error.py)&#93;</code>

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
<summary><code>def update_elasticsearch_domain_config(domain_name: str, *, body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateElasticsearchDomainConfigResponse</code></summary>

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
try:
    response = client.config.update_elasticsearch_domain_config("some example string")
    # TODO: Handle 'response' of type UpdateElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateElasticsearchDomainConfigErrorBody
```

**Async**

```python
try:
    response = await async_client.config.update_elasticsearch_domain_config("some example string")
    # TODO: Handle 'response' of type UpdateElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateElasticsearchDomainConfigErrorBody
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

**OnSuccess**: <code>[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateElasticsearchDomainConfigErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config_error.py)&#93;</code>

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
<summary><code>def add_data_source(domain_name: str, *, body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddDataSourceResponse</code></summary>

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
try:
    response = client.data_source_api.add_data_source("some example string")
    # TODO: Handle 'response' of type AddDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.data_source_api.add_data_source("some example string")
    # TODO: Handle 'response' of type AddDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDataSourceErrorBody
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

**OnSuccess**: <code>[AddDataSourceResponse](amazon_opensearch/models/add_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AddDataSourceErrorBody](amazon_opensearch/errors/add_data_source_error.py)&#93;</code>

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
<summary><code>def delete_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDataSourceResponse</code></summary>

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
try:
    response = client.data_source_api.delete_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.data_source_api.delete_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDataSourceErrorBody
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

**OnSuccess**: <code>[DeleteDataSourceResponse](amazon_opensearch/models/delete_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteDataSourceErrorBody](amazon_opensearch/errors/delete_data_source_error.py)&#93;</code>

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
<summary><code>def get_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDataSourceResponse</code></summary>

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
try:
    response = client.data_source_api.get_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type GetDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.data_source_api.get_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type GetDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataSourceErrorBody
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

**OnSuccess**: <code>[GetDataSourceResponse](amazon_opensearch/models/get_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetDataSourceErrorBody](amazon_opensearch/errors/get_data_source_error.py)&#93;</code>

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
<summary><code>def list_data_sources(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ListDataSourcesResponse</code></summary>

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
try:
    response = client.data_source_api.list_data_sources("some example string")
    # TODO: Handle 'response' of type ListDataSourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataSourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.data_source_api.list_data_sources("some example string")
    # TODO: Handle 'response' of type ListDataSourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataSourcesErrorBody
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

**OnSuccess**: <code>[ListDataSourcesResponse](amazon_opensearch/models/list_data_sources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDataSourcesErrorBody](amazon_opensearch/errors/list_data_sources_error.py)&#93;</code>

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
<summary><code>def update_data_source(domain_name: str, name: str, *, body: OpensearchDomainDataSource202111RequestUpdateDataSource | OpensearchDomainDataSource202111RequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDataSourceResponse</code></summary>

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
try:
    response = client.data_source_api.update_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.data_source_api.update_data_source("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDataSourceErrorBody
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

**OnSuccess**: <code>[UpdateDataSourceResponse](amazon_opensearch/models/update_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateDataSourceErrorBody](amazon_opensearch/errors/update_data_source_error.py)&#93;</code>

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
<summary><code>def list_domain_names(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainNamesResponse</code></summary>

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
try:
    response = client.domain.list_domain_names()
    # TODO: Handle 'response' of type ListDomainNamesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainNamesErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_domain_names()
    # TODO: Handle 'response' of type ListDomainNamesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainNamesErrorBody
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

**OnSuccess**: <code>[ListDomainNamesResponse](amazon_opensearch/models/list_domain_names_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainNamesErrorBody](amazon_opensearch/errors/list_domain_names_error.py)&#93;</code>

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
<summary><code>def list_domain_names1(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListDomainNamesResponse</code></summary>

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
try:
    response = client.domain.list_domain_names1()
    # TODO: Handle 'response' of type EsListDomainNamesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainNames1ErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_domain_names1()
    # TODO: Handle 'response' of type EsListDomainNamesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainNames1ErrorBody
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

**OnSuccess**: <code>[EsListDomainNamesResponse](amazon_opensearch/models/es_list_domain_names_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainNames1ErrorBody](amazon_opensearch/errors/list_domain_names1_error.py)&#93;</code>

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
<summary><code>def list_domains_for_package(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainsForPackageResponse</code></summary>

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
try:
    response = client.domain.list_domains_for_package("some example string")
    # TODO: Handle 'response' of type ListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackageErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_domains_for_package("some example string")
    # TODO: Handle 'response' of type ListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackageErrorBody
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

**OnSuccess**: <code>[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainsForPackageErrorBody](amazon_opensearch/errors/list_domains_for_package_error.py)&#93;</code>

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
<summary><code>def list_domains_for_package1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListDomainsForPackageResponse</code></summary>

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
try:
    response = client.domain.list_domains_for_package1("some example string")
    # TODO: Handle 'response' of type EsListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage1ErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_domains_for_package1("some example string")
    # TODO: Handle 'response' of type EsListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage1ErrorBody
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

**OnSuccess**: <code>[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainsForPackage1ErrorBody](amazon_opensearch/errors/list_domains_for_package1_error.py)&#93;</code>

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
<summary><code>def list_packages_for_domain(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackagesForDomainResponse</code></summary>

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
try:
    response = client.domain.list_packages_for_domain("some example string")
    # TODO: Handle 'response' of type ListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_packages_for_domain("some example string")
    # TODO: Handle 'response' of type ListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomainErrorBody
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

**OnSuccess**: <code>[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPackagesForDomainErrorBody](amazon_opensearch/errors/list_packages_for_domain_error.py)&#93;</code>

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
<summary><code>def list_packages_for_domain1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListPackagesForDomainResponse</code></summary>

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
try:
    response = client.domain.list_packages_for_domain1("some example string")
    # TODO: Handle 'response' of type EsListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain1ErrorBody
```

**Async**

```python
try:
    response = await async_client.domain.list_packages_for_domain1("some example string")
    # TODO: Handle 'response' of type EsListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain1ErrorBody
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

**OnSuccess**: <code>[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPackagesForDomain1ErrorBody](amazon_opensearch/errors/list_packages_for_domain1_error.py)&#93;</code>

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
<summary><code>def accept_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AcceptInboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.es.accept_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type AcceptInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.es.accept_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type AcceptInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundCrossClusterSearchConnectionErrorBody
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

**OnSuccess**: <code>[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AcceptInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection_error.py)&#93;</code>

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
<summary><code>def authorize_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainAuthorizeVpcEndpointAccess202111Request | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AuthorizeVpcEndpointAccessResponse</code></summary>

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
try:
    response = client.es.authorize_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type AuthorizeVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AuthorizeVpcEndpointAccessErrorBody
```

**Async**

```python
try:
    response = await async_client.es.authorize_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type AuthorizeVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AuthorizeVpcEndpointAccessErrorBody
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

**OnSuccess**: <code>[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AuthorizeVpcEndpointAccessErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access_error.py)&#93;</code>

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
<summary><code>def authorize_vpc_endpoint_access1(domain_name: str, *, body: EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AuthorizeVpcEndpointAccessResponse</code></summary>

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
try:
    response = client.es.authorize_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type AuthorizeVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AuthorizeVpcEndpointAccess1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.authorize_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type AuthorizeVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AuthorizeVpcEndpointAccess1ErrorBody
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

**OnSuccess**: <code>[AuthorizeVpcEndpointAccessResponse](amazon_opensearch/models/authorize_vpc_endpoint_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AuthorizeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/authorize_vpc_endpoint_access1_error.py)&#93;</code>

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
<summary><code>def cancel_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelElasticsearchServiceSoftwareUpdateResponse</code></summary>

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
try:
    response = client.es.cancel_elasticsearch_service_software_update()
    # TODO: Handle 'response' of type CancelElasticsearchServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelElasticsearchServiceSoftwareUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.es.cancel_elasticsearch_service_software_update()
    # TODO: Handle 'response' of type CancelElasticsearchServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelElasticsearchServiceSoftwareUpdateErrorBody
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

**OnSuccess**: <code>[CancelElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_elasticsearch_service_software_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CancelElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_elasticsearch_service_software_update_error.py)&#93;</code>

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
<summary><code>def create_elasticsearch_domain(*, body: EsDomain201511Request | EsDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateElasticsearchDomainResponse</code></summary>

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
try:
    response = client.es.create_elasticsearch_domain()
    # TODO: Handle 'response' of type CreateElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateElasticsearchDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.es.create_elasticsearch_domain()
    # TODO: Handle 'response' of type CreateElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateElasticsearchDomainErrorBody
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

**OnSuccess**: <code>[CreateElasticsearchDomainResponse](amazon_opensearch/models/create_elasticsearch_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateElasticsearchDomainErrorBody](amazon_opensearch/errors/create_elasticsearch_domain_error.py)&#93;</code>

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
<summary><code>def create_outbound_cross_cluster_search_connection(*, body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateOutboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.es.create_outbound_cross_cluster_search_connection()
    # TODO: Handle 'response' of type CreateOutboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOutboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.es.create_outbound_cross_cluster_search_connection()
    # TODO: Handle 'response' of type CreateOutboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOutboundCrossClusterSearchConnectionErrorBody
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

**OnSuccess**: <code>[CreateOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/create_outbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/create_outbound_cross_cluster_search_connection_error.py)&#93;</code>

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
<summary><code>def create_vpc_endpoint(*, body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateVpcEndpointResponse</code></summary>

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
try:
    response = client.es.create_vpc_endpoint()
    # TODO: Handle 'response' of type CreateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.es.create_vpc_endpoint()
    # TODO: Handle 'response' of type CreateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcEndpointErrorBody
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

**OnSuccess**: <code>[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateVpcEndpointErrorBody](amazon_opensearch/errors/create_vpc_endpoint_error.py)&#93;</code>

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
<summary><code>def delete_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteElasticsearchDomainResponse</code></summary>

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
try:
    response = client.es.delete_elasticsearch_domain("some example string")
    # TODO: Handle 'response' of type DeleteElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteElasticsearchDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.es.delete_elasticsearch_domain("some example string")
    # TODO: Handle 'response' of type DeleteElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteElasticsearchDomainErrorBody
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

**OnSuccess**: <code>[DeleteElasticsearchDomainResponse](amazon_opensearch/models/delete_elasticsearch_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteElasticsearchDomainErrorBody](amazon_opensearch/errors/delete_elasticsearch_domain_error.py)&#93;</code>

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
<summary><code>def delete_elasticsearch_service_role(*, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.es.delete_elasticsearch_service_role()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteElasticsearchServiceRoleErrorBody
```

**Async**

```python
try:
    response = await async_client.es.delete_elasticsearch_service_role()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteElasticsearchServiceRoleErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteElasticsearchServiceRoleErrorBody](amazon_opensearch/errors/delete_elasticsearch_service_role_error.py)&#93;</code>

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
<summary><code>def delete_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteInboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.es.delete_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type DeleteInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.es.delete_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type DeleteInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInboundCrossClusterSearchConnectionErrorBody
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

**OnSuccess**: <code>[DeleteInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_inbound_cross_cluster_search_connection_error.py)&#93;</code>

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
<summary><code>def delete_outbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteOutboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.es.delete_outbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type DeleteOutboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteOutboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.es.delete_outbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type DeleteOutboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteOutboundCrossClusterSearchConnectionErrorBody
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

**OnSuccess**: <code>[DeleteOutboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/delete_outbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteOutboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/delete_outbound_cross_cluster_search_connection_error.py)&#93;</code>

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
<summary><code>def delete_vpc_endpoint(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteVpcEndpointResponse</code></summary>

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
try:
    response = client.es.delete_vpc_endpoint("some example string")
    # TODO: Handle 'response' of type DeleteVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpcEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.es.delete_vpc_endpoint("some example string")
    # TODO: Handle 'response' of type DeleteVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpcEndpointErrorBody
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

**OnSuccess**: <code>[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteVpcEndpointErrorBody](amazon_opensearch/errors/delete_vpc_endpoint_error.py)&#93;</code>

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
<summary><code>def describe_domain_auto_tunes(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainAutoTunesResponse</code></summary>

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
try:
    response = client.es.describe_domain_auto_tunes("some example string")
    # TODO: Handle 'response' of type DescribeDomainAutoTunesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainAutoTunesErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_domain_auto_tunes("some example string")
    # TODO: Handle 'response' of type DescribeDomainAutoTunesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainAutoTunesErrorBody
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

**OnSuccess**: <code>[DescribeDomainAutoTunesResponse](amazon_opensearch/models/describe_domain_auto_tunes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainAutoTunesErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes_error.py)&#93;</code>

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
<summary><code>def describe_domain_auto_tunes1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsDescribeDomainAutoTunesResponse</code></summary>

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
try:
    response = client.es.describe_domain_auto_tunes1("some example string")
    # TODO: Handle 'response' of type EsDescribeDomainAutoTunesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainAutoTunes1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_domain_auto_tunes1("some example string")
    # TODO: Handle 'response' of type EsDescribeDomainAutoTunesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainAutoTunes1ErrorBody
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

**OnSuccess**: <code>[EsDescribeDomainAutoTunesResponse](amazon_opensearch/models/es_describe_domain_auto_tunes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainAutoTunes1ErrorBody](amazon_opensearch/errors/describe_domain_auto_tunes1_error.py)&#93;</code>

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
<summary><code>def describe_domain_change_progress(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainChangeProgressResponse</code></summary>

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
try:
    response = client.es.describe_domain_change_progress("some example string")
    # TODO: Handle 'response' of type DescribeDomainChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainChangeProgressErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_domain_change_progress("some example string")
    # TODO: Handle 'response' of type DescribeDomainChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainChangeProgressErrorBody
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

**OnSuccess**: <code>[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainChangeProgressErrorBody](amazon_opensearch/errors/describe_domain_change_progress_error.py)&#93;</code>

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
<summary><code>def describe_domain_change_progress1(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainChangeProgressResponse</code></summary>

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
try:
    response = client.es.describe_domain_change_progress1("some example string")
    # TODO: Handle 'response' of type DescribeDomainChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainChangeProgress1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_domain_change_progress1("some example string")
    # TODO: Handle 'response' of type DescribeDomainChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainChangeProgress1ErrorBody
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

**OnSuccess**: <code>[DescribeDomainChangeProgressResponse](amazon_opensearch/models/describe_domain_change_progress_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainChangeProgress1ErrorBody](amazon_opensearch/errors/describe_domain_change_progress1_error.py)&#93;</code>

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
<summary><code>def describe_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeElasticsearchDomainResponse</code></summary>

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
try:
    response = client.es.describe_elasticsearch_domain("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_elasticsearch_domain("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainErrorBody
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

**OnSuccess**: <code>[DescribeElasticsearchDomainResponse](amazon_opensearch/models/describe_elasticsearch_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeElasticsearchDomainErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_error.py)&#93;</code>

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
<summary><code>def describe_elasticsearch_domain_config2(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeElasticsearchDomainConfigResponse</code></summary>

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
try:
    response = client.es.describe_elasticsearch_domain_config2("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainConfig2ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_elasticsearch_domain_config2("some example string")
    # TODO: Handle 'response' of type DescribeElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainConfig2ErrorBody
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

**OnSuccess**: <code>[DescribeElasticsearchDomainConfigResponse](amazon_opensearch/models/describe_elasticsearch_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/describe_elasticsearch_domain_config2_error.py)&#93;</code>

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
<summary><code>def describe_elasticsearch_domains(*, body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeElasticsearchDomainsResponse</code></summary>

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
try:
    response = client.es.describe_elasticsearch_domains()
    # TODO: Handle 'response' of type DescribeElasticsearchDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_elasticsearch_domains()
    # TODO: Handle 'response' of type DescribeElasticsearchDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchDomainsErrorBody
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

**OnSuccess**: <code>[DescribeElasticsearchDomainsResponse](amazon_opensearch/models/describe_elasticsearch_domains_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeElasticsearchDomainsErrorBody](amazon_opensearch/errors/describe_elasticsearch_domains_error.py)&#93;</code>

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
<summary><code>def describe_elasticsearch_instance_type_limits(instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr, elasticsearch_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeElasticsearchInstanceTypeLimitsResponse</code></summary>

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
try:
    response = client.es.describe_elasticsearch_instance_type_limits(
        InstanceTypeDescribeElasticsearchInstanceTypeLimits.M3_MEDIUM_ELASTICSEARCH, "some example string"
    )
    # TODO: Handle 'response' of type DescribeElasticsearchInstanceTypeLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchInstanceTypeLimitsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_elasticsearch_instance_type_limits(
        InstanceTypeDescribeElasticsearchInstanceTypeLimits.M3_MEDIUM_ELASTICSEARCH, "some example string"
    )
    # TODO: Handle 'response' of type DescribeElasticsearchInstanceTypeLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeElasticsearchInstanceTypeLimitsErrorBody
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

**OnSuccess**: <code>[DescribeElasticsearchInstanceTypeLimitsResponse](amazon_opensearch/models/describe_elasticsearch_instance_type_limits_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeElasticsearchInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_elasticsearch_instance_type_limits_error.py)&#93;</code>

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
<summary><code>def describe_inbound_cross_cluster_search_connections(*, body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeInboundCrossClusterSearchConnectionsResponse</code></summary>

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
try:
    response = client.es.describe_inbound_cross_cluster_search_connections()
    # TODO: Handle 'response' of type DescribeInboundCrossClusterSearchConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInboundCrossClusterSearchConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_inbound_cross_cluster_search_connections()
    # TODO: Handle 'response' of type DescribeInboundCrossClusterSearchConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInboundCrossClusterSearchConnectionsErrorBody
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

**OnSuccess**: <code>[DescribeInboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_inbound_cross_cluster_search_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeInboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_cross_cluster_search_connections_error.py)&#93;</code>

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
<summary><code>def describe_outbound_cross_cluster_search_connections(*, body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeOutboundCrossClusterSearchConnectionsResponse</code></summary>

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
try:
    response = client.es.describe_outbound_cross_cluster_search_connections()
    # TODO: Handle 'response' of type DescribeOutboundCrossClusterSearchConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOutboundCrossClusterSearchConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_outbound_cross_cluster_search_connections()
    # TODO: Handle 'response' of type DescribeOutboundCrossClusterSearchConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOutboundCrossClusterSearchConnectionsErrorBody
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

**OnSuccess**: <code>[DescribeOutboundCrossClusterSearchConnectionsResponse](amazon_opensearch/models/describe_outbound_cross_cluster_search_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeOutboundCrossClusterSearchConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_cross_cluster_search_connections_error.py)&#93;</code>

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
<summary><code>def describe_reserved_elasticsearch_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeReservedElasticsearchInstanceOfferingsResponse</code></summary>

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
try:
    response = client.es.describe_reserved_elasticsearch_instance_offerings()
    # TODO: Handle 'response' of type DescribeReservedElasticsearchInstanceOfferingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedElasticsearchInstanceOfferingsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_reserved_elasticsearch_instance_offerings()
    # TODO: Handle 'response' of type DescribeReservedElasticsearchInstanceOfferingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedElasticsearchInstanceOfferingsErrorBody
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

**OnSuccess**: <code>[DescribeReservedElasticsearchInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instance_offerings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeReservedElasticsearchInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instance_offerings_error.py)&#93;</code>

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
<summary><code>def describe_reserved_elasticsearch_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeReservedElasticsearchInstancesResponse</code></summary>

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
try:
    response = client.es.describe_reserved_elasticsearch_instances()
    # TODO: Handle 'response' of type DescribeReservedElasticsearchInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedElasticsearchInstancesErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_reserved_elasticsearch_instances()
    # TODO: Handle 'response' of type DescribeReservedElasticsearchInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedElasticsearchInstancesErrorBody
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

**OnSuccess**: <code>[DescribeReservedElasticsearchInstancesResponse](amazon_opensearch/models/describe_reserved_elasticsearch_instances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeReservedElasticsearchInstancesErrorBody](amazon_opensearch/errors/describe_reserved_elasticsearch_instances_error.py)&#93;</code>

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
<summary><code>def describe_vpc_endpoints(*, body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeVpcEndpointsResponse</code></summary>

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
try:
    response = client.es.describe_vpc_endpoints()
    # TODO: Handle 'response' of type DescribeVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVpcEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.describe_vpc_endpoints()
    # TODO: Handle 'response' of type DescribeVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVpcEndpointsErrorBody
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

**OnSuccess**: <code>[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeVpcEndpointsErrorBody](amazon_opensearch/errors/describe_vpc_endpoints_error.py)&#93;</code>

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
<summary><code>def get_compatible_elasticsearch_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCompatibleElasticsearchVersionsResponse</code></summary>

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
try:
    response = client.es.get_compatible_elasticsearch_versions()
    # TODO: Handle 'response' of type GetCompatibleElasticsearchVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompatibleElasticsearchVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.get_compatible_elasticsearch_versions()
    # TODO: Handle 'response' of type GetCompatibleElasticsearchVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompatibleElasticsearchVersionsErrorBody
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

**OnSuccess**: <code>[GetCompatibleElasticsearchVersionsResponse](amazon_opensearch/models/get_compatible_elasticsearch_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetCompatibleElasticsearchVersionsErrorBody](amazon_opensearch/errors/get_compatible_elasticsearch_versions_error.py)&#93;</code>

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
<summary><code>def get_upgrade_history(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetUpgradeHistoryResponse</code></summary>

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
try:
    response = client.es.get_upgrade_history("some example string")
    # TODO: Handle 'response' of type GetUpgradeHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.es.get_upgrade_history("some example string")
    # TODO: Handle 'response' of type GetUpgradeHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeHistoryErrorBody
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

**OnSuccess**: <code>[GetUpgradeHistoryResponse](amazon_opensearch/models/get_upgrade_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetUpgradeHistoryErrorBody](amazon_opensearch/errors/get_upgrade_history_error.py)&#93;</code>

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
<summary><code>def get_upgrade_history1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsGetUpgradeHistoryResponse</code></summary>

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
try:
    response = client.es.get_upgrade_history1("some example string")
    # TODO: Handle 'response' of type EsGetUpgradeHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeHistory1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.get_upgrade_history1("some example string")
    # TODO: Handle 'response' of type EsGetUpgradeHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeHistory1ErrorBody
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

**OnSuccess**: <code>[EsGetUpgradeHistoryResponse](amazon_opensearch/models/es_get_upgrade_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetUpgradeHistory1ErrorBody](amazon_opensearch/errors/get_upgrade_history1_error.py)&#93;</code>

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
<summary><code>def get_upgrade_status(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetUpgradeStatusResponse</code></summary>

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
try:
    response = client.es.get_upgrade_status("some example string")
    # TODO: Handle 'response' of type GetUpgradeStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.es.get_upgrade_status("some example string")
    # TODO: Handle 'response' of type GetUpgradeStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeStatusErrorBody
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

**OnSuccess**: <code>[GetUpgradeStatusResponse](amazon_opensearch/models/get_upgrade_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetUpgradeStatusErrorBody](amazon_opensearch/errors/get_upgrade_status_error.py)&#93;</code>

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
<summary><code>def get_upgrade_status1(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> EsGetUpgradeStatusResponse</code></summary>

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
try:
    response = client.es.get_upgrade_status1("some example string")
    # TODO: Handle 'response' of type EsGetUpgradeStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeStatus1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.get_upgrade_status1("some example string")
    # TODO: Handle 'response' of type EsGetUpgradeStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUpgradeStatus1ErrorBody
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

**OnSuccess**: <code>[EsGetUpgradeStatusResponse](amazon_opensearch/models/es_get_upgrade_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetUpgradeStatus1ErrorBody](amazon_opensearch/errors/get_upgrade_status1_error.py)&#93;</code>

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
<summary><code>def list_elasticsearch_instance_types(elasticsearch_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListElasticsearchInstanceTypesResponse</code></summary>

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
try:
    response = client.es.list_elasticsearch_instance_types("some example string")
    # TODO: Handle 'response' of type ListElasticsearchInstanceTypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListElasticsearchInstanceTypesErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_elasticsearch_instance_types("some example string")
    # TODO: Handle 'response' of type ListElasticsearchInstanceTypesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListElasticsearchInstanceTypesErrorBody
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

**OnSuccess**: <code>[ListElasticsearchInstanceTypesResponse](amazon_opensearch/models/list_elasticsearch_instance_types_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListElasticsearchInstanceTypesErrorBody](amazon_opensearch/errors/list_elasticsearch_instance_types_error.py)&#93;</code>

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
<summary><code>def list_elasticsearch_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListElasticsearchVersionsResponse</code></summary>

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
try:
    response = client.es.list_elasticsearch_versions()
    # TODO: Handle 'response' of type ListElasticsearchVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListElasticsearchVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_elasticsearch_versions()
    # TODO: Handle 'response' of type ListElasticsearchVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListElasticsearchVersionsErrorBody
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

**OnSuccess**: <code>[ListElasticsearchVersionsResponse](amazon_opensearch/models/list_elasticsearch_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListElasticsearchVersionsErrorBody](amazon_opensearch/errors/list_elasticsearch_versions_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoint_access(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVpcEndpointAccessResponse</code></summary>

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
try:
    response = client.es.list_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type ListVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointAccessErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type ListVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointAccessErrorBody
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

**OnSuccess**: <code>[ListVpcEndpointAccessResponse](amazon_opensearch/models/list_vpc_endpoint_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpointAccessErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoint_access1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListVpcEndpointAccessResponse</code></summary>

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
try:
    response = client.es.list_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type EsListVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointAccess1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type EsListVpcEndpointAccessResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointAccess1ErrorBody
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

**OnSuccess**: <code>[EsListVpcEndpointAccessResponse](amazon_opensearch/models/es_list_vpc_endpoint_access_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/list_vpc_endpoint_access1_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoints(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListVpcEndpointsResponse</code></summary>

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
try:
    response = client.es.list_vpc_endpoints()
    # TODO: Handle 'response' of type EsListVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_vpc_endpoints()
    # TODO: Handle 'response' of type EsListVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsErrorBody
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

**OnSuccess**: <code>[EsListVpcEndpointsResponse](amazon_opensearch/models/es_list_vpc_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpointsErrorBody](amazon_opensearch/errors/list_vpc_endpoints_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoints_for_domain(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVpcEndpointsForDomainResponse</code></summary>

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
try:
    response = client.es.list_vpc_endpoints_for_domain("some example string")
    # TODO: Handle 'response' of type ListVpcEndpointsForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsForDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_vpc_endpoints_for_domain("some example string")
    # TODO: Handle 'response' of type ListVpcEndpointsForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsForDomainErrorBody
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

**OnSuccess**: <code>[ListVpcEndpointsForDomainResponse](amazon_opensearch/models/list_vpc_endpoints_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpointsForDomainErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoints_for_domain1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListVpcEndpointsForDomainResponse</code></summary>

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
try:
    response = client.es.list_vpc_endpoints_for_domain1("some example string")
    # TODO: Handle 'response' of type EsListVpcEndpointsForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsForDomain1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.list_vpc_endpoints_for_domain1("some example string")
    # TODO: Handle 'response' of type EsListVpcEndpointsForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpointsForDomain1ErrorBody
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

**OnSuccess**: <code>[EsListVpcEndpointsForDomainResponse](amazon_opensearch/models/es_list_vpc_endpoints_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpointsForDomain1ErrorBody](amazon_opensearch/errors/list_vpc_endpoints_for_domain1_error.py)&#93;</code>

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
<summary><code>def purchase_reserved_elasticsearch_instance_offering(*, body: EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PurchaseReservedElasticsearchInstanceOfferingResponse</code></summary>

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
try:
    response = client.es.purchase_reserved_elasticsearch_instance_offering()
    # TODO: Handle 'response' of type PurchaseReservedElasticsearchInstanceOfferingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseReservedElasticsearchInstanceOfferingErrorBody
```

**Async**

```python
try:
    response = await async_client.es.purchase_reserved_elasticsearch_instance_offering()
    # TODO: Handle 'response' of type PurchaseReservedElasticsearchInstanceOfferingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseReservedElasticsearchInstanceOfferingErrorBody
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

**OnSuccess**: <code>[PurchaseReservedElasticsearchInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_elasticsearch_instance_offering_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[PurchaseReservedElasticsearchInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_elasticsearch_instance_offering_error.py)&#93;</code>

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
<summary><code>def reject_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RejectInboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.es.reject_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type RejectInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundCrossClusterSearchConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.es.reject_inbound_cross_cluster_search_connection("some example string")
    # TODO: Handle 'response' of type RejectInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundCrossClusterSearchConnectionErrorBody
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

**OnSuccess**: <code>[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RejectInboundCrossClusterSearchConnectionErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection_error.py)&#93;</code>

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
<summary><code>def revoke_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainRevokeVpcEndpointAccess202111Request | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.es.revoke_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeVpcEndpointAccessErrorBody
```

**Async**

```python
try:
    response = await async_client.es.revoke_vpc_endpoint_access("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeVpcEndpointAccessErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RevokeVpcEndpointAccessErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access_error.py)&#93;</code>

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
<summary><code>def revoke_vpc_endpoint_access1(domain_name: str, *, body: EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.es.revoke_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeVpcEndpointAccess1ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.revoke_vpc_endpoint_access1("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeVpcEndpointAccess1ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RevokeVpcEndpointAccess1ErrorBody](amazon_opensearch/errors/revoke_vpc_endpoint_access1_error.py)&#93;</code>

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
<summary><code>def start_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartElasticsearchServiceSoftwareUpdateResponse</code></summary>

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
try:
    response = client.es.start_elasticsearch_service_software_update()
    # TODO: Handle 'response' of type StartElasticsearchServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartElasticsearchServiceSoftwareUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.es.start_elasticsearch_service_software_update()
    # TODO: Handle 'response' of type StartElasticsearchServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartElasticsearchServiceSoftwareUpdateErrorBody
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

**OnSuccess**: <code>[StartElasticsearchServiceSoftwareUpdateResponse](amazon_opensearch/models/start_elasticsearch_service_software_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StartElasticsearchServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_elasticsearch_service_software_update_error.py)&#93;</code>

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
<summary><code>def update_elasticsearch_domain_config2(domain_name: str, *, body: EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateElasticsearchDomainConfigResponse</code></summary>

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
try:
    response = client.es.update_elasticsearch_domain_config2("some example string")
    # TODO: Handle 'response' of type UpdateElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateElasticsearchDomainConfig2ErrorBody
```

**Async**

```python
try:
    response = await async_client.es.update_elasticsearch_domain_config2("some example string")
    # TODO: Handle 'response' of type UpdateElasticsearchDomainConfigResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateElasticsearchDomainConfig2ErrorBody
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

**OnSuccess**: <code>[UpdateElasticsearchDomainConfigResponse](amazon_opensearch/models/update_elasticsearch_domain_config_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateElasticsearchDomainConfig2ErrorBody](amazon_opensearch/errors/update_elasticsearch_domain_config2_error.py)&#93;</code>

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
<summary><code>def update_vpc_endpoint(*, body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateVpcEndpointResponse</code></summary>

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
try:
    response = client.es.update_vpc_endpoint()
    # TODO: Handle 'response' of type UpdateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.es.update_vpc_endpoint()
    # TODO: Handle 'response' of type UpdateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcEndpointErrorBody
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

**OnSuccess**: <code>[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateVpcEndpointErrorBody](amazon_opensearch/errors/update_vpc_endpoint_error.py)&#93;</code>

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
<summary><code>def upgrade_elasticsearch_domain(*, body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpgradeElasticsearchDomainResponse</code></summary>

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
try:
    response = client.es.upgrade_elasticsearch_domain()
    # TODO: Handle 'response' of type UpgradeElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpgradeElasticsearchDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.es.upgrade_elasticsearch_domain()
    # TODO: Handle 'response' of type UpgradeElasticsearchDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpgradeElasticsearchDomainErrorBody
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

**OnSuccess**: <code>[UpgradeElasticsearchDomainResponse](amazon_opensearch/models/upgrade_elasticsearch_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpgradeElasticsearchDomainErrorBody](amazon_opensearch/errors/upgrade_elasticsearch_domain_error.py)&#93;</code>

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
<summary><code>def create_index(domain_name: str, *, body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIndexResponse</code></summary>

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
try:
    response = client.index.create_index("some example string")
    # TODO: Handle 'response' of type CreateIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIndexErrorBody
```

**Async**

```python
try:
    response = await async_client.index.create_index("some example string")
    # TODO: Handle 'response' of type CreateIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIndexErrorBody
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

**OnSuccess**: <code>[CreateIndexResponse](amazon_opensearch/models/create_index_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateIndexErrorBody](amazon_opensearch/errors/create_index_error.py)&#93;</code>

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
<summary><code>def create_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.index.create_index_amazon_open_search_service_index_api(
        XAmzTargetAmazonOpenSearchServiceIndexApi.OPEN_SEARCH_SERVERLESS_CREATE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
try:
    await async_client.index.create_index_amazon_open_search_service_index_api(
        XAmzTargetAmazonOpenSearchServiceIndexApi.OPEN_SEARCH_SERVERLESS_CREATE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIndexAmazonOpenSearchServiceIndexApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/create_index_amazon_open_search_service_index_api_error.py)&#93;</code>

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
<summary><code>def delete_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteIndexResponse</code></summary>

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
try:
    response = client.index.delete_index("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIndexErrorBody
```

**Async**

```python
try:
    response = await async_client.index.delete_index("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIndexErrorBody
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

**OnSuccess**: <code>[DeleteIndexResponse](amazon_opensearch/models/delete_index_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteIndexErrorBody](amazon_opensearch/errors/delete_index_error.py)&#93;</code>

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
<summary><code>def delete_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.index.delete_index_amazon_open_search_service_index_api(
        XAmzTargetDeleteIndex.OPEN_SEARCH_SERVERLESS_DELETE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
try:
    await async_client.index.delete_index_amazon_open_search_service_index_api(
        XAmzTargetDeleteIndex.OPEN_SEARCH_SERVERLESS_DELETE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/delete_index_amazon_open_search_service_index_api_error.py)&#93;</code>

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
<summary><code>def get_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIndexResponse</code></summary>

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
try:
    response = client.index.get_index("some example string", "some example string")
    # TODO: Handle 'response' of type GetIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIndexErrorBody
```

**Async**

```python
try:
    response = await async_client.index.get_index("some example string", "some example string")
    # TODO: Handle 'response' of type GetIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIndexErrorBody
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

**OnSuccess**: <code>[GetIndexResponse](amazon_opensearch/models/get_index_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetIndexErrorBody](amazon_opensearch/errors/get_index_error.py)&#93;</code>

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
<summary><code>def get_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.index.get_index_amazon_open_search_service_index_api(XAmzTargetGetIndex.OPEN_SEARCH_SERVERLESS_GET_INDEX)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
try:
    await async_client.index.get_index_amazon_open_search_service_index_api(
        XAmzTargetGetIndex.OPEN_SEARCH_SERVERLESS_GET_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIndexAmazonOpenSearchServiceIndexApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/get_index_amazon_open_search_service_index_api_error.py)&#93;</code>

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
<summary><code>def update_index(domain_name: str, index_name: str, *, body: OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIndexResponse</code></summary>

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
try:
    response = client.index.update_index("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIndexErrorBody
```

**Async**

```python
try:
    response = await async_client.index.update_index("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateIndexResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIndexErrorBody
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

**OnSuccess**: <code>[UpdateIndexResponse](amazon_opensearch/models/update_index_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateIndexErrorBody](amazon_opensearch/errors/update_index_error.py)&#93;</code>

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
<summary><code>def update_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.index.update_index_amazon_open_search_service_index_api(
        XAmzTargetUpdateIndex.OPEN_SEARCH_SERVERLESS_UPDATE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody
```

**Async**

```python
try:
    await async_client.index.update_index_amazon_open_search_service_index_api(
        XAmzTargetUpdateIndex.OPEN_SEARCH_SERVERLESS_UPDATE_INDEX
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody](amazon_opensearch/errors/update_index_amazon_open_search_service_index_api_error.py)&#93;</code>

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
<summary><code>def cancel_ingestion_job(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_job.cancel_ingestion_job(
        XAmzTargetAmazonOpenSearchServiceIngestionJobApi.OPEN_SEARCH_SERVERLESS_CANCEL_INGESTION_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelIngestionJobErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_job.cancel_ingestion_job(
        XAmzTargetAmazonOpenSearchServiceIngestionJobApi.OPEN_SEARCH_SERVERLESS_CANCEL_INGESTION_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelIngestionJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CancelIngestionJobErrorBody](amazon_opensearch/errors/cancel_ingestion_job_error.py)&#93;</code>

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
<summary><code>def create_ingestion_job(x_amz_target: XAmzTargetCreateIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_job.create_ingestion_job(XAmzTargetCreateIngestionJob.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestionJobErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_job.create_ingestion_job(
        XAmzTargetCreateIngestionJob.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestionJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateIngestionJobErrorBody](amazon_opensearch/errors/create_ingestion_job_error.py)&#93;</code>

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
<summary><code>def get_ingestion_job(x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_job.get_ingestion_job(XAmzTargetGetIngestionJob.OPEN_SEARCH_SERVERLESS_GET_INGESTION_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestionJobErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_job.get_ingestion_job(
        XAmzTargetGetIngestionJob.OPEN_SEARCH_SERVERLESS_GET_INGESTION_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestionJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetIngestionJobErrorBody](amazon_opensearch/errors/get_ingestion_job_error.py)&#93;</code>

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
<summary><code>def list_ingestion_jobs(x_amz_target: XAmzTargetListIngestionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_job.list_ingestion_jobs(XAmzTargetListIngestionJobs.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestionJobsErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_job.list_ingestion_jobs(
        XAmzTargetListIngestionJobs.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_JOBS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestionJobsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListIngestionJobsErrorBody](amazon_opensearch/errors/list_ingestion_jobs_error.py)&#93;</code>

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
<summary><code>def create_ingestion_stream(x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_stream.create_ingestion_stream(
        XAmzTargetAmazonOpenSearchServiceIngestionStreamApi.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestionStreamErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_stream.create_ingestion_stream(
        XAmzTargetAmazonOpenSearchServiceIngestionStreamApi.OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestionStreamErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateIngestionStreamErrorBody](amazon_opensearch/errors/create_ingestion_stream_error.py)&#93;</code>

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
<summary><code>def delete_ingestion_stream(x_amz_target: XAmzTargetDeleteIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_stream.delete_ingestion_stream(
        XAmzTargetDeleteIngestionStream.OPEN_SEARCH_SERVERLESS_DELETE_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIngestionStreamErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_stream.delete_ingestion_stream(
        XAmzTargetDeleteIngestionStream.OPEN_SEARCH_SERVERLESS_DELETE_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIngestionStreamErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteIngestionStreamErrorBody](amazon_opensearch/errors/delete_ingestion_stream_error.py)&#93;</code>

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
<summary><code>def get_ingestion_stream(x_amz_target: XAmzTargetGetIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_stream.get_ingestion_stream(
        XAmzTargetGetIngestionStream.OPEN_SEARCH_SERVERLESS_GET_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestionStreamErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_stream.get_ingestion_stream(
        XAmzTargetGetIngestionStream.OPEN_SEARCH_SERVERLESS_GET_INGESTION_STREAM
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestionStreamErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetIngestionStreamErrorBody](amazon_opensearch/errors/get_ingestion_stream_error.py)&#93;</code>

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
<summary><code>def list_ingestion_streams(x_amz_target: XAmzTargetListIngestionStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.ingestion_stream.list_ingestion_streams(
        XAmzTargetListIngestionStreams.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_STREAMS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestionStreamsErrorBody
```

**Async**

```python
try:
    await async_client.ingestion_stream.list_ingestion_streams(
        XAmzTargetListIngestionStreams.OPEN_SEARCH_SERVERLESS_LIST_INGESTION_STREAMS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestionStreamsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListIngestionStreamsErrorBody](amazon_opensearch/errors/list_ingestion_streams_error.py)&#93;</code>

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
<summary><code>def batch_get_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.lifecycle_policy.batch_get_lifecycle_policy(
        XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetLifecyclePolicyErrorBody
```

**Async**

```python
try:
    await async_client.lifecycle_policy.batch_get_lifecycle_policy(
        XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetLifecyclePolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[BatchGetLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_lifecycle_policy_error.py)&#93;</code>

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
<summary><code>def create_lifecycle_policy(x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.lifecycle_policy.create_lifecycle_policy(
        XAmzTargetCreateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_CREATE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLifecyclePolicyErrorBody
```

**Async**

```python
try:
    await async_client.lifecycle_policy.create_lifecycle_policy(
        XAmzTargetCreateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_CREATE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLifecyclePolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateLifecyclePolicyErrorBody](amazon_opensearch/errors/create_lifecycle_policy_error.py)&#93;</code>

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
<summary><code>def delete_lifecycle_policy(x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.lifecycle_policy.delete_lifecycle_policy(
        XAmzTargetDeleteLifecyclePolicy.OPEN_SEARCH_SERVERLESS_DELETE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
try:
    await async_client.lifecycle_policy.delete_lifecycle_policy(
        XAmzTargetDeleteLifecyclePolicy.OPEN_SEARCH_SERVERLESS_DELETE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLifecyclePolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteLifecyclePolicyErrorBody](amazon_opensearch/errors/delete_lifecycle_policy_error.py)&#93;</code>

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
<summary><code>def list_lifecycle_policies(x_amz_target: XAmzTargetListLifecyclePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.lifecycle_policy.list_lifecycle_policies(
        XAmzTargetListLifecyclePolicies.OPEN_SEARCH_SERVERLESS_LIST_LIFECYCLE_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecyclePoliciesErrorBody
```

**Async**

```python
try:
    await async_client.lifecycle_policy.list_lifecycle_policies(
        XAmzTargetListLifecyclePolicies.OPEN_SEARCH_SERVERLESS_LIST_LIFECYCLE_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecyclePoliciesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListLifecyclePoliciesErrorBody](amazon_opensearch/errors/list_lifecycle_policies_error.py)&#93;</code>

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
<summary><code>def update_lifecycle_policy(x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.lifecycle_policy.update_lifecycle_policy(
        XAmzTargetUpdateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_UPDATE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLifecyclePolicyErrorBody
```

**Async**

```python
try:
    await async_client.lifecycle_policy.update_lifecycle_policy(
        XAmzTargetUpdateLifecyclePolicy.OPEN_SEARCH_SERVERLESS_UPDATE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLifecyclePolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateLifecyclePolicyErrorBody](amazon_opensearch/errors/update_lifecycle_policy_error.py)&#93;</code>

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
<summary><code>def add_direct_query_data_source(*, body: OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddDirectQueryDataSourceResponse</code></summary>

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
try:
    response = client.open_search.add_direct_query_data_source()
    # TODO: Handle 'response' of type AddDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDirectQueryDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.add_direct_query_data_source()
    # TODO: Handle 'response' of type AddDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddDirectQueryDataSourceErrorBody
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

**OnSuccess**: <code>[AddDirectQueryDataSourceResponse](amazon_opensearch/models/add_direct_query_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AddDirectQueryDataSourceErrorBody](amazon_opensearch/errors/add_direct_query_data_source_error.py)&#93;</code>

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
<summary><code>def cancel_service_software_update(*, body: OpensearchServiceSoftwareUpdateCancel202111Request | OpensearchServiceSoftwareUpdateCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelServiceSoftwareUpdateResponse</code></summary>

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
try:
    response = client.open_search.cancel_service_software_update()
    # TODO: Handle 'response' of type CancelServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelServiceSoftwareUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.cancel_service_software_update()
    # TODO: Handle 'response' of type CancelServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelServiceSoftwareUpdateErrorBody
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

**OnSuccess**: <code>[CancelServiceSoftwareUpdateResponse](amazon_opensearch/models/cancel_service_software_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CancelServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/cancel_service_software_update_error.py)&#93;</code>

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
<summary><code>def compare_domain_configuration(*, body: OpensearchCompareDomainConfiguration202111Request | OpensearchCompareDomainConfiguration202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CompareDomainConfigurationResponse</code></summary>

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
try:
    response = client.open_search.compare_domain_configuration()
    # TODO: Handle 'response' of type CompareDomainConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareDomainConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.compare_domain_configuration()
    # TODO: Handle 'response' of type CompareDomainConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CompareDomainConfigurationErrorBody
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

**OnSuccess**: <code>[CompareDomainConfigurationResponse](amazon_opensearch/models/compare_domain_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CompareDomainConfigurationErrorBody](amazon_opensearch/errors/compare_domain_configuration_error.py)&#93;</code>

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
<summary><code>def create_application(*, body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateApplicationResponse</code></summary>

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
try:
    response = client.open_search.create_application()
    # TODO: Handle 'response' of type CreateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.create_application()
    # TODO: Handle 'response' of type CreateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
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

**OnSuccess**: <code>[CreateApplicationResponse](amazon_opensearch/models/create_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateApplicationErrorBody](amazon_opensearch/errors/create_application_error.py)&#93;</code>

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
<summary><code>def create_domain(*, body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDomainResponse</code></summary>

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
try:
    response = client.open_search.create_domain()
    # TODO: Handle 'response' of type CreateDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.create_domain()
    # TODO: Handle 'response' of type CreateDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDomainErrorBody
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

**OnSuccess**: <code>[CreateDomainResponse](amazon_opensearch/models/create_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateDomainErrorBody](amazon_opensearch/errors/create_domain_error.py)&#93;</code>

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
<summary><code>def create_outbound_connection(*, body: OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateOutboundConnectionResponse</code></summary>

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
try:
    response = client.open_search.create_outbound_connection()
    # TODO: Handle 'response' of type CreateOutboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOutboundConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.create_outbound_connection()
    # TODO: Handle 'response' of type CreateOutboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateOutboundConnectionErrorBody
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

**OnSuccess**: <code>[CreateOutboundConnectionResponse](amazon_opensearch/models/create_outbound_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateOutboundConnectionErrorBody](amazon_opensearch/errors/create_outbound_connection_error.py)&#93;</code>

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
<summary><code>def create_vpc_endpoint2(*, body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateVpcEndpointResponse</code></summary>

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
try:
    response = client.open_search.create_vpc_endpoint2()
    # TODO: Handle 'response' of type CreateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcEndpoint2ErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.create_vpc_endpoint2()
    # TODO: Handle 'response' of type CreateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpcEndpoint2ErrorBody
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

**OnSuccess**: <code>[CreateVpcEndpointResponse](amazon_opensearch/models/create_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateVpcEndpoint2ErrorBody](amazon_opensearch/errors/create_vpc_endpoint2_error.py)&#93;</code>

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
<summary><code>def delete_application(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.open_search.delete_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteApplicationErrorBody](amazon_opensearch/errors/delete_application_error.py)&#93;</code>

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
<summary><code>def delete_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.open_search.delete_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDirectQueryDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDirectQueryDataSourceErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteDirectQueryDataSourceErrorBody](amazon_opensearch/errors/delete_direct_query_data_source_error.py)&#93;</code>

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
<summary><code>def delete_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDomainResponse</code></summary>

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
try:
    response = client.open_search.delete_domain("some example string")
    # TODO: Handle 'response' of type DeleteDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_domain("some example string")
    # TODO: Handle 'response' of type DeleteDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDomainErrorBody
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

**OnSuccess**: <code>[DeleteDomainResponse](amazon_opensearch/models/delete_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteDomainErrorBody](amazon_opensearch/errors/delete_domain_error.py)&#93;</code>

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
<summary><code>def delete_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteInboundConnectionResponse</code></summary>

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
try:
    response = client.open_search.delete_inbound_connection("some example string")
    # TODO: Handle 'response' of type DeleteInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInboundConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_inbound_connection("some example string")
    # TODO: Handle 'response' of type DeleteInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInboundConnectionErrorBody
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

**OnSuccess**: <code>[DeleteInboundConnectionResponse](amazon_opensearch/models/delete_inbound_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteInboundConnectionErrorBody](amazon_opensearch/errors/delete_inbound_connection_error.py)&#93;</code>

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
<summary><code>def delete_outbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteOutboundConnectionResponse</code></summary>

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
try:
    response = client.open_search.delete_outbound_connection("some example string")
    # TODO: Handle 'response' of type DeleteOutboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteOutboundConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_outbound_connection("some example string")
    # TODO: Handle 'response' of type DeleteOutboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteOutboundConnectionErrorBody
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

**OnSuccess**: <code>[DeleteOutboundConnectionResponse](amazon_opensearch/models/delete_outbound_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteOutboundConnectionErrorBody](amazon_opensearch/errors/delete_outbound_connection_error.py)&#93;</code>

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
<summary><code>def delete_vpc_endpoint2(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteVpcEndpointResponse</code></summary>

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
try:
    response = client.open_search.delete_vpc_endpoint2("some example string")
    # TODO: Handle 'response' of type DeleteVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpcEndpoint2ErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.delete_vpc_endpoint2("some example string")
    # TODO: Handle 'response' of type DeleteVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpcEndpoint2ErrorBody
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

**OnSuccess**: <code>[DeleteVpcEndpointResponse](amazon_opensearch/models/delete_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteVpcEndpoint2ErrorBody](amazon_opensearch/errors/delete_vpc_endpoint2_error.py)&#93;</code>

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
<summary><code>def describe_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainResponse</code></summary>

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
try:
    response = client.open_search.describe_domain("some example string")
    # TODO: Handle 'response' of type DescribeDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_domain("some example string")
    # TODO: Handle 'response' of type DescribeDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainErrorBody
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

**OnSuccess**: <code>[DescribeDomainResponse](amazon_opensearch/models/describe_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainErrorBody](amazon_opensearch/errors/describe_domain_error.py)&#93;</code>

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
<summary><code>def describe_domains(*, body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainsResponse</code></summary>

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
try:
    response = client.open_search.describe_domains()
    # TODO: Handle 'response' of type DescribeDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_domains()
    # TODO: Handle 'response' of type DescribeDomainsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainsErrorBody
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

**OnSuccess**: <code>[DescribeDomainsResponse](amazon_opensearch/models/describe_domains_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainsErrorBody](amazon_opensearch/errors/describe_domains_error.py)&#93;</code>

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
<summary><code>def describe_inbound_connections(*, body: OpensearchCcInboundConnectionSearch202111Request | OpensearchCcInboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeInboundConnectionsResponse</code></summary>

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
try:
    response = client.open_search.describe_inbound_connections()
    # TODO: Handle 'response' of type DescribeInboundConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInboundConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_inbound_connections()
    # TODO: Handle 'response' of type DescribeInboundConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInboundConnectionsErrorBody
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

**OnSuccess**: <code>[DescribeInboundConnectionsResponse](amazon_opensearch/models/describe_inbound_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeInboundConnectionsErrorBody](amazon_opensearch/errors/describe_inbound_connections_error.py)&#93;</code>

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
<summary><code>def describe_insight_details(*, body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeInsightDetailsResponse</code></summary>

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
try:
    response = client.open_search.describe_insight_details()
    # TODO: Handle 'response' of type DescribeInsightDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInsightDetailsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_insight_details()
    # TODO: Handle 'response' of type DescribeInsightDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInsightDetailsErrorBody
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

**OnSuccess**: <code>[DescribeInsightDetailsResponse](amazon_opensearch/models/describe_insight_details_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeInsightDetailsErrorBody](amazon_opensearch/errors/describe_insight_details_error.py)&#93;</code>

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
<summary><code>def describe_instance_type_limits(instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr, engine_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeInstanceTypeLimitsResponse</code></summary>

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
try:
    response = client.open_search.describe_instance_type_limits(
        InstanceTypeDescribeInstanceTypeLimits.M3_MEDIUM_SEARCH, "some example string"
    )
    # TODO: Handle 'response' of type DescribeInstanceTypeLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceTypeLimitsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_instance_type_limits(
        InstanceTypeDescribeInstanceTypeLimits.M3_MEDIUM_SEARCH, "some example string"
    )
    # TODO: Handle 'response' of type DescribeInstanceTypeLimitsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceTypeLimitsErrorBody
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

**OnSuccess**: <code>[DescribeInstanceTypeLimitsResponse](amazon_opensearch/models/describe_instance_type_limits_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeInstanceTypeLimitsErrorBody](amazon_opensearch/errors/describe_instance_type_limits_error.py)&#93;</code>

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
<summary><code>def describe_outbound_connections(*, body: OpensearchCcOutboundConnectionSearch202111Request | OpensearchCcOutboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeOutboundConnectionsResponse</code></summary>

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
try:
    response = client.open_search.describe_outbound_connections()
    # TODO: Handle 'response' of type DescribeOutboundConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOutboundConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_outbound_connections()
    # TODO: Handle 'response' of type DescribeOutboundConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOutboundConnectionsErrorBody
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

**OnSuccess**: <code>[DescribeOutboundConnectionsResponse](amazon_opensearch/models/describe_outbound_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeOutboundConnectionsErrorBody](amazon_opensearch/errors/describe_outbound_connections_error.py)&#93;</code>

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
<summary><code>def describe_reserved_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeReservedInstanceOfferingsResponse</code></summary>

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
try:
    response = client.open_search.describe_reserved_instance_offerings()
    # TODO: Handle 'response' of type DescribeReservedInstanceOfferingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedInstanceOfferingsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_reserved_instance_offerings()
    # TODO: Handle 'response' of type DescribeReservedInstanceOfferingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedInstanceOfferingsErrorBody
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

**OnSuccess**: <code>[DescribeReservedInstanceOfferingsResponse](amazon_opensearch/models/describe_reserved_instance_offerings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeReservedInstanceOfferingsErrorBody](amazon_opensearch/errors/describe_reserved_instance_offerings_error.py)&#93;</code>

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
<summary><code>def describe_reserved_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeReservedInstancesResponse</code></summary>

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
try:
    response = client.open_search.describe_reserved_instances()
    # TODO: Handle 'response' of type DescribeReservedInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedInstancesErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_reserved_instances()
    # TODO: Handle 'response' of type DescribeReservedInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReservedInstancesErrorBody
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

**OnSuccess**: <code>[DescribeReservedInstancesResponse](amazon_opensearch/models/describe_reserved_instances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeReservedInstancesErrorBody](amazon_opensearch/errors/describe_reserved_instances_error.py)&#93;</code>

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
<summary><code>def describe_vpc_endpoints2(*, body: OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeVpcEndpointsResponse</code></summary>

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
try:
    response = client.open_search.describe_vpc_endpoints2()
    # TODO: Handle 'response' of type DescribeVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVpcEndpoints2ErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.describe_vpc_endpoints2()
    # TODO: Handle 'response' of type DescribeVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVpcEndpoints2ErrorBody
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

**OnSuccess**: <code>[DescribeVpcEndpointsResponse](amazon_opensearch/models/describe_vpc_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeVpcEndpoints2ErrorBody](amazon_opensearch/errors/describe_vpc_endpoints2_error.py)&#93;</code>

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
<summary><code>def get_application(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetApplicationResponse</code></summary>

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
try:
    response = client.open_search.get_application("some example string")
    # TODO: Handle 'response' of type GetApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.get_application("some example string")
    # TODO: Handle 'response' of type GetApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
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

**OnSuccess**: <code>[GetApplicationResponse](amazon_opensearch/models/get_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetApplicationErrorBody](amazon_opensearch/errors/get_application_error.py)&#93;</code>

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
<summary><code>def get_compatible_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCompatibleVersionsResponse</code></summary>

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
try:
    response = client.open_search.get_compatible_versions()
    # TODO: Handle 'response' of type GetCompatibleVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompatibleVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.get_compatible_versions()
    # TODO: Handle 'response' of type GetCompatibleVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompatibleVersionsErrorBody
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

**OnSuccess**: <code>[GetCompatibleVersionsResponse](amazon_opensearch/models/get_compatible_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetCompatibleVersionsErrorBody](amazon_opensearch/errors/get_compatible_versions_error.py)&#93;</code>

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
<summary><code>def get_default_application_setting(*, request_options: RequestOptionsOrDict | None = None) -> GetDefaultApplicationSettingResponse</code></summary>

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
try:
    response = client.open_search.get_default_application_setting()
    # TODO: Handle 'response' of type GetDefaultApplicationSettingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDefaultApplicationSettingErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.get_default_application_setting()
    # TODO: Handle 'response' of type GetDefaultApplicationSettingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDefaultApplicationSettingErrorBody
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

**OnSuccess**: <code>[GetDefaultApplicationSettingResponse](amazon_opensearch/models/get_default_application_setting_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetDefaultApplicationSettingErrorBody](amazon_opensearch/errors/get_default_application_setting_error.py)&#93;</code>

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
<summary><code>def get_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDirectQueryDataSourceResponse</code></summary>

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
try:
    response = client.open_search.get_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type GetDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDirectQueryDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.get_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type GetDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDirectQueryDataSourceErrorBody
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

**OnSuccess**: <code>[GetDirectQueryDataSourceResponse](amazon_opensearch/models/get_direct_query_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetDirectQueryDataSourceErrorBody](amazon_opensearch/errors/get_direct_query_data_source_error.py)&#93;</code>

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
<summary><code>def get_migration(migration_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMigrationResponse</code></summary>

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
try:
    response = client.open_search.get_migration("some example string")
    # TODO: Handle 'response' of type GetMigrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMigrationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.get_migration("some example string")
    # TODO: Handle 'response' of type GetMigrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMigrationErrorBody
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

**OnSuccess**: <code>[GetMigrationResponse](amazon_opensearch/models/get_migration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetMigrationErrorBody](amazon_opensearch/errors/get_migration_error.py)&#93;</code>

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
<summary><code>def insight_feedback(*, body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> InsightFeedbackResponse</code></summary>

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
try:
    response = client.open_search.insight_feedback()
    # TODO: Handle 'response' of type InsightFeedbackResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InsightFeedbackErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.insight_feedback()
    # TODO: Handle 'response' of type InsightFeedbackResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InsightFeedbackErrorBody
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

**OnSuccess**: <code>[InsightFeedbackResponse](amazon_opensearch/models/insight_feedback_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[InsightFeedbackErrorBody](amazon_opensearch/errors/insight_feedback_error.py)&#93;</code>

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
<summary><code>def list_applications(*, next_token: str | None = None, statuses: list[StatusListApplicationsOrStr] | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListApplicationsResponse</code></summary>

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
try:
    response = client.open_search.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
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

**OnSuccess**: <code>[ListApplicationsResponse](amazon_opensearch/models/list_applications_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListApplicationsErrorBody](amazon_opensearch/errors/list_applications_error.py)&#93;</code>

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
<summary><code>def list_direct_query_data_sources(*, nexttoken: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDirectQueryDataSourcesResponse</code></summary>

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
try:
    response = client.open_search.list_direct_query_data_sources()
    # TODO: Handle 'response' of type ListDirectQueryDataSourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDirectQueryDataSourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_direct_query_data_sources()
    # TODO: Handle 'response' of type ListDirectQueryDataSourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDirectQueryDataSourcesErrorBody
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

**OnSuccess**: <code>[ListDirectQueryDataSourcesResponse](amazon_opensearch/models/list_direct_query_data_sources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDirectQueryDataSourcesErrorBody](amazon_opensearch/errors/list_direct_query_data_sources_error.py)&#93;</code>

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
<summary><code>def list_insights(*, body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInsightsResponse</code></summary>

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
try:
    response = client.open_search.list_insights()
    # TODO: Handle 'response' of type ListInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInsightsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_insights()
    # TODO: Handle 'response' of type ListInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInsightsErrorBody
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

**OnSuccess**: <code>[ListInsightsResponse](amazon_opensearch/models/list_insights_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListInsightsErrorBody](amazon_opensearch/errors/list_insights_error.py)&#93;</code>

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
<summary><code>def list_instance_type_details(engine_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, retrieve_azs: bool | None = None, instance_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInstanceTypeDetailsResponse</code></summary>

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
try:
    response = client.open_search.list_instance_type_details("some example string")
    # TODO: Handle 'response' of type ListInstanceTypeDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceTypeDetailsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_instance_type_details("some example string")
    # TODO: Handle 'response' of type ListInstanceTypeDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceTypeDetailsErrorBody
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

**OnSuccess**: <code>[ListInstanceTypeDetailsResponse](amazon_opensearch/models/list_instance_type_details_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListInstanceTypeDetailsErrorBody](amazon_opensearch/errors/list_instance_type_details_error.py)&#93;</code>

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
<summary><code>def list_migrations(application_id: str, *, status: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMigrationsResponse</code></summary>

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
try:
    response = client.open_search.list_migrations("some example string")
    # TODO: Handle 'response' of type ListMigrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMigrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_migrations("some example string")
    # TODO: Handle 'response' of type ListMigrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMigrationsErrorBody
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

**OnSuccess**: <code>[ListMigrationsResponse](amazon_opensearch/models/list_migrations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListMigrationsErrorBody](amazon_opensearch/errors/list_migrations_error.py)&#93;</code>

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
<summary><code>def list_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVersionsResponse</code></summary>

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
try:
    response = client.open_search.list_versions()
    # TODO: Handle 'response' of type ListVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_versions()
    # TODO: Handle 'response' of type ListVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVersionsErrorBody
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

**OnSuccess**: <code>[ListVersionsResponse](amazon_opensearch/models/list_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVersionsErrorBody](amazon_opensearch/errors/list_versions_error.py)&#93;</code>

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
<summary><code>def list_vpc_endpoints2(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVpcEndpointsResponse</code></summary>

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
try:
    response = client.open_search.list_vpc_endpoints2()
    # TODO: Handle 'response' of type ListVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpoints2ErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.list_vpc_endpoints2()
    # TODO: Handle 'response' of type ListVpcEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpcEndpoints2ErrorBody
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

**OnSuccess**: <code>[ListVpcEndpointsResponse](amazon_opensearch/models/list_vpc_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListVpcEndpoints2ErrorBody](amazon_opensearch/errors/list_vpc_endpoints2_error.py)&#93;</code>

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
<summary><code>def purchase_reserved_instance_offering(*, body: OpensearchPurchaseReservedInstanceOffering202111Request | OpensearchPurchaseReservedInstanceOffering202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PurchaseReservedInstanceOfferingResponse</code></summary>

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
try:
    response = client.open_search.purchase_reserved_instance_offering()
    # TODO: Handle 'response' of type PurchaseReservedInstanceOfferingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseReservedInstanceOfferingErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.purchase_reserved_instance_offering()
    # TODO: Handle 'response' of type PurchaseReservedInstanceOfferingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseReservedInstanceOfferingErrorBody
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

**OnSuccess**: <code>[PurchaseReservedInstanceOfferingResponse](amazon_opensearch/models/purchase_reserved_instance_offering_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[PurchaseReservedInstanceOfferingErrorBody](amazon_opensearch/errors/purchase_reserved_instance_offering_error.py)&#93;</code>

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
<summary><code>def put_default_application_setting(*, body: OpensearchDefaultApplicationSetting202111Request | OpensearchDefaultApplicationSetting202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutDefaultApplicationSettingResponse</code></summary>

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
try:
    response = client.open_search.put_default_application_setting()
    # TODO: Handle 'response' of type PutDefaultApplicationSettingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDefaultApplicationSettingErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.put_default_application_setting()
    # TODO: Handle 'response' of type PutDefaultApplicationSettingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutDefaultApplicationSettingErrorBody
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

**OnSuccess**: <code>[PutDefaultApplicationSettingResponse](amazon_opensearch/models/put_default_application_setting_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[PutDefaultApplicationSettingErrorBody](amazon_opensearch/errors/put_default_application_setting_error.py)&#93;</code>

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
<summary><code>def rollback_service_software_update(*, body: OpensearchServiceSoftwareUpdateRollback202111Request | OpensearchServiceSoftwareUpdateRollback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RollbackServiceSoftwareUpdateResponse</code></summary>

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
try:
    response = client.open_search.rollback_service_software_update()
    # TODO: Handle 'response' of type RollbackServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RollbackServiceSoftwareUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.rollback_service_software_update()
    # TODO: Handle 'response' of type RollbackServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RollbackServiceSoftwareUpdateErrorBody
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

**OnSuccess**: <code>[RollbackServiceSoftwareUpdateResponse](amazon_opensearch/models/rollback_service_software_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RollbackServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/rollback_service_software_update_error.py)&#93;</code>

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
<summary><code>def start_migration(*, body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartMigrationResponse</code></summary>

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
try:
    response = client.open_search.start_migration()
    # TODO: Handle 'response' of type StartMigrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMigrationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.start_migration()
    # TODO: Handle 'response' of type StartMigrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMigrationErrorBody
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

**OnSuccess**: <code>[StartMigrationResponse](amazon_opensearch/models/start_migration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StartMigrationErrorBody](amazon_opensearch/errors/start_migration_error.py)&#93;</code>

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
<summary><code>def start_service_software_update(*, body: OpensearchServiceSoftwareUpdateStart202111Request | OpensearchServiceSoftwareUpdateStart202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartServiceSoftwareUpdateResponse</code></summary>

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
try:
    response = client.open_search.start_service_software_update()
    # TODO: Handle 'response' of type StartServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartServiceSoftwareUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.start_service_software_update()
    # TODO: Handle 'response' of type StartServiceSoftwareUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartServiceSoftwareUpdateErrorBody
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

**OnSuccess**: <code>[StartServiceSoftwareUpdateResponse](amazon_opensearch/models/start_service_software_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StartServiceSoftwareUpdateErrorBody](amazon_opensearch/errors/start_service_software_update_error.py)&#93;</code>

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
<summary><code>def update_application(id_: str, *, body: OpensearchApplication202111RequestUpdateApplication | OpensearchApplication202111RequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateApplicationResponse</code></summary>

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
try:
    response = client.open_search.update_application("some example string")
    # TODO: Handle 'response' of type UpdateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.update_application("some example string")
    # TODO: Handle 'response' of type UpdateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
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

**OnSuccess**: <code>[UpdateApplicationResponse](amazon_opensearch/models/update_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateApplicationErrorBody](amazon_opensearch/errors/update_application_error.py)&#93;</code>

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
<summary><code>def update_direct_query_data_source(data_source_name: str, *, body: OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDirectQueryDataSourceResponse</code></summary>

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
try:
    response = client.open_search.update_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type UpdateDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDirectQueryDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.update_direct_query_data_source("some example string")
    # TODO: Handle 'response' of type UpdateDirectQueryDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDirectQueryDataSourceErrorBody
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

**OnSuccess**: <code>[UpdateDirectQueryDataSourceResponse](amazon_opensearch/models/update_direct_query_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateDirectQueryDataSourceErrorBody](amazon_opensearch/errors/update_direct_query_data_source_error.py)&#93;</code>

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
<summary><code>def update_vpc_endpoint2(*, body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateVpcEndpointResponse</code></summary>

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
try:
    response = client.open_search.update_vpc_endpoint2()
    # TODO: Handle 'response' of type UpdateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcEndpoint2ErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.update_vpc_endpoint2()
    # TODO: Handle 'response' of type UpdateVpcEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpcEndpoint2ErrorBody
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

**OnSuccess**: <code>[UpdateVpcEndpointResponse](amazon_opensearch/models/update_vpc_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateVpcEndpoint2ErrorBody](amazon_opensearch/errors/update_vpc_endpoint2_error.py)&#93;</code>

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
<summary><code>def upgrade_domain(*, body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpgradeDomainResponse</code></summary>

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
try:
    response = client.open_search.upgrade_domain()
    # TODO: Handle 'response' of type UpgradeDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpgradeDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.open_search.upgrade_domain()
    # TODO: Handle 'response' of type UpgradeDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpgradeDomainErrorBody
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

**OnSuccess**: <code>[UpgradeDomainResponse](amazon_opensearch/models/upgrade_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpgradeDomainErrorBody](amazon_opensearch/errors/upgrade_domain_error.py)&#93;</code>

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
<summary><code>def accept_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AcceptInboundConnectionResponse</code></summary>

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
try:
    response = client.operations.accept_inbound_connection("some example string")
    # TODO: Handle 'response' of type AcceptInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.accept_inbound_connection("some example string")
    # TODO: Handle 'response' of type AcceptInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundConnectionErrorBody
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

**OnSuccess**: <code>[AcceptInboundConnectionResponse](amazon_opensearch/models/accept_inbound_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AcceptInboundConnectionErrorBody](amazon_opensearch/errors/accept_inbound_connection_error.py)&#93;</code>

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
<summary><code>def accept_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> AcceptInboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.operations.accept_inbound_cross_cluster_search_connection2("some example string")
    # TODO: Handle 'response' of type AcceptInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundCrossClusterSearchConnection2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.accept_inbound_cross_cluster_search_connection2("some example string")
    # TODO: Handle 'response' of type AcceptInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptInboundCrossClusterSearchConnection2ErrorBody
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

**OnSuccess**: <code>[AcceptInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AcceptInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection2_error.py)&#93;</code>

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
<summary><code>def attach_data_source(id_: str, *, body: OpensearchApplicationAttachDataSource202111Request | OpensearchApplicationAttachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AttachDataSourceResponse</code></summary>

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
try:
    response = client.operations.attach_data_source("some example string")
    # TODO: Handle 'response' of type AttachDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.attach_data_source("some example string")
    # TODO: Handle 'response' of type AttachDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachDataSourceErrorBody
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

**OnSuccess**: <code>[AttachDataSourceResponse](amazon_opensearch/models/attach_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AttachDataSourceErrorBody](amazon_opensearch/errors/attach_data_source_error.py)&#93;</code>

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
<summary><code>def batch_get_effective_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.batch_get_effective_lifecycle_policy(
        XAmzTargetAmazonOpenSearchServiceOperationsApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_EFFECTIVE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetEffectiveLifecyclePolicyErrorBody
```

**Async**

```python
try:
    await async_client.operations.batch_get_effective_lifecycle_policy(
        XAmzTargetAmazonOpenSearchServiceOperationsApi.OPEN_SEARCH_SERVERLESS_BATCH_GET_EFFECTIVE_LIFECYCLE_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetEffectiveLifecyclePolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[BatchGetEffectiveLifecyclePolicyErrorBody](amazon_opensearch/errors/batch_get_effective_lifecycle_policy_error.py)&#93;</code>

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
<summary><code>def batch_get_vpc_endpoint(x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.batch_get_vpc_endpoint(
        XAmzTargetBatchGetVpcEndpoint.OPEN_SEARCH_SERVERLESS_BATCH_GET_VPC_ENDPOINT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetVpcEndpointErrorBody
```

**Async**

```python
try:
    await async_client.operations.batch_get_vpc_endpoint(
        XAmzTargetBatchGetVpcEndpoint.OPEN_SEARCH_SERVERLESS_BATCH_GET_VPC_ENDPOINT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetVpcEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[BatchGetVpcEndpointErrorBody](amazon_opensearch/errors/batch_get_vpc_endpoint_error.py)&#93;</code>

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
<summary><code>def describe_data_source_attachment(id_: str, *, body: OpensearchApplicationDescribeDataSourceAttachment202111Request | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDataSourceAttachmentResponse</code></summary>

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
try:
    response = client.operations.describe_data_source_attachment("some example string")
    # TODO: Handle 'response' of type DescribeDataSourceAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDataSourceAttachmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.describe_data_source_attachment("some example string")
    # TODO: Handle 'response' of type DescribeDataSourceAttachmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDataSourceAttachmentErrorBody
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

**OnSuccess**: <code>[DescribeDataSourceAttachmentResponse](amazon_opensearch/models/describe_data_source_attachment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDataSourceAttachmentErrorBody](amazon_opensearch/errors/describe_data_source_attachment_error.py)&#93;</code>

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
<summary><code>def describe_domain_health(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainHealthResponse</code></summary>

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
try:
    response = client.operations.describe_domain_health("some example string")
    # TODO: Handle 'response' of type DescribeDomainHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.describe_domain_health("some example string")
    # TODO: Handle 'response' of type DescribeDomainHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainHealthErrorBody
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

**OnSuccess**: <code>[DescribeDomainHealthResponse](amazon_opensearch/models/describe_domain_health_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainHealthErrorBody](amazon_opensearch/errors/describe_domain_health_error.py)&#93;</code>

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
<summary><code>def describe_domain_nodes(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainNodesResponse</code></summary>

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
try:
    response = client.operations.describe_domain_nodes("some example string")
    # TODO: Handle 'response' of type DescribeDomainNodesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainNodesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.describe_domain_nodes("some example string")
    # TODO: Handle 'response' of type DescribeDomainNodesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainNodesErrorBody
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

**OnSuccess**: <code>[DescribeDomainNodesResponse](amazon_opensearch/models/describe_domain_nodes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainNodesErrorBody](amazon_opensearch/errors/describe_domain_nodes_error.py)&#93;</code>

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
<summary><code>def describe_dry_run_progress(domain_name: str, *, dry_run_id: str | None = None, load_dry_run_config: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeDryRunProgressResponse</code></summary>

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
try:
    response = client.operations.describe_dry_run_progress("some example string")
    # TODO: Handle 'response' of type DescribeDryRunProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDryRunProgressErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.describe_dry_run_progress("some example string")
    # TODO: Handle 'response' of type DescribeDryRunProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDryRunProgressErrorBody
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

**OnSuccess**: <code>[DescribeDryRunProgressResponse](amazon_opensearch/models/describe_dry_run_progress_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDryRunProgressErrorBody](amazon_opensearch/errors/describe_dry_run_progress_error.py)&#93;</code>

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
<summary><code>def detach_data_source(id_: str, *, body: OpensearchApplicationDetachDataSource202111Request | OpensearchApplicationDetachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DetachDataSourceResponse</code></summary>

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
try:
    response = client.operations.detach_data_source("some example string")
    # TODO: Handle 'response' of type DetachDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.detach_data_source("some example string")
    # TODO: Handle 'response' of type DetachDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachDataSourceErrorBody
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

**OnSuccess**: <code>[DetachDataSourceResponse](amazon_opensearch/models/detach_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DetachDataSourceErrorBody](amazon_opensearch/errors/detach_data_source_error.py)&#93;</code>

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
<summary><code>def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_account_settings(XAmzTargetGetAccountSettings.OPEN_SEARCH_SERVERLESS_GET_ACCOUNT_SETTINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountSettingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_account_settings(
        XAmzTargetGetAccountSettings.OPEN_SEARCH_SERVERLESS_GET_ACCOUNT_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountSettingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetAccountSettingsErrorBody](amazon_opensearch/errors/get_account_settings_error.py)&#93;</code>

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
<summary><code>def get_domain_maintenance_status(domain_name: str, maintenance_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDomainMaintenanceStatusResponse</code></summary>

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
try:
    response = client.operations.get_domain_maintenance_status("some example string", "some example string")
    # TODO: Handle 'response' of type GetDomainMaintenanceStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainMaintenanceStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_domain_maintenance_status("some example string", "some example string")
    # TODO: Handle 'response' of type GetDomainMaintenanceStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDomainMaintenanceStatusErrorBody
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

**OnSuccess**: <code>[GetDomainMaintenanceStatusResponse](amazon_opensearch/models/get_domain_maintenance_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetDomainMaintenanceStatusErrorBody](amazon_opensearch/errors/get_domain_maintenance_status_error.py)&#93;</code>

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
<summary><code>def get_package_version_history(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionHistoryResponse</code></summary>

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
try:
    response = client.operations.get_package_version_history("some example string")
    # TODO: Handle 'response' of type GetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_package_version_history("some example string")
    # TODO: Handle 'response' of type GetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistoryErrorBody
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

**OnSuccess**: <code>[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPackageVersionHistoryErrorBody](amazon_opensearch/errors/get_package_version_history_error.py)&#93;</code>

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
<summary><code>def get_package_version_history1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsGetPackageVersionHistoryResponse</code></summary>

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
try:
    response = client.operations.get_package_version_history1("some example string")
    # TODO: Handle 'response' of type EsGetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_package_version_history1("some example string")
    # TODO: Handle 'response' of type EsGetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory1ErrorBody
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

**OnSuccess**: <code>[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPackageVersionHistory1ErrorBody](amazon_opensearch/errors/get_package_version_history1_error.py)&#93;</code>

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
<summary><code>def get_policies_stats(x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_policies_stats(XAmzTargetGetPoliciesStats.OPEN_SEARCH_SERVERLESS_GET_POLICIES_STATS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPoliciesStatsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_policies_stats(
        XAmzTargetGetPoliciesStats.OPEN_SEARCH_SERVERLESS_GET_POLICIES_STATS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPoliciesStatsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPoliciesStatsErrorBody](amazon_opensearch/errors/get_policies_stats_error.py)&#93;</code>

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
<summary><code>def list_data_source_attachments(id_: str, *, body: OpensearchApplicationListDataSourceAttachments202111Request | OpensearchApplicationListDataSourceAttachments202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDataSourceAttachmentsResponse</code></summary>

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
try:
    response = client.operations.list_data_source_attachments("some example string")
    # TODO: Handle 'response' of type ListDataSourceAttachmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataSourceAttachmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_data_source_attachments("some example string")
    # TODO: Handle 'response' of type ListDataSourceAttachmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDataSourceAttachmentsErrorBody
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

**OnSuccess**: <code>[ListDataSourceAttachmentsResponse](amazon_opensearch/models/list_data_source_attachments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDataSourceAttachmentsErrorBody](amazon_opensearch/errors/list_data_source_attachments_error.py)&#93;</code>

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
<summary><code>def list_domain_maintenances(domain_name: str, *, action: ActionListDomainMaintenancesOrStr | None = None, status: StatusListDomainMaintenancesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainMaintenancesResponse</code></summary>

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
try:
    response = client.operations.list_domain_maintenances("some example string")
    # TODO: Handle 'response' of type ListDomainMaintenancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainMaintenancesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_domain_maintenances("some example string")
    # TODO: Handle 'response' of type ListDomainMaintenancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainMaintenancesErrorBody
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

**OnSuccess**: <code>[ListDomainMaintenancesResponse](amazon_opensearch/models/list_domain_maintenances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainMaintenancesErrorBody](amazon_opensearch/errors/list_domain_maintenances_error.py)&#93;</code>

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
<summary><code>def list_scheduled_actions(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListScheduledActionsResponse</code></summary>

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
try:
    response = client.operations.list_scheduled_actions("some example string")
    # TODO: Handle 'response' of type ListScheduledActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListScheduledActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_scheduled_actions("some example string")
    # TODO: Handle 'response' of type ListScheduledActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListScheduledActionsErrorBody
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

**OnSuccess**: <code>[ListScheduledActionsResponse](amazon_opensearch/models/list_scheduled_actions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListScheduledActionsErrorBody](amazon_opensearch/errors/list_scheduled_actions_error.py)&#93;</code>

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
<summary><code>def reject_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RejectInboundConnectionResponse</code></summary>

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
try:
    response = client.operations.reject_inbound_connection("some example string")
    # TODO: Handle 'response' of type RejectInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundConnectionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.reject_inbound_connection("some example string")
    # TODO: Handle 'response' of type RejectInboundConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundConnectionErrorBody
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

**OnSuccess**: <code>[RejectInboundConnectionResponse](amazon_opensearch/models/reject_inbound_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RejectInboundConnectionErrorBody](amazon_opensearch/errors/reject_inbound_connection_error.py)&#93;</code>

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
<summary><code>def reject_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RejectInboundCrossClusterSearchConnectionResponse</code></summary>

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
try:
    response = client.operations.reject_inbound_cross_cluster_search_connection2("some example string")
    # TODO: Handle 'response' of type RejectInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundCrossClusterSearchConnection2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.reject_inbound_cross_cluster_search_connection2("some example string")
    # TODO: Handle 'response' of type RejectInboundCrossClusterSearchConnectionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RejectInboundCrossClusterSearchConnection2ErrorBody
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

**OnSuccess**: <code>[RejectInboundCrossClusterSearchConnectionResponse](amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RejectInboundCrossClusterSearchConnection2ErrorBody](amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection2_error.py)&#93;</code>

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
<summary><code>def start_domain_maintenance(domain_name: str, *, body: OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartDomainMaintenanceResponse</code></summary>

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
try:
    response = client.operations.start_domain_maintenance("some example string")
    # TODO: Handle 'response' of type StartDomainMaintenanceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDomainMaintenanceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_domain_maintenance("some example string")
    # TODO: Handle 'response' of type StartDomainMaintenanceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDomainMaintenanceErrorBody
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

**OnSuccess**: <code>[StartDomainMaintenanceResponse](amazon_opensearch/models/start_domain_maintenance_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StartDomainMaintenanceErrorBody](amazon_opensearch/errors/start_domain_maintenance_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.tag_resource(XAmzTargetTagResource.OPEN_SEARCH_SERVERLESS_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.OPEN_SEARCH_SERVERLESS_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_opensearch/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.tag_resource_amazon_open_search_service_operations_api("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.tag_resource_amazon_open_search_service_operations_api(
        "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceAmazonOpenSearchServiceOperationsApiErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[TagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/tag_resource_amazon_open_search_service_operations_api_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.untag_resource(XAmzTargetUntagResource.OPEN_SEARCH_SERVERLESS_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.OPEN_SEARCH_SERVERLESS_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_opensearch/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.untag_resource_amazon_open_search_service_operations_api("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.untag_resource_amazon_open_search_service_operations_api(
        "some example string"
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody](amazon_opensearch/errors/untag_resource_amazon_open_search_service_operations_api_error.py)&#93;</code>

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
<summary><code>def update_account_settings(x_amz_target: XAmzTargetUpdateAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.update_account_settings(
        XAmzTargetUpdateAccountSettings.OPEN_SEARCH_SERVERLESS_UPDATE_ACCOUNT_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccountSettingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_account_settings(
        XAmzTargetUpdateAccountSettings.OPEN_SEARCH_SERVERLESS_UPDATE_ACCOUNT_SETTINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAccountSettingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateAccountSettingsErrorBody](amazon_opensearch/errors/update_account_settings_error.py)&#93;</code>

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
<summary><code>def update_clone(domain_name: str, *, body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCloneResponse</code></summary>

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
try:
    response = client.operations.update_clone("some example string")
    # TODO: Handle 'response' of type UpdateCloneResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCloneErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_clone("some example string")
    # TODO: Handle 'response' of type UpdateCloneResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCloneErrorBody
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

**OnSuccess**: <code>[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateCloneErrorBody](amazon_opensearch/errors/update_clone_error.py)&#93;</code>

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
<summary><code>def update_clone1(domain_name: str, *, body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCloneResponse</code></summary>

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
try:
    response = client.operations.update_clone1("some example string")
    # TODO: Handle 'response' of type UpdateCloneResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClone1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_clone1("some example string")
    # TODO: Handle 'response' of type UpdateCloneResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClone1ErrorBody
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

**OnSuccess**: <code>[UpdateCloneResponse](amazon_opensearch/models/update_clone_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateClone1ErrorBody](amazon_opensearch/errors/update_clone1_error.py)&#93;</code>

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
<summary><code>def update_scheduled_action(domain_name: str, *, body: OpensearchDomainScheduledActionUpdate202111Request | OpensearchDomainScheduledActionUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateScheduledActionResponse</code></summary>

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
try:
    response = client.operations.update_scheduled_action("some example string")
    # TODO: Handle 'response' of type UpdateScheduledActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduledActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_scheduled_action("some example string")
    # TODO: Handle 'response' of type UpdateScheduledActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduledActionErrorBody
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

**OnSuccess**: <code>[UpdateScheduledActionResponse](amazon_opensearch/models/update_scheduled_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateScheduledActionErrorBody](amazon_opensearch/errors/update_scheduled_action_error.py)&#93;</code>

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
<summary><code>def create_pipeline(*, body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePipelineResponse</code></summary>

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
try:
    response = client.osis.create_pipeline()
    # TODO: Handle 'response' of type CreatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.create_pipeline()
    # TODO: Handle 'response' of type CreatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineErrorBody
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

**OnSuccess**: <code>[CreatePipelineResponse](amazon_opensearch/models/create_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreatePipelineErrorBody](amazon_opensearch/errors/create_pipeline_error.py)&#93;</code>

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
<summary><code>def create_pipeline_endpoint(*, body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePipelineEndpointResponse</code></summary>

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
try:
    response = client.osis.create_pipeline_endpoint()
    # TODO: Handle 'response' of type CreatePipelineEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.create_pipeline_endpoint()
    # TODO: Handle 'response' of type CreatePipelineEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineEndpointErrorBody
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

**OnSuccess**: <code>[CreatePipelineEndpointResponse](amazon_opensearch/models/create_pipeline_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreatePipelineEndpointErrorBody](amazon_opensearch/errors/create_pipeline_endpoint_error.py)&#93;</code>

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
<summary><code>def delete_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.osis.delete_pipeline("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.delete_pipeline("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeletePipelineErrorBody](amazon_opensearch/errors/delete_pipeline_error.py)&#93;</code>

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
<summary><code>def delete_pipeline_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.osis.delete_pipeline_endpoint("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.delete_pipeline_endpoint("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineEndpointErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeletePipelineEndpointErrorBody](amazon_opensearch/errors/delete_pipeline_endpoint_error.py)&#93;</code>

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
<summary><code>def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.osis.delete_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.delete_resource_policy("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteResourcePolicyErrorBody](amazon_opensearch/errors/delete_resource_policy_error.py)&#93;</code>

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
<summary><code>def get_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPipelineResponse</code></summary>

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
try:
    response = client.osis.get_pipeline("some example string")
    # TODO: Handle 'response' of type GetPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.get_pipeline("some example string")
    # TODO: Handle 'response' of type GetPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineErrorBody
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

**OnSuccess**: <code>[GetPipelineResponse](amazon_opensearch/models/get_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPipelineErrorBody](amazon_opensearch/errors/get_pipeline_error.py)&#93;</code>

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
<summary><code>def get_pipeline_blueprint(blueprint_name: str, *, format_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPipelineBlueprintResponse</code></summary>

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
try:
    response = client.osis.get_pipeline_blueprint("some example string")
    # TODO: Handle 'response' of type GetPipelineBlueprintResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineBlueprintErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.get_pipeline_blueprint("some example string")
    # TODO: Handle 'response' of type GetPipelineBlueprintResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineBlueprintErrorBody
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

**OnSuccess**: <code>[GetPipelineBlueprintResponse](amazon_opensearch/models/get_pipeline_blueprint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPipelineBlueprintErrorBody](amazon_opensearch/errors/get_pipeline_blueprint_error.py)&#93;</code>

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
<summary><code>def get_pipeline_change_progress(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPipelineChangeProgressResponse</code></summary>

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
try:
    response = client.osis.get_pipeline_change_progress("some example string")
    # TODO: Handle 'response' of type GetPipelineChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineChangeProgressErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.get_pipeline_change_progress("some example string")
    # TODO: Handle 'response' of type GetPipelineChangeProgressResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineChangeProgressErrorBody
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

**OnSuccess**: <code>[GetPipelineChangeProgressResponse](amazon_opensearch/models/get_pipeline_change_progress_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPipelineChangeProgressErrorBody](amazon_opensearch/errors/get_pipeline_change_progress_error.py)&#93;</code>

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
<summary><code>def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetResourcePolicyResponse</code></summary>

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
try:
    response = client.osis.get_resource_policy("some example string")
    # TODO: Handle 'response' of type GetResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.get_resource_policy("some example string")
    # TODO: Handle 'response' of type GetResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePolicyErrorBody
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

**OnSuccess**: <code>[GetResourcePolicyResponse](amazon_opensearch/models/get_resource_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetResourcePolicyErrorBody](amazon_opensearch/errors/get_resource_policy_error.py)&#93;</code>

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
<summary><code>def list_pipeline_blueprints(*, request_options: RequestOptionsOrDict | None = None) -> ListPipelineBlueprintsResponse</code></summary>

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
try:
    response = client.osis.list_pipeline_blueprints()
    # TODO: Handle 'response' of type ListPipelineBlueprintsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineBlueprintsErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.list_pipeline_blueprints()
    # TODO: Handle 'response' of type ListPipelineBlueprintsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineBlueprintsErrorBody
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

**OnSuccess**: <code>[ListPipelineBlueprintsResponse](amazon_opensearch/models/list_pipeline_blueprints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPipelineBlueprintsErrorBody](amazon_opensearch/errors/list_pipeline_blueprints_error.py)&#93;</code>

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
<summary><code>def list_pipeline_endpoint_connections(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPipelineEndpointConnectionsResponse</code></summary>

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
try:
    response = client.osis.list_pipeline_endpoint_connections()
    # TODO: Handle 'response' of type ListPipelineEndpointConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineEndpointConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.list_pipeline_endpoint_connections()
    # TODO: Handle 'response' of type ListPipelineEndpointConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineEndpointConnectionsErrorBody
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

**OnSuccess**: <code>[ListPipelineEndpointConnectionsResponse](amazon_opensearch/models/list_pipeline_endpoint_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/list_pipeline_endpoint_connections_error.py)&#93;</code>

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
<summary><code>def list_pipeline_endpoints(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPipelineEndpointsResponse</code></summary>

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
try:
    response = client.osis.list_pipeline_endpoints()
    # TODO: Handle 'response' of type ListPipelineEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.list_pipeline_endpoints()
    # TODO: Handle 'response' of type ListPipelineEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineEndpointsErrorBody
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

**OnSuccess**: <code>[ListPipelineEndpointsResponse](amazon_opensearch/models/list_pipeline_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPipelineEndpointsErrorBody](amazon_opensearch/errors/list_pipeline_endpoints_error.py)&#93;</code>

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
<summary><code>def list_pipelines(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPipelinesResponse</code></summary>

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
try:
    response = client.osis.list_pipelines()
    # TODO: Handle 'response' of type ListPipelinesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelinesErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.list_pipelines()
    # TODO: Handle 'response' of type ListPipelinesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelinesErrorBody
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

**OnSuccess**: <code>[ListPipelinesResponse](amazon_opensearch/models/list_pipelines_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPipelinesErrorBody](amazon_opensearch/errors/list_pipelines_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> OsisListTagsForResourceResponse</code></summary>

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
try:
    response = client.osis.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type OsisListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type OsisListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[OsisListTagsForResourceResponse](amazon_opensearch/models/osis_list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_opensearch/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def put_resource_policy(resource_arn: str, *, body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutResourcePolicyResponse</code></summary>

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
try:
    response = client.osis.put_resource_policy("some example string")
    # TODO: Handle 'response' of type PutResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.put_resource_policy("some example string")
    # TODO: Handle 'response' of type PutResourcePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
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

**OnSuccess**: <code>[PutResourcePolicyResponse](amazon_opensearch/models/put_resource_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[PutResourcePolicyErrorBody](amazon_opensearch/errors/put_resource_policy_error.py)&#93;</code>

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
<summary><code>def revoke_pipeline_endpoint_connections(*, body: OsisRevokePipelineEndpointConnections202211Request | OsisRevokePipelineEndpointConnections202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RevokePipelineEndpointConnectionsResponse</code></summary>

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
try:
    response = client.osis.revoke_pipeline_endpoint_connections()
    # TODO: Handle 'response' of type RevokePipelineEndpointConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokePipelineEndpointConnectionsErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.revoke_pipeline_endpoint_connections()
    # TODO: Handle 'response' of type RevokePipelineEndpointConnectionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokePipelineEndpointConnectionsErrorBody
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

**OnSuccess**: <code>[RevokePipelineEndpointConnectionsResponse](amazon_opensearch/models/revoke_pipeline_endpoint_connections_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RevokePipelineEndpointConnectionsErrorBody](amazon_opensearch/errors/revoke_pipeline_endpoint_connections_error.py)&#93;</code>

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
<summary><code>def start_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartPipelineResponse</code></summary>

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
try:
    response = client.osis.start_pipeline("some example string")
    # TODO: Handle 'response' of type StartPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.start_pipeline("some example string")
    # TODO: Handle 'response' of type StartPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineErrorBody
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

**OnSuccess**: <code>[StartPipelineResponse](amazon_opensearch/models/start_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StartPipelineErrorBody](amazon_opensearch/errors/start_pipeline_error.py)&#93;</code>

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
<summary><code>def stop_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None) -> StopPipelineResponse</code></summary>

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
try:
    response = client.osis.stop_pipeline("some example string")
    # TODO: Handle 'response' of type StopPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.stop_pipeline("some example string")
    # TODO: Handle 'response' of type StopPipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopPipelineErrorBody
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

**OnSuccess**: <code>[StopPipelineResponse](amazon_opensearch/models/stop_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[StopPipelineErrorBody](amazon_opensearch/errors/stop_pipeline_error.py)&#93;</code>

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
<summary><code>def tag_resource2(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.osis.tag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.tag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResource2ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[TagResource2ErrorBody](amazon_opensearch/errors/tag_resource2_error.py)&#93;</code>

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
<summary><code>def untag_resource2(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.osis.untag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource2ErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.untag_resource2("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResource2ErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UntagResource2ErrorBody](amazon_opensearch/errors/untag_resource2_error.py)&#93;</code>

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
<summary><code>def update_pipeline(pipeline_name: str, *, body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePipelineResponse</code></summary>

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
try:
    response = client.osis.update_pipeline("some example string")
    # TODO: Handle 'response' of type UpdatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.update_pipeline("some example string")
    # TODO: Handle 'response' of type UpdatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipelineErrorBody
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

**OnSuccess**: <code>[UpdatePipelineResponse](amazon_opensearch/models/update_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdatePipelineErrorBody](amazon_opensearch/errors/update_pipeline_error.py)&#93;</code>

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
<summary><code>def validate_pipeline(*, body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ValidatePipelineResponse</code></summary>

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
try:
    response = client.osis.validate_pipeline()
    # TODO: Handle 'response' of type ValidatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidatePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.osis.validate_pipeline()
    # TODO: Handle 'response' of type ValidatePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidatePipelineErrorBody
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

**OnSuccess**: <code>[ValidatePipelineResponse](amazon_opensearch/models/validate_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ValidatePipelineErrorBody](amazon_opensearch/errors/validate_pipeline_error.py)&#93;</code>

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
<summary><code>def associate_package(package_id: str, domain_name: str, *, body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociatePackageResponse</code></summary>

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
try:
    response = client.packages.associate_package("some example string", "some example string")
    # TODO: Handle 'response' of type AssociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.associate_package("some example string", "some example string")
    # TODO: Handle 'response' of type AssociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackageErrorBody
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

**OnSuccess**: <code>[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AssociatePackageErrorBody](amazon_opensearch/errors/associate_package_error.py)&#93;</code>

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
<summary><code>def associate_package_amazon_open_search_service_packages_api(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> AssociatePackageResponse</code></summary>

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
try:
    response = client.packages.associate_package_amazon_open_search_service_packages_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.associate_package_amazon_open_search_service_packages_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type AssociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody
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

**OnSuccess**: <code>[AssociatePackageResponse](amazon_opensearch/models/associate_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody](amazon_opensearch/errors/associate_package_amazon_open_search_service_packages_api_error.py)&#93;</code>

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
<summary><code>def associate_packages(*, body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociatePackagesResponse</code></summary>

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
try:
    response = client.packages.associate_packages()
    # TODO: Handle 'response' of type AssociatePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.associate_packages()
    # TODO: Handle 'response' of type AssociatePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociatePackagesErrorBody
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

**OnSuccess**: <code>[AssociatePackagesResponse](amazon_opensearch/models/associate_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AssociatePackagesErrorBody](amazon_opensearch/errors/associate_packages_error.py)&#93;</code>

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
<summary><code>def create_package(*, body: Packages202111Request | Packages202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePackageResponse</code></summary>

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
try:
    response = client.packages.create_package()
    # TODO: Handle 'response' of type CreatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.create_package()
    # TODO: Handle 'response' of type CreatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackageErrorBody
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

**OnSuccess**: <code>[CreatePackageResponse](amazon_opensearch/models/create_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreatePackageErrorBody](amazon_opensearch/errors/create_package_error.py)&#93;</code>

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
<summary><code>def create_package1(*, body: Packages201511Request | Packages201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePackageResponse</code></summary>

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
try:
    response = client.packages.create_package1()
    # TODO: Handle 'response' of type CreatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackage1ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.create_package1()
    # TODO: Handle 'response' of type CreatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePackage1ErrorBody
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

**OnSuccess**: <code>[CreatePackageResponse](amazon_opensearch/models/create_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreatePackage1ErrorBody](amazon_opensearch/errors/create_package1_error.py)&#93;</code>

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
<summary><code>def delete_package(package_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeletePackageResponse</code></summary>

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
try:
    response = client.packages.delete_package("some example string")
    # TODO: Handle 'response' of type DeletePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.delete_package("some example string")
    # TODO: Handle 'response' of type DeletePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackageErrorBody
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

**OnSuccess**: <code>[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeletePackageErrorBody](amazon_opensearch/errors/delete_package_error.py)&#93;</code>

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
<summary><code>def delete_package1(package_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeletePackageResponse</code></summary>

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
try:
    response = client.packages.delete_package1("some example string")
    # TODO: Handle 'response' of type DeletePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackage1ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.delete_package1("some example string")
    # TODO: Handle 'response' of type DeletePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePackage1ErrorBody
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

**OnSuccess**: <code>[DeletePackageResponse](amazon_opensearch/models/delete_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeletePackage1ErrorBody](amazon_opensearch/errors/delete_package1_error.py)&#93;</code>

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
<summary><code>def describe_packages(*, body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribePackagesResponse</code></summary>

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
try:
    response = client.packages.describe_packages()
    # TODO: Handle 'response' of type DescribePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.describe_packages()
    # TODO: Handle 'response' of type DescribePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackagesErrorBody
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

**OnSuccess**: <code>[DescribePackagesResponse](amazon_opensearch/models/describe_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribePackagesErrorBody](amazon_opensearch/errors/describe_packages_error.py)&#93;</code>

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
<summary><code>def describe_packages1(*, body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EsDescribePackagesResponse</code></summary>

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
try:
    response = client.packages.describe_packages1()
    # TODO: Handle 'response' of type EsDescribePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackages1ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.describe_packages1()
    # TODO: Handle 'response' of type EsDescribePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePackages1ErrorBody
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

**OnSuccess**: <code>[EsDescribePackagesResponse](amazon_opensearch/models/es_describe_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribePackages1ErrorBody](amazon_opensearch/errors/describe_packages1_error.py)&#93;</code>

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
<summary><code>def dissociate_package(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DissociatePackageResponse</code></summary>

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
try:
    response = client.packages.dissociate_package("some example string", "some example string")
    # TODO: Handle 'response' of type DissociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.dissociate_package("some example string", "some example string")
    # TODO: Handle 'response' of type DissociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackageErrorBody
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

**OnSuccess**: <code>[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DissociatePackageErrorBody](amazon_opensearch/errors/dissociate_package_error.py)&#93;</code>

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
<summary><code>def dissociate_package1(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DissociatePackageResponse</code></summary>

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
try:
    response = client.packages.dissociate_package1("some example string", "some example string")
    # TODO: Handle 'response' of type DissociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackage1ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.dissociate_package1("some example string", "some example string")
    # TODO: Handle 'response' of type DissociatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackage1ErrorBody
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

**OnSuccess**: <code>[DissociatePackageResponse](amazon_opensearch/models/dissociate_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DissociatePackage1ErrorBody](amazon_opensearch/errors/dissociate_package1_error.py)&#93;</code>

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
<summary><code>def dissociate_packages(*, body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DissociatePackagesResponse</code></summary>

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
try:
    response = client.packages.dissociate_packages()
    # TODO: Handle 'response' of type DissociatePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.dissociate_packages()
    # TODO: Handle 'response' of type DissociatePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DissociatePackagesErrorBody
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

**OnSuccess**: <code>[DissociatePackagesResponse](amazon_opensearch/models/dissociate_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DissociatePackagesErrorBody](amazon_opensearch/errors/dissociate_packages_error.py)&#93;</code>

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
<summary><code>def get_package_version_history12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsGetPackageVersionHistoryResponse</code></summary>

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
try:
    response = client.packages.get_package_version_history12("some example string")
    # TODO: Handle 'response' of type EsGetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory12ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.get_package_version_history12("some example string")
    # TODO: Handle 'response' of type EsGetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory12ErrorBody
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

**OnSuccess**: <code>[EsGetPackageVersionHistoryResponse](amazon_opensearch/models/es_get_package_version_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPackageVersionHistory12ErrorBody](amazon_opensearch/errors/get_package_version_history12_error.py)&#93;</code>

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
<summary><code>def get_package_version_history2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPackageVersionHistoryResponse</code></summary>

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
try:
    response = client.packages.get_package_version_history2("some example string")
    # TODO: Handle 'response' of type GetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.get_package_version_history2("some example string")
    # TODO: Handle 'response' of type GetPackageVersionHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPackageVersionHistory2ErrorBody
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

**OnSuccess**: <code>[GetPackageVersionHistoryResponse](amazon_opensearch/models/get_package_version_history_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetPackageVersionHistory2ErrorBody](amazon_opensearch/errors/get_package_version_history2_error.py)&#93;</code>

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
<summary><code>def list_domains_for_package12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListDomainsForPackageResponse</code></summary>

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
try:
    response = client.packages.list_domains_for_package12("some example string")
    # TODO: Handle 'response' of type EsListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage12ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_domains_for_package12("some example string")
    # TODO: Handle 'response' of type EsListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage12ErrorBody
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

**OnSuccess**: <code>[EsListDomainsForPackageResponse](amazon_opensearch/models/es_list_domains_for_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainsForPackage12ErrorBody](amazon_opensearch/errors/list_domains_for_package12_error.py)&#93;</code>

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
<summary><code>def list_domains_for_package2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDomainsForPackageResponse</code></summary>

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
try:
    response = client.packages.list_domains_for_package2("some example string")
    # TODO: Handle 'response' of type ListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_domains_for_package2("some example string")
    # TODO: Handle 'response' of type ListDomainsForPackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDomainsForPackage2ErrorBody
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

**OnSuccess**: <code>[ListDomainsForPackageResponse](amazon_opensearch/models/list_domains_for_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListDomainsForPackage2ErrorBody](amazon_opensearch/errors/list_domains_for_package2_error.py)&#93;</code>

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
<summary><code>def list_packages_for_domain12(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EsListPackagesForDomainResponse</code></summary>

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
try:
    response = client.packages.list_packages_for_domain12("some example string")
    # TODO: Handle 'response' of type EsListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain12ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_packages_for_domain12("some example string")
    # TODO: Handle 'response' of type EsListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain12ErrorBody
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

**OnSuccess**: <code>[EsListPackagesForDomainResponse](amazon_opensearch/models/es_list_packages_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPackagesForDomain12ErrorBody](amazon_opensearch/errors/list_packages_for_domain12_error.py)&#93;</code>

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
<summary><code>def list_packages_for_domain2(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPackagesForDomainResponse</code></summary>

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
try:
    response = client.packages.list_packages_for_domain2("some example string")
    # TODO: Handle 'response' of type ListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain2ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.list_packages_for_domain2("some example string")
    # TODO: Handle 'response' of type ListPackagesForDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPackagesForDomain2ErrorBody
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

**OnSuccess**: <code>[ListPackagesForDomainResponse](amazon_opensearch/models/list_packages_for_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListPackagesForDomain2ErrorBody](amazon_opensearch/errors/list_packages_for_domain2_error.py)&#93;</code>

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
<summary><code>def update_package(*, body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageResponse</code></summary>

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
try:
    response = client.packages.update_package()
    # TODO: Handle 'response' of type UpdatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.update_package()
    # TODO: Handle 'response' of type UpdatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageErrorBody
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

**OnSuccess**: <code>[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdatePackageErrorBody](amazon_opensearch/errors/update_package_error.py)&#93;</code>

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
<summary><code>def update_package1(*, body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageResponse</code></summary>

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
try:
    response = client.packages.update_package1()
    # TODO: Handle 'response' of type UpdatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackage1ErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.update_package1()
    # TODO: Handle 'response' of type UpdatePackageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackage1ErrorBody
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

**OnSuccess**: <code>[UpdatePackageResponse](amazon_opensearch/models/update_package_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdatePackage1ErrorBody](amazon_opensearch/errors/update_package1_error.py)&#93;</code>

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
<summary><code>def update_package_scope(*, body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePackageScopeResponse</code></summary>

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
try:
    response = client.packages.update_package_scope()
    # TODO: Handle 'response' of type UpdatePackageScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageScopeErrorBody
```

**Async**

```python
try:
    response = await async_client.packages.update_package_scope()
    # TODO: Handle 'response' of type UpdatePackageScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePackageScopeErrorBody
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

**OnSuccess**: <code>[UpdatePackageScopeResponse](amazon_opensearch/models/update_package_scope_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdatePackageScopeErrorBody](amazon_opensearch/errors/update_package_scope_error.py)&#93;</code>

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
<summary><code>def add_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddReplicationPeerResponse</code></summary>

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
try:
    response = client.replication.add_replication_peer("some example string")
    # TODO: Handle 'response' of type AddReplicationPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddReplicationPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.add_replication_peer("some example string")
    # TODO: Handle 'response' of type AddReplicationPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddReplicationPeerErrorBody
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

**OnSuccess**: <code>[AddReplicationPeerResponse](amazon_opensearch/models/add_replication_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AddReplicationPeerErrorBody](amazon_opensearch/errors/add_replication_peer_error.py)&#93;</code>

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
<summary><code>def describe_domain_replication(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeDomainReplicationResponse</code></summary>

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
try:
    response = client.replication.describe_domain_replication("some example string")
    # TODO: Handle 'response' of type DescribeDomainReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.describe_domain_replication("some example string")
    # TODO: Handle 'response' of type DescribeDomainReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDomainReplicationErrorBody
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

**OnSuccess**: <code>[DescribeDomainReplicationResponse](amazon_opensearch/models/describe_domain_replication_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DescribeDomainReplicationErrorBody](amazon_opensearch/errors/describe_domain_replication_error.py)&#93;</code>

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
<summary><code>def failover_replication(domain_name: str, *, body: OpensearchDomainReplicationFailover202111Request | OpensearchDomainReplicationFailover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FailoverReplicationResponse</code></summary>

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
try:
    response = client.replication.failover_replication("some example string")
    # TODO: Handle 'response' of type FailoverReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.failover_replication("some example string")
    # TODO: Handle 'response' of type FailoverReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverReplicationErrorBody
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

**OnSuccess**: <code>[FailoverReplicationResponse](amazon_opensearch/models/failover_replication_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[FailoverReplicationErrorBody](amazon_opensearch/errors/failover_replication_error.py)&#93;</code>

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
<summary><code>def remove_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationRemovePeer202111Request | OpensearchDomainReplicationRemovePeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RemoveReplicationPeerResponse</code></summary>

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
try:
    response = client.replication.remove_replication_peer("some example string")
    # TODO: Handle 'response' of type RemoveReplicationPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveReplicationPeerErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.remove_replication_peer("some example string")
    # TODO: Handle 'response' of type RemoveReplicationPeerResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveReplicationPeerErrorBody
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

**OnSuccess**: <code>[RemoveReplicationPeerResponse](amazon_opensearch/models/remove_replication_peer_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RemoveReplicationPeerErrorBody](amazon_opensearch/errors/remove_replication_peer_error.py)&#93;</code>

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
<summary><code>def switchover_replication(domain_name: str, *, body: OpensearchDomainReplicationSwitchover202111Request | OpensearchDomainReplicationSwitchover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SwitchoverReplicationResponse</code></summary>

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
try:
    response = client.replication.switchover_replication("some example string")
    # TODO: Handle 'response' of type SwitchoverReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SwitchoverReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.switchover_replication("some example string")
    # TODO: Handle 'response' of type SwitchoverReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SwitchoverReplicationErrorBody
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

**OnSuccess**: <code>[SwitchoverReplicationResponse](amazon_opensearch/models/switchover_replication_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[SwitchoverReplicationErrorBody](amazon_opensearch/errors/switchover_replication_error.py)&#93;</code>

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
<summary><code>def create_security_config(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_config.create_security_config(
        XAmzTargetAmazonOpenSearchServiceSecurityConfigApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigErrorBody
```

**Async**

```python
try:
    await async_client.security_config.create_security_config(
        XAmzTargetAmazonOpenSearchServiceSecurityConfigApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateSecurityConfigErrorBody](amazon_opensearch/errors/create_security_config_error.py)&#93;</code>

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
<summary><code>def delete_security_config(x_amz_target: XAmzTargetDeleteSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_config.delete_security_config(
        XAmzTargetDeleteSecurityConfig.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigErrorBody
```

**Async**

```python
try:
    await async_client.security_config.delete_security_config(
        XAmzTargetDeleteSecurityConfig.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteSecurityConfigErrorBody](amazon_opensearch/errors/delete_security_config_error.py)&#93;</code>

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
<summary><code>def get_security_config(x_amz_target: XAmzTargetGetSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_config.get_security_config(XAmzTargetGetSecurityConfig.OPEN_SEARCH_SERVERLESS_GET_SECURITY_CONFIG)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSecurityConfigErrorBody
```

**Async**

```python
try:
    await async_client.security_config.get_security_config(
        XAmzTargetGetSecurityConfig.OPEN_SEARCH_SERVERLESS_GET_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSecurityConfigErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetSecurityConfigErrorBody](amazon_opensearch/errors/get_security_config_error.py)&#93;</code>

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
<summary><code>def list_security_configs(x_amz_target: XAmzTargetListSecurityConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_config.list_security_configs(
        XAmzTargetListSecurityConfigs.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_CONFIGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigsErrorBody
```

**Async**

```python
try:
    await async_client.security_config.list_security_configs(
        XAmzTargetListSecurityConfigs.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_CONFIGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListSecurityConfigsErrorBody](amazon_opensearch/errors/list_security_configs_error.py)&#93;</code>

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
<summary><code>def update_security_config(x_amz_target: XAmzTargetUpdateSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_config.update_security_config(
        XAmzTargetUpdateSecurityConfig.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSecurityConfigErrorBody
```

**Async**

```python
try:
    await async_client.security_config.update_security_config(
        XAmzTargetUpdateSecurityConfig.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_CONFIG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSecurityConfigErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateSecurityConfigErrorBody](amazon_opensearch/errors/update_security_config_error.py)&#93;</code>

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
<summary><code>def create_security_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_policy.create_security_policy(
        XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityPolicyErrorBody
```

**Async**

```python
try:
    await async_client.security_policy.create_security_policy(
        XAmzTargetAmazonOpenSearchServiceSecurityPolicyApi.OPEN_SEARCH_SERVERLESS_CREATE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[CreateSecurityPolicyErrorBody](amazon_opensearch/errors/create_security_policy_error.py)&#93;</code>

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
<summary><code>def delete_security_policy(x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_policy.delete_security_policy(
        XAmzTargetDeleteSecurityPolicy.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityPolicyErrorBody
```

**Async**

```python
try:
    await async_client.security_policy.delete_security_policy(
        XAmzTargetDeleteSecurityPolicy.OPEN_SEARCH_SERVERLESS_DELETE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[DeleteSecurityPolicyErrorBody](amazon_opensearch/errors/delete_security_policy_error.py)&#93;</code>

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
<summary><code>def get_security_policy(x_amz_target: XAmzTargetGetSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_policy.get_security_policy(XAmzTargetGetSecurityPolicy.OPEN_SEARCH_SERVERLESS_GET_SECURITY_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSecurityPolicyErrorBody
```

**Async**

```python
try:
    await async_client.security_policy.get_security_policy(
        XAmzTargetGetSecurityPolicy.OPEN_SEARCH_SERVERLESS_GET_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSecurityPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[GetSecurityPolicyErrorBody](amazon_opensearch/errors/get_security_policy_error.py)&#93;</code>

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
<summary><code>def list_security_policies(x_amz_target: XAmzTargetListSecurityPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_policy.list_security_policies(
        XAmzTargetListSecurityPolicies.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityPoliciesErrorBody
```

**Async**

```python
try:
    await async_client.security_policy.list_security_policies(
        XAmzTargetListSecurityPolicies.OPEN_SEARCH_SERVERLESS_LIST_SECURITY_POLICIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityPoliciesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListSecurityPoliciesErrorBody](amazon_opensearch/errors/list_security_policies_error.py)&#93;</code>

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
<summary><code>def update_security_policy(x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.security_policy.update_security_policy(
        XAmzTargetUpdateSecurityPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSecurityPolicyErrorBody
```

**Async**

```python
try:
    await async_client.security_policy.update_security_policy(
        XAmzTargetUpdateSecurityPolicy.OPEN_SEARCH_SERVERLESS_UPDATE_SECURITY_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSecurityPolicyErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[UpdateSecurityPolicyErrorBody](amazon_opensearch/errors/update_security_policy_error.py)&#93;</code>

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
<summary><code>def add_tags(*, body: Tags202111Request | Tags202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.tags.add_tags()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.add_tags()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AddTagsErrorBody](amazon_opensearch/errors/add_tags_error.py)&#93;</code>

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
<summary><code>def add_tags1(*, body: Tags201511Request | Tags201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.tags.add_tags1()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTags1ErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.add_tags1()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTags1ErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[AddTags1ErrorBody](amazon_opensearch/errors/add_tags1_error.py)&#93;</code>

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
<summary><code>def list_tags(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsResponse</code></summary>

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
try:
    response = client.tags.list_tags("some example string")
    # TODO: Handle 'response' of type ListTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags("some example string")
    # TODO: Handle 'response' of type ListTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsErrorBody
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

**OnSuccess**: <code>[ListTagsResponse](amazon_opensearch/models/list_tags_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListTagsErrorBody](amazon_opensearch/errors/list_tags_error.py)&#93;</code>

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
<summary><code>def list_tags1(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> EsListTagsResponse</code></summary>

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
try:
    response = client.tags.list_tags1("some example string")
    # TODO: Handle 'response' of type EsListTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTags1ErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags1("some example string")
    # TODO: Handle 'response' of type EsListTagsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTags1ErrorBody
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

**OnSuccess**: <code>[EsListTagsResponse](amazon_opensearch/models/es_list_tags_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListTags1ErrorBody](amazon_opensearch/errors/list_tags1_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource2(x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.list_tags_for_resource2(
        XAmzTargetAmazonOpenSearchServiceTagsApi.OPEN_SEARCH_SERVERLESS_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
try:
    await async_client.tags.list_tags_for_resource2(
        XAmzTargetAmazonOpenSearchServiceTagsApi.OPEN_SEARCH_SERVERLESS_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResource2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[ListTagsForResource2ErrorBody](amazon_opensearch/errors/list_tags_for_resource2_error.py)&#93;</code>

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
<summary><code>def remove_tags(*, body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.tags_removal.remove_tags()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags_removal.remove_tags()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RemoveTagsErrorBody](amazon_opensearch/errors/remove_tags_error.py)&#93;</code>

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
<summary><code>def remove_tags1(*, body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.tags_removal.remove_tags1()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTags1ErrorBody
```

**Async**

```python
try:
    response = await async_client.tags_removal.remove_tags1()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTags1ErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_opensearch/core/exceptions.py)&#91;[RemoveTags1ErrorBody](amazon_opensearch/errors/remove_tags1_error.py)&#93;</code>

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

