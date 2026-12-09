<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagsRemoval — operations

Accessor: `client.tags_removal` · Source: `amazon_opensearch/apis/tags_removal.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags_removal.remove_tags

- **Route**: `POST /2021-01-01/tags-removal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def remove_tags(*, body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RemoveTagsErrorBody]`
- **Error**: `RemoveTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRemoval202111Request` | `amazon_opensearch/models/tags_removal202111_request.py` |
| `TagsRemoval202111RequestDict` | `amazon_opensearch/models/tags_removal202111_request.py` |
| `RemoveTagsErrorBody` | `amazon_opensearch/errors/remove_tags_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.tags_removal.remove_tags1

- **Route**: `POST /2015-01-01/tags-removal`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def remove_tags1(*, body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RemoveTags1ErrorBody]`
- **Error**: `RemoveTags1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRemoval201511Request` | `amazon_opensearch/models/tags_removal201511_request.py` |
| `TagsRemoval201511RequestDict` | `amazon_opensearch/models/tags_removal201511_request.py` |
| `RemoveTags1ErrorBody` | `amazon_opensearch/errors/remove_tags1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

