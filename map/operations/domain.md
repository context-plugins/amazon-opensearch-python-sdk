<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domain — operations

Accessor: `client.domain` · Source: `amazon_opensearch/apis/domain.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain.list_domain_names

- **Route**: `GET /2021-01-01/domain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domain_names(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `engine_type` — query `engineType`
- **Returns (parsed)**: `ListDomainNamesResponse`
- **Returns (raw)**: `ApiResult[ListDomainNamesResponse, ListDomainNamesErrorBody]`
- **Error**: `ListDomainNamesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EngineTypeListDomainNamesOrStr` | `amazon_opensearch/models/enums/engine_type_list_domain_names.py` |
| `ListDomainNamesResponse` | `amazon_opensearch/models/list_domain_names_response.py` |
| `ListDomainNamesErrorBody` | `amazon_opensearch/errors/list_domain_names_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |

### client.domain.list_domain_names1

- **Route**: `GET /2015-01-01/domain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domain_names1(*, engine_type: EngineTypeListDomainNamesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `engine_type` — query `engineType`
- **Returns (parsed)**: `EsListDomainNamesResponse`
- **Returns (raw)**: `ApiResult[EsListDomainNamesResponse, ListDomainNames1ErrorBody]`
- **Error**: `ListDomainNames1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EngineTypeListDomainNamesOrStr` | `amazon_opensearch/models/enums/engine_type_list_domain_names.py` |
| `EsListDomainNamesResponse` | `amazon_opensearch/models/es_list_domain_names_response.py` |
| `ListDomainNames1ErrorBody` | `amazon_opensearch/errors/list_domain_names1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |

### client.domain.list_domains_for_package

- **Route**: `GET /2021-01-01/packages/{PackageID}/domains`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domains_for_package(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDomainsForPackageResponse`
- **Returns (raw)**: `ApiResult[ListDomainsForPackageResponse, ListDomainsForPackageErrorBody]`
- **Error**: `ListDomainsForPackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainsForPackageResponse` | `amazon_opensearch/models/list_domains_for_package_response.py` |
| `ListDomainsForPackageErrorBody` | `amazon_opensearch/errors/list_domains_for_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.domain.list_domains_for_package1

- **Route**: `GET /2015-01-01/packages/{PackageID}/domains`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domains_for_package1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListDomainsForPackageResponse`
- **Returns (raw)**: `ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage1ErrorBody]`
- **Error**: `ListDomainsForPackage1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListDomainsForPackageResponse` | `amazon_opensearch/models/es_list_domains_for_package_response.py` |
| `ListDomainsForPackage1ErrorBody` | `amazon_opensearch/errors/list_domains_for_package1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.domain.list_packages_for_domain

- **Route**: `GET /2021-01-01/domain/{DomainName}/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_packages_for_domain(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPackagesForDomainResponse`
- **Returns (raw)**: `ApiResult[ListPackagesForDomainResponse, ListPackagesForDomainErrorBody]`
- **Error**: `ListPackagesForDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPackagesForDomainResponse` | `amazon_opensearch/models/list_packages_for_domain_response.py` |
| `ListPackagesForDomainErrorBody` | `amazon_opensearch/errors/list_packages_for_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.domain.list_packages_for_domain1

- **Route**: `GET /2015-01-01/domain/{DomainName}/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_packages_for_domain1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListPackagesForDomainResponse`
- **Returns (raw)**: `ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain1ErrorBody]`
- **Error**: `ListPackagesForDomain1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListPackagesForDomainResponse` | `amazon_opensearch/models/es_list_packages_for_domain_response.py` |
| `ListPackagesForDomain1ErrorBody` | `amazon_opensearch/errors/list_packages_for_domain1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

