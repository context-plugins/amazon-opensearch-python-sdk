<!-- Generated file — do not edit; regenerated with the SDK. -->

# LifecyclePolicy — operations

Accessor: `client.lifecycle_policy` · Source: `amazon_opensearch/apis/lifecycle_policy.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lifecycle_policy.batch_get_lifecycle_policy

- **Route**: `POST /#BatchGetLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetLifecyclePolicyErrorBody]`
- **Error**: `BatchGetLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_lifecycle_policy_api.py` |
| `BatchGetLifecyclePolicyErrorBody` | `amazon_opensearch/errors/batch_get_lifecycle_policy_error.py` |

### client.lifecycle_policy.create_lifecycle_policy

- **Route**: `POST /#CreateLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_lifecycle_policy(x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLifecyclePolicyErrorBody]`
- **Error**: `CreateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLifecyclePolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_create_lifecycle_policy.py` |
| `CreateLifecyclePolicyErrorBody` | `amazon_opensearch/errors/create_lifecycle_policy_error.py` |

### client.lifecycle_policy.delete_lifecycle_policy

- **Route**: `POST /#DeleteLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_lifecycle_policy(x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLifecyclePolicyErrorBody]`
- **Error**: `DeleteLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLifecyclePolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_lifecycle_policy.py` |
| `DeleteLifecyclePolicyErrorBody` | `amazon_opensearch/errors/delete_lifecycle_policy_error.py` |

### client.lifecycle_policy.list_lifecycle_policies

- **Route**: `POST /#ListLifecyclePolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_lifecycle_policies(x_amz_target: XAmzTargetListLifecyclePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLifecyclePoliciesErrorBody]`
- **Error**: `ListLifecyclePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLifecyclePoliciesOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_lifecycle_policies.py` |
| `ListLifecyclePoliciesErrorBody` | `amazon_opensearch/errors/list_lifecycle_policies_error.py` |

### client.lifecycle_policy.update_lifecycle_policy

- **Route**: `POST /#UpdateLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_lifecycle_policy(x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLifecyclePolicyErrorBody]`
- **Error**: `UpdateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLifecyclePolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_lifecycle_policy.py` |
| `UpdateLifecyclePolicyErrorBody` | `amazon_opensearch/errors/update_lifecycle_policy_error.py` |

