<!-- Generated file — do not edit; regenerated with the SDK. -->

# Collection — operations

Accessor: `client.collection` · Source: `amazon_opensearch/apis/collection.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.collection.batch_get_collection

- **Route**: `POST /#BatchGetCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_collection(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetCollectionErrorBody]`
- **Error**: `BatchGetCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_collection_api.py` |
| `BatchGetCollectionErrorBody` | `amazon_opensearch/errors/batch_get_collection_error.py` |

### client.collection.create_collection

- **Route**: `POST /#CreateCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_collection(x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCollectionErrorBody]`
- **Error**: `CreateCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCollectionOrStr` | `amazon_opensearch/models/enums/x_amz_target_create_collection.py` |
| `CreateCollectionErrorBody` | `amazon_opensearch/errors/create_collection_error.py` |

### client.collection.delete_collection

- **Route**: `POST /#DeleteCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_collection(x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCollectionErrorBody]`
- **Error**: `DeleteCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCollectionOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_collection.py` |
| `DeleteCollectionErrorBody` | `amazon_opensearch/errors/delete_collection_error.py` |

### client.collection.list_collections

- **Route**: `POST /#ListCollections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_collections(x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCollectionsErrorBody]`
- **Error**: `ListCollectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCollectionsOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_collections.py` |
| `ListCollectionsErrorBody` | `amazon_opensearch/errors/list_collections_error.py` |

### client.collection.update_collection

- **Route**: `POST /#UpdateCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_collection(x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCollectionErrorBody]`
- **Error**: `UpdateCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCollectionOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_collection.py` |
| `UpdateCollectionErrorBody` | `amazon_opensearch/errors/update_collection_error.py` |

