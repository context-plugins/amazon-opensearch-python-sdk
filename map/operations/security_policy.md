<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityPolicy — operations

Accessor: `client.security_policy` · Source: `amazon_opensearch/apis/security_policy.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_policy.create_security_policy

- **Route**: `POST /#CreateSecurityPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_security_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSecurityPolicyErrorBody]`
- **Error**: `CreateSecurityPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_security_policy_api.py` |
| `CreateSecurityPolicyErrorBody` | `amazon_opensearch/errors/create_security_policy_error.py` |

### client.security_policy.delete_security_policy

- **Route**: `POST /#DeleteSecurityPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_security_policy(x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSecurityPolicyErrorBody]`
- **Error**: `DeleteSecurityPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSecurityPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_security_policy.py` |
| `DeleteSecurityPolicyErrorBody` | `amazon_opensearch/errors/delete_security_policy_error.py` |

### client.security_policy.get_security_policy

- **Route**: `POST /#GetSecurityPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_security_policy(x_amz_target: XAmzTargetGetSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSecurityPolicyErrorBody]`
- **Error**: `GetSecurityPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSecurityPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_security_policy.py` |
| `GetSecurityPolicyErrorBody` | `amazon_opensearch/errors/get_security_policy_error.py` |

### client.security_policy.list_security_policies

- **Route**: `POST /#ListSecurityPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_policies(x_amz_target: XAmzTargetListSecurityPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSecurityPoliciesErrorBody]`
- **Error**: `ListSecurityPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSecurityPoliciesOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_security_policies.py` |
| `ListSecurityPoliciesErrorBody` | `amazon_opensearch/errors/list_security_policies_error.py` |

### client.security_policy.update_security_policy

- **Route**: `POST /#UpdateSecurityPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_policy(x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSecurityPolicyErrorBody]`
- **Error**: `UpdateSecurityPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSecurityPolicyOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_security_policy.py` |
| `UpdateSecurityPolicyErrorBody` | `amazon_opensearch/errors/update_security_policy_error.py` |

