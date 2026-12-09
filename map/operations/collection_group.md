<!-- Generated file — do not edit; regenerated with the SDK. -->

# CollectionGroup — operations

Accessor: `client.collection_group` · Source: `amazon_opensearch/apis/collection_group.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.collection_group.batch_get_collection_group

- **Route**: `POST /#BatchGetCollectionGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_collection_group(x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetCollectionGroupErrorBody]`
- **Error**: `BatchGetCollectionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_collection_group_api.py` |
| `BatchGetCollectionGroupErrorBody` | `amazon_opensearch/errors/batch_get_collection_group_error.py` |

### client.collection_group.create_collection_group

- **Route**: `POST /#CreateCollectionGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_collection_group(x_amz_target: XAmzTargetCreateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCollectionGroupErrorBody]`
- **Error**: `CreateCollectionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCollectionGroupOrStr` | `amazon_opensearch/models/enums/x_amz_target_create_collection_group.py` |
| `CreateCollectionGroupErrorBody` | `amazon_opensearch/errors/create_collection_group_error.py` |

### client.collection_group.delete_collection_group

- **Route**: `POST /#DeleteCollectionGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_collection_group(x_amz_target: XAmzTargetDeleteCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCollectionGroupErrorBody]`
- **Error**: `DeleteCollectionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCollectionGroupOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_collection_group.py` |
| `DeleteCollectionGroupErrorBody` | `amazon_opensearch/errors/delete_collection_group_error.py` |

### client.collection_group.list_collection_groups

- **Route**: `POST /#ListCollectionGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_collection_groups(x_amz_target: XAmzTargetListCollectionGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCollectionGroupsErrorBody]`
- **Error**: `ListCollectionGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCollectionGroupsOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_collection_groups.py` |
| `ListCollectionGroupsErrorBody` | `amazon_opensearch/errors/list_collection_groups_error.py` |

### client.collection_group.update_collection_group

- **Route**: `POST /#UpdateCollectionGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_collection_group(x_amz_target: XAmzTargetUpdateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCollectionGroupErrorBody]`
- **Error**: `UpdateCollectionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCollectionGroupOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_collection_group.py` |
| `UpdateCollectionGroupErrorBody` | `amazon_opensearch/errors/update_collection_group_error.py` |

