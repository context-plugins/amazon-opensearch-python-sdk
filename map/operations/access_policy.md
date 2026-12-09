<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessPolicy — operations

Accessor: `client.access_policy` · Source: `amazon_opensearch/apis/access_policy.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_policy.create_access_policy

- **Route**: `POST /#CreateAccessPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_access_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAccessPolicyErrorBody]`
- **Error**: `CreateAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_opensearch/models/enums/x_amz_target.py` |
| `CreateAccessPolicyErrorBody` | `amazon_opensearch/errors/create_access_policy_error.py` |

### client.access_policy.delete_access_policy

- **Route**: `POST /#DeleteAccessPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_access_policy(x_amz_target: XAmzTargetDeleteAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessPolicyErrorBody]`
- **Error**: `DeleteAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAccessPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_access_policy.py` |
| `DeleteAccessPolicyErrorBody` | `amazon_opensearch/errors/delete_access_policy_error.py` |

### client.access_policy.get_access_policy

- **Route**: `POST /#GetAccessPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_access_policy(x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccessPolicyErrorBody]`
- **Error**: `GetAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccessPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_access_policy.py` |
| `GetAccessPolicyErrorBody` | `amazon_opensearch/errors/get_access_policy_error.py` |

### client.access_policy.list_access_policies

- **Route**: `POST /#ListAccessPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_access_policies(x_amz_target: XAmzTargetListAccessPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccessPoliciesErrorBody]`
- **Error**: `ListAccessPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccessPoliciesOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_access_policies.py` |
| `ListAccessPoliciesErrorBody` | `amazon_opensearch/errors/list_access_policies_error.py` |

### client.access_policy.update_access_policy

- **Route**: `POST /#UpdateAccessPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_access_policy(x_amz_target: XAmzTargetUpdateAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAccessPolicyErrorBody]`
- **Error**: `UpdateAccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAccessPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_access_policy.py` |
| `UpdateAccessPolicyErrorBody` | `amazon_opensearch/errors/update_access_policy_error.py` |

