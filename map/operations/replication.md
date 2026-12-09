<!-- Generated file — do not edit; regenerated with the SDK. -->

# Replication — operations

Accessor: `client.replication` · Source: `amazon_opensearch/apis/replication.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication.add_replication_peer

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/addPeer`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def add_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AddReplicationPeerResponse`
- **Returns (raw)**: `ApiResult[AddReplicationPeerResponse, AddReplicationPeerErrorBody]`
- **Error**: `AddReplicationPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainReplicationAddPeer202111Request` | `amazon_opensearch/models/opensearch_domain_replication_add_peer202111_request.py` |
| `OpensearchDomainReplicationAddPeer202111RequestDict` | `amazon_opensearch/models/opensearch_domain_replication_add_peer202111_request.py` |
| `AddReplicationPeerResponse` | `amazon_opensearch/models/add_replication_peer_response.py` |
| `AddReplicationPeerErrorBody` | `amazon_opensearch/errors/add_replication_peer_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.replication.describe_domain_replication

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/replication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_replication(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeDomainReplicationResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainReplicationResponse, DescribeDomainReplicationErrorBody]`
- **Error**: `DescribeDomainReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainReplicationResponse` | `amazon_opensearch/models/describe_domain_replication_response.py` |
| `DescribeDomainReplicationErrorBody` | `amazon_opensearch/errors/describe_domain_replication_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.replication.failover_replication

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/failover`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def failover_replication(domain_name: str, *, body: OpensearchDomainReplicationFailover202111Request | OpensearchDomainReplicationFailover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `FailoverReplicationResponse`
- **Returns (raw)**: `ApiResult[FailoverReplicationResponse, FailoverReplicationErrorBody]`
- **Error**: `FailoverReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainReplicationFailover202111Request` | `amazon_opensearch/models/opensearch_domain_replication_failover202111_request.py` |
| `OpensearchDomainReplicationFailover202111RequestDict` | `amazon_opensearch/models/opensearch_domain_replication_failover202111_request.py` |
| `FailoverReplicationResponse` | `amazon_opensearch/models/failover_replication_response.py` |
| `FailoverReplicationErrorBody` | `amazon_opensearch/errors/failover_replication_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.replication.remove_replication_peer

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/removePeer`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def remove_replication_peer(domain_name: str, *, body: OpensearchDomainReplicationRemovePeer202111Request | OpensearchDomainReplicationRemovePeer202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `RemoveReplicationPeerResponse`
- **Returns (raw)**: `ApiResult[RemoveReplicationPeerResponse, RemoveReplicationPeerErrorBody]`
- **Error**: `RemoveReplicationPeerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainReplicationRemovePeer202111Request` | `amazon_opensearch/models/opensearch_domain_replication_remove_peer202111_request.py` |
| `OpensearchDomainReplicationRemovePeer202111RequestDict` | `amazon_opensearch/models/opensearch_domain_replication_remove_peer202111_request.py` |
| `RemoveReplicationPeerResponse` | `amazon_opensearch/models/remove_replication_peer_response.py` |
| `RemoveReplicationPeerErrorBody` | `amazon_opensearch/errors/remove_replication_peer_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.replication.switchover_replication

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/switchover`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def switchover_replication(domain_name: str, *, body: OpensearchDomainReplicationSwitchover202111Request | OpensearchDomainReplicationSwitchover202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `SwitchoverReplicationResponse`
- **Returns (raw)**: `ApiResult[SwitchoverReplicationResponse, SwitchoverReplicationErrorBody]`
- **Error**: `SwitchoverReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainReplicationSwitchover202111Request` | `amazon_opensearch/models/opensearch_domain_replication_switchover202111_request.py` |
| `OpensearchDomainReplicationSwitchover202111RequestDict` | `amazon_opensearch/models/opensearch_domain_replication_switchover202111_request.py` |
| `SwitchoverReplicationResponse` | `amazon_opensearch/models/switchover_replication_response.py` |
| `SwitchoverReplicationErrorBody` | `amazon_opensearch/errors/switchover_replication_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

