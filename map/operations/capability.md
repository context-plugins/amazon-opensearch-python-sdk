<!-- Generated file — do not edit; regenerated with the SDK. -->

# Capability — operations

Accessor: `client.capability` · Source: `amazon_opensearch/apis/capability.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capability.deregister_capability

- **Route**: `DELETE /2021-01-01/opensearch/application/{applicationId}/capability/deregister/{capabilityName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def deregister_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `capability_name`
- **Params**: `application_id` — path `applicationId` · `capability_name` — path `capabilityName`
- **Returns (parsed)**: `DeregisterCapabilityResponse`
- **Returns (raw)**: `ApiResult[DeregisterCapabilityResponse, DeregisterCapabilityErrorBody]`
- **Error**: `DeregisterCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeregisterCapabilityResponse` | `amazon_opensearch/models/deregister_capability_response.py` |
| `DeregisterCapabilityErrorBody` | `amazon_opensearch/errors/deregister_capability_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.capability.get_capability

- **Route**: `GET /2021-01-01/opensearch/application/{applicationId}/capability/{capabilityName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_capability(application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `capability_name`
- **Params**: `application_id` — path `applicationId` · `capability_name` — path `capabilityName`
- **Returns (parsed)**: `GetCapabilityResponse`
- **Returns (raw)**: `ApiResult[GetCapabilityResponse, GetCapabilityErrorBody]`
- **Error**: `GetCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCapabilityResponse` | `amazon_opensearch/models/get_capability_response.py` |
| `GetCapabilityErrorBody` | `amazon_opensearch/errors/get_capability_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.capability.register_capability

- **Route**: `POST /2021-01-01/opensearch/application/{applicationId}/capability/register`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def register_capability(application_id: str, *, body: OpensearchApplicationCapabilityRegister202111Request | OpensearchApplicationCapabilityRegister202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `RegisterCapabilityResponse`
- **Returns (raw)**: `ApiResult[RegisterCapabilityResponse, RegisterCapabilityErrorBody]`
- **Error**: `RegisterCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplicationCapabilityRegister202111Request` | `amazon_opensearch/models/opensearch_application_capability_register202111_request.py` |
| `OpensearchApplicationCapabilityRegister202111RequestDict` | `amazon_opensearch/models/opensearch_application_capability_register202111_request.py` |
| `RegisterCapabilityResponse` | `amazon_opensearch/models/register_capability_response.py` |
| `RegisterCapabilityErrorBody` | `amazon_opensearch/errors/register_capability_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_opensearch/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

