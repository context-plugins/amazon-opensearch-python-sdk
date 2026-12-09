<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_opensearch/apis/tags.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.add_tags

- **Route**: `POST /2021-01-01/tags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def add_tags(*, body: Tags202111Request | Tags202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AddTagsErrorBody]`
- **Error**: `AddTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `LimitExceededException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Tags202111Request` | `amazon_opensearch/models/tags202111_request.py` |
| `Tags202111RequestDict` | `amazon_opensearch/models/tags202111_request.py` |
| `AddTagsErrorBody` | `amazon_opensearch/errors/add_tags_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `LimitExceededException` | `amazon_opensearch/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.tags.add_tags1

- **Route**: `POST /2015-01-01/tags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def add_tags1(*, body: Tags201511Request | Tags201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AddTags1ErrorBody]`
- **Error**: `AddTags1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `LimitExceededException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Tags201511Request` | `amazon_opensearch/models/tags201511_request.py` |
| `Tags201511RequestDict` | `amazon_opensearch/models/tags201511_request.py` |
| `AddTags1ErrorBody` | `amazon_opensearch/errors/add_tags1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `LimitExceededException` | `amazon_opensearch/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.tags.list_tags

- **Route**: `GET /2021-01-01/tags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_tags(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query
- **Returns (parsed)**: `ListTagsResponse`
- **Returns (raw)**: `ApiResult[ListTagsResponse, ListTagsErrorBody]`
- **Error**: `ListTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsResponse` | `amazon_opensearch/models/list_tags_response.py` |
| `ListTagsErrorBody` | `amazon_opensearch/errors/list_tags_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.tags.list_tags1

- **Route**: `GET /2015-01-01/tags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_tags1(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query
- **Returns (parsed)**: `EsListTagsResponse`
- **Returns (raw)**: `ApiResult[EsListTagsResponse, ListTags1ErrorBody]`
- **Error**: `ListTags1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListTagsResponse` | `amazon_opensearch/models/es_list_tags_response.py` |
| `ListTags1ErrorBody` | `amazon_opensearch/errors/list_tags1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.tags.list_tags_for_resource2

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource2(x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResource2ErrorBody]`
- **Error**: `ListTagsForResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceTagsApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_tags_api.py` |
| `ListTagsForResource2ErrorBody` | `amazon_opensearch/errors/list_tags_for_resource2_error.py` |

