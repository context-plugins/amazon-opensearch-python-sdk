<!-- Generated file — do not edit; regenerated with the SDK. -->

# Index — operations

Accessor: `client.index` · Source: `amazon_opensearch/apis/index.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.index.create_index

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/index`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_index(domain_name: str, *, body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateIndexResponse`
- **Returns (raw)**: `ApiResult[CreateIndexResponse, CreateIndexErrorBody]`
- **Error**: `CreateIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainIndex202111Request` | `amazon_opensearch/models/opensearch_domain_index202111_request.py` |
| `OpensearchDomainIndex202111RequestDict` | `amazon_opensearch/models/opensearch_domain_index202111_request.py` |
| `CreateIndexResponse` | `amazon_opensearch/models/create_index_response.py` |
| `CreateIndexErrorBody` | `amazon_opensearch/errors/create_index_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `ThrottlingException` | `amazon_opensearch/models/throttling_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.index.create_index_amazon_open_search_service_index_api

- **Route**: `POST /#CreateIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIndexAmazonOpenSearchServiceIndexApiErrorBody]`
- **Error**: `CreateIndexAmazonOpenSearchServiceIndexApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceIndexApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_index_api.py` |
| `CreateIndexAmazonOpenSearchServiceIndexApiErrorBody` | `amazon_opensearch/errors/create_index_amazon_open_search_service_index_api_error.py` |

### client.index.delete_index

- **Route**: `DELETE /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `index_name`
- **Params**: `domain_name` — path `DomainName` · `index_name` — path `IndexName`
- **Returns (parsed)**: `DeleteIndexResponse`
- **Returns (raw)**: `ApiResult[DeleteIndexResponse, DeleteIndexErrorBody]`
- **Error**: `DeleteIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIndexResponse` | `amazon_opensearch/models/delete_index_response.py` |
| `DeleteIndexErrorBody` | `amazon_opensearch/errors/delete_index_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `ThrottlingException` | `amazon_opensearch/models/throttling_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.index.delete_index_amazon_open_search_service_index_api

- **Route**: `POST /#DeleteIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody]`
- **Error**: `DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIndexOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_index.py` |
| `DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody` | `amazon_opensearch/errors/delete_index_amazon_open_search_service_index_api_error.py` |

### client.index.get_index

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_index(domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `index_name`
- **Params**: `domain_name` — path `DomainName` · `index_name` — path `IndexName`
- **Returns (parsed)**: `GetIndexResponse`
- **Returns (raw)**: `ApiResult[GetIndexResponse, GetIndexErrorBody]`
- **Error**: `GetIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIndexResponse` | `amazon_opensearch/models/get_index_response.py` |
| `GetIndexErrorBody` | `amazon_opensearch/errors/get_index_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `ThrottlingException` | `amazon_opensearch/models/throttling_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.index.get_index_amazon_open_search_service_index_api

- **Route**: `POST /#GetIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIndexAmazonOpenSearchServiceIndexApiErrorBody]`
- **Error**: `GetIndexAmazonOpenSearchServiceIndexApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIndexOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_index.py` |
| `GetIndexAmazonOpenSearchServiceIndexApiErrorBody` | `amazon_opensearch/errors/get_index_amazon_open_search_service_index_api_error.py` |

### client.index.update_index

- **Route**: `PUT /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_index(domain_name: str, index_name: str, *, body: OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `index_name`
- **Params**: `domain_name` — path `DomainName` · `index_name` — path `IndexName` · `body` — JSON body
- **Returns (parsed)**: `UpdateIndexResponse`
- **Returns (raw)**: `ApiResult[UpdateIndexResponse, UpdateIndexErrorBody]`
- **Error**: `UpdateIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainIndex202111RequestUpdateIndex` | `amazon_opensearch/models/opensearch_domain_index202111_request_update_index.py` |
| `OpensearchDomainIndex202111RequestUpdateIndexDict` | `amazon_opensearch/models/opensearch_domain_index202111_request_update_index.py` |
| `UpdateIndexResponse` | `amazon_opensearch/models/update_index_response.py` |
| `UpdateIndexErrorBody` | `amazon_opensearch/errors/update_index_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `ThrottlingException` | `amazon_opensearch/models/throttling_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.index.update_index_amazon_open_search_service_index_api

- **Route**: `POST /#UpdateIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_index_amazon_open_search_service_index_api(x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody]`
- **Error**: `UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateIndexOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_index.py` |
| `UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody` | `amazon_opensearch/errors/update_index_amazon_open_search_service_index_api_error.py` |

