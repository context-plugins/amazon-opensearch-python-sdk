<!-- Generated file — do not edit; regenerated with the SDK. -->

# Config — operations

Accessor: `client.config` · Source: `amazon_opensearch/apis/config.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.config.cancel_domain_config_change

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/config/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def cancel_domain_config_change(domain_name: str, *, body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CancelDomainConfigChangeResponse`
- **Returns (raw)**: `ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChangeErrorBody]`
- **Error**: `CancelDomainConfigChangeErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainConfigCancel202111Request` | `amazon_opensearch/models/opensearch_domain_config_cancel202111_request.py` |
| `OpensearchDomainConfigCancel202111RequestDict` | `amazon_opensearch/models/opensearch_domain_config_cancel202111_request.py` |
| `CancelDomainConfigChangeResponse` | `amazon_opensearch/models/cancel_domain_config_change_response.py` |
| `CancelDomainConfigChangeErrorBody` | `amazon_opensearch/errors/cancel_domain_config_change_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.config.cancel_domain_config_change1

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/config/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def cancel_domain_config_change1(domain_name: str, *, body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CancelDomainConfigChangeResponse`
- **Returns (raw)**: `ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChange1ErrorBody]`
- **Error**: `CancelDomainConfigChange1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainConfigCancel201511Request` | `amazon_opensearch/models/es_domain_config_cancel201511_request.py` |
| `EsDomainConfigCancel201511RequestDict` | `amazon_opensearch/models/es_domain_config_cancel201511_request.py` |
| `CancelDomainConfigChangeResponse` | `amazon_opensearch/models/cancel_domain_config_change_response.py` |
| `CancelDomainConfigChange1ErrorBody` | `amazon_opensearch/errors/cancel_domain_config_change1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.config.describe_domain_config

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeDomainConfigResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainConfigResponse, DescribeDomainConfigErrorBody]`
- **Error**: `DescribeDomainConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainConfigResponse` | `amazon_opensearch/models/describe_domain_config_response.py` |
| `DescribeDomainConfigErrorBody` | `amazon_opensearch/errors/describe_domain_config_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.config.describe_elasticsearch_domain_config

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_elasticsearch_domain_config(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeElasticsearchDomainConfigResponse`
- **Returns (raw)**: `ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfigErrorBody]`
- **Error**: `DescribeElasticsearchDomainConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeElasticsearchDomainConfigResponse` | `amazon_opensearch/models/describe_elasticsearch_domain_config_response.py` |
| `DescribeElasticsearchDomainConfigErrorBody` | `amazon_opensearch/errors/describe_elasticsearch_domain_config_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.config.update_domain_config

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_domain_config(domain_name: str, *, body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainConfigResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainConfigResponse, UpdateDomainConfigErrorBody]`
- **Error**: `UpdateDomainConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainConfig202111Request` | `amazon_opensearch/models/opensearch_domain_config202111_request.py` |
| `OpensearchDomainConfig202111RequestDict` | `amazon_opensearch/models/opensearch_domain_config202111_request.py` |
| `UpdateDomainConfigResponse` | `amazon_opensearch/models/update_domain_config_response.py` |
| `UpdateDomainConfigErrorBody` | `amazon_opensearch/errors/update_domain_config_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.config.update_elasticsearch_domain_config

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_elasticsearch_domain_config(domain_name: str, *, body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateElasticsearchDomainConfigResponse`
- **Returns (raw)**: `ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfigErrorBody]`
- **Error**: `UpdateElasticsearchDomainConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainConfig201511Request` | `amazon_opensearch/models/es_domain_config201511_request.py` |
| `EsDomainConfig201511RequestDict` | `amazon_opensearch/models/es_domain_config201511_request.py` |
| `UpdateElasticsearchDomainConfigResponse` | `amazon_opensearch/models/update_elasticsearch_domain_config_response.py` |
| `UpdateElasticsearchDomainConfigErrorBody` | `amazon_opensearch/errors/update_elasticsearch_domain_config_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

