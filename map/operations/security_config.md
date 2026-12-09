<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityConfig — operations

Accessor: `client.security_config` · Source: `amazon_opensearch/apis/security_config.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_config.create_security_config

- **Route**: `POST /#CreateSecurityConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_security_config(x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSecurityConfigErrorBody]`
- **Error**: `CreateSecurityConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_security_config_api.py` |
| `CreateSecurityConfigErrorBody` | `amazon_opensearch/errors/create_security_config_error.py` |

### client.security_config.delete_security_config

- **Route**: `POST /#DeleteSecurityConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_security_config(x_amz_target: XAmzTargetDeleteSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSecurityConfigErrorBody]`
- **Error**: `DeleteSecurityConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSecurityConfigOrStr` | `amazon_opensearch/models/enums/x_amz_target_delete_security_config.py` |
| `DeleteSecurityConfigErrorBody` | `amazon_opensearch/errors/delete_security_config_error.py` |

### client.security_config.get_security_config

- **Route**: `POST /#GetSecurityConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_security_config(x_amz_target: XAmzTargetGetSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSecurityConfigErrorBody]`
- **Error**: `GetSecurityConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSecurityConfigOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_security_config.py` |
| `GetSecurityConfigErrorBody` | `amazon_opensearch/errors/get_security_config_error.py` |

### client.security_config.list_security_configs

- **Route**: `POST /#ListSecurityConfigs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_configs(x_amz_target: XAmzTargetListSecurityConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSecurityConfigsErrorBody]`
- **Error**: `ListSecurityConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSecurityConfigsOrStr` | `amazon_opensearch/models/enums/x_amz_target_list_security_configs.py` |
| `ListSecurityConfigsErrorBody` | `amazon_opensearch/errors/list_security_configs_error.py` |

### client.security_config.update_security_config

- **Route**: `POST /#UpdateSecurityConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_config(x_amz_target: XAmzTargetUpdateSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSecurityConfigErrorBody]`
- **Error**: `UpdateSecurityConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSecurityConfigOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_security_config.py` |
| `UpdateSecurityConfigErrorBody` | `amazon_opensearch/errors/update_security_config_error.py` |

