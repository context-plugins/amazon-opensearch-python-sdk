<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSourceApi — operations

Accessor: `client.data_source_api` · Source: `amazon_opensearch/apis/data_source_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_source_api.add_data_source

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/dataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def add_data_source(domain_name: str, *, body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AddDataSourceResponse`
- **Returns (raw)**: `ApiResult[AddDataSourceResponse, AddDataSourceErrorBody]`
- **Error**: `AddDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainDataSource202111Request` | `amazon_opensearch/models/opensearch_domain_data_source202111_request.py` |
| `OpensearchDomainDataSource202111RequestDict` | `amazon_opensearch/models/opensearch_domain_data_source202111_request.py` |
| `AddDataSourceResponse` | `amazon_opensearch/models/add_data_source_response.py` |
| `AddDataSourceErrorBody` | `amazon_opensearch/errors/add_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.data_source_api.delete_data_source

- **Route**: `DELETE /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `name`
- **Params**: `domain_name` — path `DomainName` · `name` — path `Name`
- **Returns (parsed)**: `DeleteDataSourceResponse`
- **Returns (raw)**: `ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]`
- **Error**: `DeleteDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataSourceResponse` | `amazon_opensearch/models/delete_data_source_response.py` |
| `DeleteDataSourceErrorBody` | `amazon_opensearch/errors/delete_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.data_source_api.get_data_source

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_data_source(domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `name`
- **Params**: `domain_name` — path `DomainName` · `name` — path `Name`
- **Returns (parsed)**: `GetDataSourceResponse`
- **Returns (raw)**: `ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]`
- **Error**: `GetDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataSourceResponse` | `amazon_opensearch/models/get_data_source_response.py` |
| `GetDataSourceErrorBody` | `amazon_opensearch/errors/get_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.data_source_api.list_data_sources

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/dataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_data_sources(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `ListDataSourcesResponse`
- **Returns (raw)**: `ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]`
- **Error**: `ListDataSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataSourcesResponse` | `amazon_opensearch/models/list_data_sources_response.py` |
| `ListDataSourcesErrorBody` | `amazon_opensearch/errors/list_data_sources_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.data_source_api.update_data_source

- **Route**: `PUT /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_data_source(domain_name: str, name: str, *, body: OpensearchDomainDataSource202111RequestUpdateDataSource | OpensearchDomainDataSource202111RequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `name`
- **Params**: `domain_name` — path `DomainName` · `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataSourceResponse`
- **Returns (raw)**: `ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]`
- **Error**: `UpdateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainDataSource202111RequestUpdateDataSource` | `amazon_opensearch/models/opensearch_domain_data_source202111_request_update_data_source.py` |
| `OpensearchDomainDataSource202111RequestUpdateDataSourceDict` | `amazon_opensearch/models/opensearch_domain_data_source202111_request_update_data_source.py` |
| `UpdateDataSourceResponse` | `amazon_opensearch/models/update_data_source_response.py` |
| `UpdateDataSourceErrorBody` | `amazon_opensearch/errors/update_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

