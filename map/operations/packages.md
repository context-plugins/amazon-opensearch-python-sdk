<!-- Generated file — do not edit; regenerated with the SDK. -->

# Packages — operations

Accessor: `client.packages` · Source: `amazon_opensearch/apis/packages.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.packages.associate_package

- **Route**: `POST /2021-01-01/packages/associate/{PackageID}/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def associate_package(package_id: str, domain_name: str, *, body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`, `domain_name`
- **Params**: `package_id` — path `PackageID` · `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AssociatePackageResponse`
- **Returns (raw)**: `ApiResult[AssociatePackageResponse, AssociatePackageErrorBody]`
- **Error**: `AssociatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesAssociate202111Request` | `amazon_opensearch/models/packages_associate202111_request.py` |
| `PackagesAssociate202111RequestDict` | `amazon_opensearch/models/packages_associate202111_request.py` |
| `AssociatePackageResponse` | `amazon_opensearch/models/associate_package_response.py` |
| `AssociatePackageErrorBody` | `amazon_opensearch/errors/associate_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.associate_package_amazon_open_search_service_packages_api

- **Route**: `POST /2015-01-01/packages/associate/{PackageID}/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def associate_package_amazon_open_search_service_packages_api(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`, `domain_name`
- **Params**: `package_id` — path `PackageID` · `domain_name` — path `DomainName`
- **Returns (parsed)**: `AssociatePackageResponse`
- **Returns (raw)**: `ApiResult[AssociatePackageResponse, AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody]`
- **Error**: `AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociatePackageResponse` | `amazon_opensearch/models/associate_package_response.py` |
| `AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody` | `amazon_opensearch/errors/associate_package_amazon_open_search_service_packages_api_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.associate_packages

- **Route**: `POST /2021-01-01/packages/associateMultiple`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def associate_packages(*, body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociatePackagesResponse`
- **Returns (raw)**: `ApiResult[AssociatePackagesResponse, AssociatePackagesErrorBody]`
- **Error**: `AssociatePackagesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesAssociateMultiple202111Request` | `amazon_opensearch/models/packages_associate_multiple202111_request.py` |
| `PackagesAssociateMultiple202111RequestDict` | `amazon_opensearch/models/packages_associate_multiple202111_request.py` |
| `AssociatePackagesResponse` | `amazon_opensearch/models/associate_packages_response.py` |
| `AssociatePackagesErrorBody` | `amazon_opensearch/errors/associate_packages_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.create_package

- **Route**: `POST /2021-01-01/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_package(*, body: Packages202111Request | Packages202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePackageResponse`
- **Returns (raw)**: `ApiResult[CreatePackageResponse, CreatePackageErrorBody]`
- **Error**: `CreatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Packages202111Request` | `amazon_opensearch/models/packages202111_request.py` |
| `Packages202111RequestDict` | `amazon_opensearch/models/packages202111_request.py` |
| `CreatePackageResponse` | `amazon_opensearch/models/create_package_response.py` |
| `CreatePackageErrorBody` | `amazon_opensearch/errors/create_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.create_package1

- **Route**: `POST /2015-01-01/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_package1(*, body: Packages201511Request | Packages201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePackageResponse`
- **Returns (raw)**: `ApiResult[CreatePackageResponse, CreatePackage1ErrorBody]`
- **Error**: `CreatePackage1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Packages201511Request` | `amazon_opensearch/models/packages201511_request.py` |
| `Packages201511RequestDict` | `amazon_opensearch/models/packages201511_request.py` |
| `CreatePackageResponse` | `amazon_opensearch/models/create_package_response.py` |
| `CreatePackage1ErrorBody` | `amazon_opensearch/errors/create_package1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.delete_package

- **Route**: `DELETE /2021-01-01/packages/{PackageID}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_package(package_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID`
- **Returns (parsed)**: `DeletePackageResponse`
- **Returns (raw)**: `ApiResult[DeletePackageResponse, DeletePackageErrorBody]`
- **Error**: `DeletePackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePackageResponse` | `amazon_opensearch/models/delete_package_response.py` |
| `DeletePackageErrorBody` | `amazon_opensearch/errors/delete_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.delete_package1

- **Route**: `DELETE /2015-01-01/packages/{PackageID}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_package1(package_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID`
- **Returns (parsed)**: `DeletePackageResponse`
- **Returns (raw)**: `ApiResult[DeletePackageResponse, DeletePackage1ErrorBody]`
- **Error**: `DeletePackage1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePackageResponse` | `amazon_opensearch/models/delete_package_response.py` |
| `DeletePackage1ErrorBody` | `amazon_opensearch/errors/delete_package1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.describe_packages

- **Route**: `POST /2021-01-01/packages/describe`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_packages(*, body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribePackagesResponse`
- **Returns (raw)**: `ApiResult[DescribePackagesResponse, DescribePackagesErrorBody]`
- **Error**: `DescribePackagesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesDescribe202111Request` | `amazon_opensearch/models/packages_describe202111_request.py` |
| `PackagesDescribe202111RequestDict` | `amazon_opensearch/models/packages_describe202111_request.py` |
| `DescribePackagesResponse` | `amazon_opensearch/models/describe_packages_response.py` |
| `DescribePackagesErrorBody` | `amazon_opensearch/errors/describe_packages_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.describe_packages1

- **Route**: `POST /2015-01-01/packages/describe`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_packages1(*, body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EsDescribePackagesResponse`
- **Returns (raw)**: `ApiResult[EsDescribePackagesResponse, DescribePackages1ErrorBody]`
- **Error**: `DescribePackages1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesDescribe201511Request` | `amazon_opensearch/models/packages_describe201511_request.py` |
| `PackagesDescribe201511RequestDict` | `amazon_opensearch/models/packages_describe201511_request.py` |
| `EsDescribePackagesResponse` | `amazon_opensearch/models/es_describe_packages_response.py` |
| `DescribePackages1ErrorBody` | `amazon_opensearch/errors/describe_packages1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.dissociate_package

- **Route**: `POST /2021-01-01/packages/dissociate/{PackageID}/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def dissociate_package(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`, `domain_name`
- **Params**: `package_id` — path `PackageID` · `domain_name` — path `DomainName`
- **Returns (parsed)**: `DissociatePackageResponse`
- **Returns (raw)**: `ApiResult[DissociatePackageResponse, DissociatePackageErrorBody]`
- **Error**: `DissociatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DissociatePackageResponse` | `amazon_opensearch/models/dissociate_package_response.py` |
| `DissociatePackageErrorBody` | `amazon_opensearch/errors/dissociate_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.dissociate_package1

- **Route**: `POST /2015-01-01/packages/dissociate/{PackageID}/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def dissociate_package1(package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`, `domain_name`
- **Params**: `package_id` — path `PackageID` · `domain_name` — path `DomainName`
- **Returns (parsed)**: `DissociatePackageResponse`
- **Returns (raw)**: `ApiResult[DissociatePackageResponse, DissociatePackage1ErrorBody]`
- **Error**: `DissociatePackage1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DissociatePackageResponse` | `amazon_opensearch/models/dissociate_package_response.py` |
| `DissociatePackage1ErrorBody` | `amazon_opensearch/errors/dissociate_package1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.dissociate_packages

- **Route**: `POST /2021-01-01/packages/dissociateMultiple`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def dissociate_packages(*, body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DissociatePackagesResponse`
- **Returns (raw)**: `ApiResult[DissociatePackagesResponse, DissociatePackagesErrorBody]`
- **Error**: `DissociatePackagesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesDissociateMultiple202111Request` | `amazon_opensearch/models/packages_dissociate_multiple202111_request.py` |
| `PackagesDissociateMultiple202111RequestDict` | `amazon_opensearch/models/packages_dissociate_multiple202111_request.py` |
| `DissociatePackagesResponse` | `amazon_opensearch/models/dissociate_packages_response.py` |
| `DissociatePackagesErrorBody` | `amazon_opensearch/errors/dissociate_packages_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.get_package_version_history12

- **Route**: `GET /2015-01-01/packages/{PackageID}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_package_version_history12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsGetPackageVersionHistoryResponse`
- **Returns (raw)**: `ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory12ErrorBody]`
- **Error**: `GetPackageVersionHistory12ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsGetPackageVersionHistoryResponse` | `amazon_opensearch/models/es_get_package_version_history_response.py` |
| `GetPackageVersionHistory12ErrorBody` | `amazon_opensearch/errors/get_package_version_history12_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.get_package_version_history2

- **Route**: `GET /2021-01-01/packages/{PackageID}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_package_version_history2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetPackageVersionHistoryResponse`
- **Returns (raw)**: `ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistory2ErrorBody]`
- **Error**: `GetPackageVersionHistory2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageVersionHistoryResponse` | `amazon_opensearch/models/get_package_version_history_response.py` |
| `GetPackageVersionHistory2ErrorBody` | `amazon_opensearch/errors/get_package_version_history2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.list_domains_for_package12

- **Route**: `GET /2015-01-01/packages/{PackageID}/domains`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domains_for_package12(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListDomainsForPackageResponse`
- **Returns (raw)**: `ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage12ErrorBody]`
- **Error**: `ListDomainsForPackage12ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListDomainsForPackageResponse` | `amazon_opensearch/models/es_list_domains_for_package_response.py` |
| `ListDomainsForPackage12ErrorBody` | `amazon_opensearch/errors/list_domains_for_package12_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.list_domains_for_package2

- **Route**: `GET /2021-01-01/packages/{PackageID}/domains`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domains_for_package2(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDomainsForPackageResponse`
- **Returns (raw)**: `ApiResult[ListDomainsForPackageResponse, ListDomainsForPackage2ErrorBody]`
- **Error**: `ListDomainsForPackage2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainsForPackageResponse` | `amazon_opensearch/models/list_domains_for_package_response.py` |
| `ListDomainsForPackage2ErrorBody` | `amazon_opensearch/errors/list_domains_for_package2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.list_packages_for_domain12

- **Route**: `GET /2015-01-01/domain/{DomainName}/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_packages_for_domain12(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListPackagesForDomainResponse`
- **Returns (raw)**: `ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain12ErrorBody]`
- **Error**: `ListPackagesForDomain12ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListPackagesForDomainResponse` | `amazon_opensearch/models/es_list_packages_for_domain_response.py` |
| `ListPackagesForDomain12ErrorBody` | `amazon_opensearch/errors/list_packages_for_domain12_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.list_packages_for_domain2

- **Route**: `GET /2021-01-01/domain/{DomainName}/packages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_packages_for_domain2(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPackagesForDomainResponse`
- **Returns (raw)**: `ApiResult[ListPackagesForDomainResponse, ListPackagesForDomain2ErrorBody]`
- **Error**: `ListPackagesForDomain2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPackagesForDomainResponse` | `amazon_opensearch/models/list_packages_for_domain_response.py` |
| `ListPackagesForDomain2ErrorBody` | `amazon_opensearch/errors/list_packages_for_domain2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.update_package

- **Route**: `POST /2021-01-01/packages/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_package(*, body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePackageResponse`
- **Returns (raw)**: `ApiResult[UpdatePackageResponse, UpdatePackageErrorBody]`
- **Error**: `UpdatePackageErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `LimitExceededException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesUpdate202111Request` | `amazon_opensearch/models/packages_update202111_request.py` |
| `PackagesUpdate202111RequestDict` | `amazon_opensearch/models/packages_update202111_request.py` |
| `UpdatePackageResponse` | `amazon_opensearch/models/update_package_response.py` |
| `UpdatePackageErrorBody` | `amazon_opensearch/errors/update_package_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `LimitExceededException` | `amazon_opensearch/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.update_package1

- **Route**: `POST /2015-01-01/packages/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_package1(*, body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePackageResponse`
- **Returns (raw)**: `ApiResult[UpdatePackageResponse, UpdatePackage1ErrorBody]`
- **Error**: `UpdatePackage1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `LimitExceededException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesUpdate201511Request` | `amazon_opensearch/models/packages_update201511_request.py` |
| `PackagesUpdate201511RequestDict` | `amazon_opensearch/models/packages_update201511_request.py` |
| `UpdatePackageResponse` | `amazon_opensearch/models/update_package_response.py` |
| `UpdatePackage1ErrorBody` | `amazon_opensearch/errors/update_package1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `LimitExceededException` | `amazon_opensearch/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.packages.update_package_scope

- **Route**: `POST /2021-01-01/packages/updateScope`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_package_scope(*, body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePackageScopeResponse`
- **Returns (raw)**: `ApiResult[UpdatePackageScopeResponse, UpdatePackageScopeErrorBody]`
- **Error**: `UpdatePackageScopeErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesUpdateScope202111Request` | `amazon_opensearch/models/packages_update_scope202111_request.py` |
| `PackagesUpdateScope202111RequestDict` | `amazon_opensearch/models/packages_update_scope202111_request.py` |
| `UpdatePackageScopeResponse` | `amazon_opensearch/models/update_package_scope_response.py` |
| `UpdatePackageScopeErrorBody` | `amazon_opensearch/errors/update_package_scope_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

