<!-- Generated file — do not edit; regenerated with the SDK. -->

# OpenSearch — operations

Accessor: `client.open_search` · Source: `amazon_opensearch/apis/open_search.py` · 44 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.open_search.add_direct_query_data_source

- **Route**: `POST /2021-01-01/opensearch/directQueryDataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def add_direct_query_data_source(*, body: OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AddDirectQueryDataSourceResponse`
- **Returns (raw)**: `ApiResult[AddDirectQueryDataSourceResponse, AddDirectQueryDataSourceErrorBody]`
- **Error**: `AddDirectQueryDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDirectQueryDataSource202111Request` | `amazon_opensearch/models/opensearch_direct_query_data_source202111_request.py` |
| `OpensearchDirectQueryDataSource202111RequestDict` | `amazon_opensearch/models/opensearch_direct_query_data_source202111_request.py` |
| `AddDirectQueryDataSourceResponse` | `amazon_opensearch/models/add_direct_query_data_source_response.py` |
| `AddDirectQueryDataSourceErrorBody` | `amazon_opensearch/errors/add_direct_query_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.cancel_service_software_update

- **Route**: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def cancel_service_software_update(*, body: OpensearchServiceSoftwareUpdateCancel202111Request | OpensearchServiceSoftwareUpdateCancel202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelServiceSoftwareUpdateResponse`
- **Returns (raw)**: `ApiResult[CancelServiceSoftwareUpdateResponse, CancelServiceSoftwareUpdateErrorBody]`
- **Error**: `CancelServiceSoftwareUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchServiceSoftwareUpdateCancel202111Request` | `amazon_opensearch/models/opensearch_service_software_update_cancel202111_request.py` |
| `OpensearchServiceSoftwareUpdateCancel202111RequestDict` | `amazon_opensearch/models/opensearch_service_software_update_cancel202111_request.py` |
| `CancelServiceSoftwareUpdateResponse` | `amazon_opensearch/models/cancel_service_software_update_response.py` |
| `CancelServiceSoftwareUpdateErrorBody` | `amazon_opensearch/errors/cancel_service_software_update_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.compare_domain_configuration

- **Route**: `POST /2021-01-01/opensearch/compareDomainConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def compare_domain_configuration(*, body: OpensearchCompareDomainConfiguration202111Request | OpensearchCompareDomainConfiguration202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CompareDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[CompareDomainConfigurationResponse, CompareDomainConfigurationErrorBody]`
- **Error**: `CompareDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchCompareDomainConfiguration202111Request` | `amazon_opensearch/models/opensearch_compare_domain_configuration202111_request.py` |
| `OpensearchCompareDomainConfiguration202111RequestDict` | `amazon_opensearch/models/opensearch_compare_domain_configuration202111_request.py` |
| `CompareDomainConfigurationResponse` | `amazon_opensearch/models/compare_domain_configuration_response.py` |
| `CompareDomainConfigurationErrorBody` | `amazon_opensearch/errors/compare_domain_configuration_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.create_application

- **Route**: `POST /2021-01-01/opensearch/application`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_application(*, body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApplicationResponse`
- **Returns (raw)**: `ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplication202111Request` | `amazon_opensearch/models/opensearch_application202111_request.py` |
| `OpensearchApplication202111RequestDict` | `amazon_opensearch/models/opensearch_application202111_request.py` |
| `CreateApplicationResponse` | `amazon_opensearch/models/create_application_response.py` |
| `CreateApplicationErrorBody` | `amazon_opensearch/errors/create_application_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.create_domain

- **Route**: `POST /2021-01-01/opensearch/domain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_domain(*, body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDomainResponse`
- **Returns (raw)**: `ApiResult[CreateDomainResponse, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomain202111Request` | `amazon_opensearch/models/opensearch_domain202111_request.py` |
| `OpensearchDomain202111RequestDict` | `amazon_opensearch/models/opensearch_domain202111_request.py` |
| `CreateDomainResponse` | `amazon_opensearch/models/create_domain_response.py` |
| `CreateDomainErrorBody` | `amazon_opensearch/errors/create_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.create_outbound_connection

- **Route**: `POST /2021-01-01/opensearch/cc/outboundConnection`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_outbound_connection(*, body: OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateOutboundConnectionResponse`
- **Returns (raw)**: `ApiResult[CreateOutboundConnectionResponse, CreateOutboundConnectionErrorBody]`
- **Error**: `CreateOutboundConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchCcOutboundConnection202111Request` | `amazon_opensearch/models/opensearch_cc_outbound_connection202111_request.py` |
| `OpensearchCcOutboundConnection202111RequestDict` | `amazon_opensearch/models/opensearch_cc_outbound_connection202111_request.py` |
| `CreateOutboundConnectionResponse` | `amazon_opensearch/models/create_outbound_connection_response.py` |
| `CreateOutboundConnectionErrorBody` | `amazon_opensearch/errors/create_outbound_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.create_vpc_endpoint2

- **Route**: `POST /2021-01-01/opensearch/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_vpc_endpoint2(*, body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateVpcEndpointResponse, CreateVpcEndpoint2ErrorBody]`
- **Error**: `CreateVpcEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchVpcEndpoints202111Request` | `amazon_opensearch/models/opensearch_vpc_endpoints202111_request.py` |
| `OpensearchVpcEndpoints202111RequestDict` | `amazon_opensearch/models/opensearch_vpc_endpoints202111_request.py` |
| `CreateVpcEndpointResponse` | `amazon_opensearch/models/create_vpc_endpoint_response.py` |
| `CreateVpcEndpoint2ErrorBody` | `amazon_opensearch/errors/create_vpc_endpoint2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.delete_application

- **Route**: `DELETE /2021-01-01/opensearch/application/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_application(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationErrorBody` | `amazon_opensearch/errors/delete_application_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.delete_direct_query_data_source

- **Route**: `DELETE /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_source_name`
- **Params**: `data_source_name` — path `DataSourceName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDirectQueryDataSourceErrorBody]`
- **Error**: `DeleteDirectQueryDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDirectQueryDataSourceErrorBody` | `amazon_opensearch/errors/delete_direct_query_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.delete_domain

- **Route**: `DELETE /2021-01-01/opensearch/domain/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DeleteDomainResponse`
- **Returns (raw)**: `ApiResult[DeleteDomainResponse, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainResponse` | `amazon_opensearch/models/delete_domain_response.py` |
| `DeleteDomainErrorBody` | `amazon_opensearch/errors/delete_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.delete_inbound_connection

- **Route**: `DELETE /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `DeleteInboundConnectionResponse`
- **Returns (raw)**: `ApiResult[DeleteInboundConnectionResponse, DeleteInboundConnectionErrorBody]`
- **Error**: `DeleteInboundConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInboundConnectionResponse` | `amazon_opensearch/models/delete_inbound_connection_response.py` |
| `DeleteInboundConnectionErrorBody` | `amazon_opensearch/errors/delete_inbound_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.open_search.delete_outbound_connection

- **Route**: `DELETE /2021-01-01/opensearch/cc/outboundConnection/{ConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_outbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `DeleteOutboundConnectionResponse`
- **Returns (raw)**: `ApiResult[DeleteOutboundConnectionResponse, DeleteOutboundConnectionErrorBody]`
- **Error**: `DeleteOutboundConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteOutboundConnectionResponse` | `amazon_opensearch/models/delete_outbound_connection_response.py` |
| `DeleteOutboundConnectionErrorBody` | `amazon_opensearch/errors/delete_outbound_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.open_search.delete_vpc_endpoint2

- **Route**: `DELETE /2021-01-01/opensearch/vpcEndpoints/{VpcEndpointId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_vpc_endpoint2(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_endpoint_id`
- **Params**: `vpc_endpoint_id` — path `VpcEndpointId`
- **Returns (parsed)**: `DeleteVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpoint2ErrorBody]`
- **Error**: `DeleteVpcEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVpcEndpointResponse` | `amazon_opensearch/models/delete_vpc_endpoint_response.py` |
| `DeleteVpcEndpoint2ErrorBody` | `amazon_opensearch/errors/delete_vpc_endpoint2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_domain

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeDomainResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainResponse, DescribeDomainErrorBody]`
- **Error**: `DescribeDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainResponse` | `amazon_opensearch/models/describe_domain_response.py` |
| `DescribeDomainErrorBody` | `amazon_opensearch/errors/describe_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_domains

- **Route**: `POST /2021-01-01/opensearch/domain-info`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domains(*, body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeDomainsResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainsResponse, DescribeDomainsErrorBody]`
- **Error**: `DescribeDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainInfo202111Request` | `amazon_opensearch/models/opensearch_domain_info202111_request.py` |
| `OpensearchDomainInfo202111RequestDict` | `amazon_opensearch/models/opensearch_domain_info202111_request.py` |
| `DescribeDomainsResponse` | `amazon_opensearch/models/describe_domains_response.py` |
| `DescribeDomainsErrorBody` | `amazon_opensearch/errors/describe_domains_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_inbound_connections

- **Route**: `POST /2021-01-01/opensearch/cc/inboundConnection/search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_inbound_connections(*, body: OpensearchCcInboundConnectionSearch202111Request | OpensearchCcInboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeInboundConnectionsResponse`
- **Returns (raw)**: `ApiResult[DescribeInboundConnectionsResponse, DescribeInboundConnectionsErrorBody]`
- **Error**: `DescribeInboundConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPaginationTokenException` [400] · `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchCcInboundConnectionSearch202111Request` | `amazon_opensearch/models/opensearch_cc_inbound_connection_search202111_request.py` |
| `OpensearchCcInboundConnectionSearch202111RequestDict` | `amazon_opensearch/models/opensearch_cc_inbound_connection_search202111_request.py` |
| `DescribeInboundConnectionsResponse` | `amazon_opensearch/models/describe_inbound_connections_response.py` |
| `DescribeInboundConnectionsErrorBody` | `amazon_opensearch/errors/describe_inbound_connections_error.py` |
| `InvalidPaginationTokenException` | `amazon_opensearch/models/invalid_pagination_token_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.open_search.describe_insight_details

- **Route**: `POST /2021-01-01/opensearch/insight-details`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_insight_details(*, body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeInsightDetailsResponse`
- **Returns (raw)**: `ApiResult[DescribeInsightDetailsResponse, DescribeInsightDetailsErrorBody]`
- **Error**: `DescribeInsightDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchInsightDetails202111Request` | `amazon_opensearch/models/opensearch_insight_details202111_request.py` |
| `OpensearchInsightDetails202111RequestDict` | `amazon_opensearch/models/opensearch_insight_details202111_request.py` |
| `DescribeInsightDetailsResponse` | `amazon_opensearch/models/describe_insight_details_response.py` |
| `DescribeInsightDetailsErrorBody` | `amazon_opensearch/errors/describe_insight_details_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_instance_type_limits

- **Route**: `GET /2021-01-01/opensearch/instanceTypeLimits/{EngineVersion}/{InstanceType}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_instance_type_limits(instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr, engine_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_type`, `engine_version`
- **Params**: `instance_type` — path `InstanceType` · `engine_version` — path `EngineVersion` · `domain_name` — query `domainName`
- **Returns (parsed)**: `DescribeInstanceTypeLimitsResponse`
- **Returns (raw)**: `ApiResult[DescribeInstanceTypeLimitsResponse, DescribeInstanceTypeLimitsErrorBody]`
- **Error**: `DescribeInstanceTypeLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceTypeDescribeInstanceTypeLimitsOrStr` | `amazon_opensearch/models/enums/instance_type_describe_instance_type_limits.py` |
| `DescribeInstanceTypeLimitsResponse` | `amazon_opensearch/models/describe_instance_type_limits_response.py` |
| `DescribeInstanceTypeLimitsErrorBody` | `amazon_opensearch/errors/describe_instance_type_limits_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_outbound_connections

- **Route**: `POST /2021-01-01/opensearch/cc/outboundConnection/search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_outbound_connections(*, body: OpensearchCcOutboundConnectionSearch202111Request | OpensearchCcOutboundConnectionSearch202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeOutboundConnectionsResponse`
- **Returns (raw)**: `ApiResult[DescribeOutboundConnectionsResponse, DescribeOutboundConnectionsErrorBody]`
- **Error**: `DescribeOutboundConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPaginationTokenException` [400] · `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchCcOutboundConnectionSearch202111Request` | `amazon_opensearch/models/opensearch_cc_outbound_connection_search202111_request.py` |
| `OpensearchCcOutboundConnectionSearch202111RequestDict` | `amazon_opensearch/models/opensearch_cc_outbound_connection_search202111_request.py` |
| `DescribeOutboundConnectionsResponse` | `amazon_opensearch/models/describe_outbound_connections_response.py` |
| `DescribeOutboundConnectionsErrorBody` | `amazon_opensearch/errors/describe_outbound_connections_error.py` |
| `InvalidPaginationTokenException` | `amazon_opensearch/models/invalid_pagination_token_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.open_search.describe_reserved_instance_offerings

- **Route**: `GET /2021-01-01/opensearch/reservedInstanceOfferings`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_reserved_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `offering_id` — query `offeringId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeReservedInstanceOfferingsResponse`
- **Returns (raw)**: `ApiResult[DescribeReservedInstanceOfferingsResponse, DescribeReservedInstanceOfferingsErrorBody]`
- **Error**: `DescribeReservedInstanceOfferingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReservedInstanceOfferingsResponse` | `amazon_opensearch/models/describe_reserved_instance_offerings_response.py` |
| `DescribeReservedInstanceOfferingsErrorBody` | `amazon_opensearch/errors/describe_reserved_instance_offerings_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_reserved_instances

- **Route**: `GET /2021-01-01/opensearch/reservedInstances`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_reserved_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `reservation_id` — query `reservationId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeReservedInstancesResponse`
- **Returns (raw)**: `ApiResult[DescribeReservedInstancesResponse, DescribeReservedInstancesErrorBody]`
- **Error**: `DescribeReservedInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReservedInstancesResponse` | `amazon_opensearch/models/describe_reserved_instances_response.py` |
| `DescribeReservedInstancesErrorBody` | `amazon_opensearch/errors/describe_reserved_instances_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.describe_vpc_endpoints2

- **Route**: `POST /2021-01-01/opensearch/vpcEndpoints/describe`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_vpc_endpoints2(*, body: OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeVpcEndpointsResponse`
- **Returns (raw)**: `ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpoints2ErrorBody]`
- **Error**: `DescribeVpcEndpoints2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchVpcEndpointsDescribe202111Request` | `amazon_opensearch/models/opensearch_vpc_endpoints_describe202111_request.py` |
| `OpensearchVpcEndpointsDescribe202111RequestDict` | `amazon_opensearch/models/opensearch_vpc_endpoints_describe202111_request.py` |
| `DescribeVpcEndpointsResponse` | `amazon_opensearch/models/describe_vpc_endpoints_response.py` |
| `DescribeVpcEndpoints2ErrorBody` | `amazon_opensearch/errors/describe_vpc_endpoints2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.get_application

- **Route**: `GET /2021-01-01/opensearch/application/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_application(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetApplicationResponse`
- **Returns (raw)**: `ApiResult[GetApplicationResponse, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationResponse` | `amazon_opensearch/models/get_application_response.py` |
| `GetApplicationErrorBody` | `amazon_opensearch/errors/get_application_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.get_compatible_versions

- **Route**: `GET /2021-01-01/opensearch/compatibleVersions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_compatible_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `domain_name` — query `domainName`
- **Returns (parsed)**: `GetCompatibleVersionsResponse`
- **Returns (raw)**: `ApiResult[GetCompatibleVersionsResponse, GetCompatibleVersionsErrorBody]`
- **Error**: `GetCompatibleVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompatibleVersionsResponse` | `amazon_opensearch/models/get_compatible_versions_response.py` |
| `GetCompatibleVersionsErrorBody` | `amazon_opensearch/errors/get_compatible_versions_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.get_default_application_setting

- **Route**: `GET /2021-01-01/opensearch/defaultApplicationSetting`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_default_application_setting(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetDefaultApplicationSettingResponse`
- **Returns (raw)**: `ApiResult[GetDefaultApplicationSettingResponse, GetDefaultApplicationSettingErrorBody]`
- **Error**: `GetDefaultApplicationSettingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDefaultApplicationSettingResponse` | `amazon_opensearch/models/get_default_application_setting_response.py` |
| `GetDefaultApplicationSettingErrorBody` | `amazon_opensearch/errors/get_default_application_setting_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.get_direct_query_data_source

- **Route**: `GET /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_direct_query_data_source(data_source_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_source_name`
- **Params**: `data_source_name` — path `DataSourceName`
- **Returns (parsed)**: `GetDirectQueryDataSourceResponse`
- **Returns (raw)**: `ApiResult[GetDirectQueryDataSourceResponse, GetDirectQueryDataSourceErrorBody]`
- **Error**: `GetDirectQueryDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDirectQueryDataSourceResponse` | `amazon_opensearch/models/get_direct_query_data_source_response.py` |
| `GetDirectQueryDataSourceErrorBody` | `amazon_opensearch/errors/get_direct_query_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.get_migration

- **Route**: `GET /2021-01-01/opensearch/app-migrations/{migrationId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_migration(migration_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `migration_id`
- **Params**: `migration_id` — path `migrationId`
- **Returns (parsed)**: `GetMigrationResponse`
- **Returns (raw)**: `ApiResult[GetMigrationResponse, GetMigrationErrorBody]`
- **Error**: `GetMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMigrationResponse` | `amazon_opensearch/models/get_migration_response.py` |
| `GetMigrationErrorBody` | `amazon_opensearch/errors/get_migration_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.insight_feedback

- **Route**: `POST /2021-01-01/opensearch/insight-feedback`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def insight_feedback(*, body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InsightFeedbackResponse`
- **Returns (raw)**: `ApiResult[InsightFeedbackResponse, InsightFeedbackErrorBody]`
- **Error**: `InsightFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchInsightFeedback202111Request` | `amazon_opensearch/models/opensearch_insight_feedback202111_request.py` |
| `OpensearchInsightFeedback202111RequestDict` | `amazon_opensearch/models/opensearch_insight_feedback202111_request.py` |
| `InsightFeedbackResponse` | `amazon_opensearch/models/insight_feedback_response.py` |
| `InsightFeedbackErrorBody` | `amazon_opensearch/errors/insight_feedback_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_applications

- **Route**: `GET /2021-01-01/opensearch/list-applications`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_applications(*, next_token: str | None = None, statuses: list[StatusListApplicationsOrStr] | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `statuses` — query · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListApplicationsOrStr` | `amazon_opensearch/models/enums/status_list_applications.py` |
| `ListApplicationsResponse` | `amazon_opensearch/models/list_applications_response.py` |
| `ListApplicationsErrorBody` | `amazon_opensearch/errors/list_applications_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_direct_query_data_sources

- **Route**: `GET /2021-01-01/opensearch/directQueryDataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_direct_query_data_sources(*, nexttoken: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `nexttoken` — query
- **Returns (parsed)**: `ListDirectQueryDataSourcesResponse`
- **Returns (raw)**: `ApiResult[ListDirectQueryDataSourcesResponse, ListDirectQueryDataSourcesErrorBody]`
- **Error**: `ListDirectQueryDataSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDirectQueryDataSourcesResponse` | `amazon_opensearch/models/list_direct_query_data_sources_response.py` |
| `ListDirectQueryDataSourcesErrorBody` | `amazon_opensearch/errors/list_direct_query_data_sources_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_insights

- **Route**: `POST /2021-01-01/opensearch/insights`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_insights(*, body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListInsightsResponse`
- **Returns (raw)**: `ApiResult[ListInsightsResponse, ListInsightsErrorBody]`
- **Error**: `ListInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchInsights202111Request` | `amazon_opensearch/models/opensearch_insights202111_request.py` |
| `OpensearchInsights202111RequestDict` | `amazon_opensearch/models/opensearch_insights202111_request.py` |
| `ListInsightsResponse` | `amazon_opensearch/models/list_insights_response.py` |
| `ListInsightsErrorBody` | `amazon_opensearch/errors/list_insights_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_instance_type_details

- **Route**: `GET /2021-01-01/opensearch/instanceTypeDetails/{EngineVersion}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_instance_type_details(engine_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, retrieve_azs: bool | None = None, instance_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `engine_version`
- **Params**: `engine_version` — path `EngineVersion` · `domain_name` — query `domainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `retrieve_azs` — query `retrieveAZs` · `instance_type` — query `instanceType`
- **Returns (parsed)**: `ListInstanceTypeDetailsResponse`
- **Returns (raw)**: `ApiResult[ListInstanceTypeDetailsResponse, ListInstanceTypeDetailsErrorBody]`
- **Error**: `ListInstanceTypeDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInstanceTypeDetailsResponse` | `amazon_opensearch/models/list_instance_type_details_response.py` |
| `ListInstanceTypeDetailsErrorBody` | `amazon_opensearch/errors/list_instance_type_details_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_migrations

- **Route**: `GET /2021-01-01/opensearch/app-migrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_migrations(application_id: str, *, status: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — query `applicationId` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMigrationsResponse`
- **Returns (raw)**: `ApiResult[ListMigrationsResponse, ListMigrationsErrorBody]`
- **Error**: `ListMigrationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMigrationsResponse` | `amazon_opensearch/models/list_migrations_response.py` |
| `ListMigrationsErrorBody` | `amazon_opensearch/errors/list_migrations_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_versions

- **Route**: `GET /2021-01-01/opensearch/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListVersionsResponse`
- **Returns (raw)**: `ApiResult[ListVersionsResponse, ListVersionsErrorBody]`
- **Error**: `ListVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListVersionsResponse` | `amazon_opensearch/models/list_versions_response.py` |
| `ListVersionsErrorBody` | `amazon_opensearch/errors/list_versions_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.list_vpc_endpoints2

- **Route**: `GET /2021-01-01/opensearch/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoints2(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken`
- **Returns (parsed)**: `ListVpcEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListVpcEndpointsResponse, ListVpcEndpoints2ErrorBody]`
- **Error**: `ListVpcEndpoints2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListVpcEndpointsResponse` | `amazon_opensearch/models/list_vpc_endpoints_response.py` |
| `ListVpcEndpoints2ErrorBody` | `amazon_opensearch/errors/list_vpc_endpoints2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.purchase_reserved_instance_offering

- **Route**: `POST /2021-01-01/opensearch/purchaseReservedInstanceOffering`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def purchase_reserved_instance_offering(*, body: OpensearchPurchaseReservedInstanceOffering202111Request | OpensearchPurchaseReservedInstanceOffering202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PurchaseReservedInstanceOfferingResponse`
- **Returns (raw)**: `ApiResult[PurchaseReservedInstanceOfferingResponse, PurchaseReservedInstanceOfferingErrorBody]`
- **Error**: `PurchaseReservedInstanceOfferingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchPurchaseReservedInstanceOffering202111Request` | `amazon_opensearch/models/opensearch_purchase_reserved_instance_offering202111_request.py` |
| `OpensearchPurchaseReservedInstanceOffering202111RequestDict` | `amazon_opensearch/models/opensearch_purchase_reserved_instance_offering202111_request.py` |
| `PurchaseReservedInstanceOfferingResponse` | `amazon_opensearch/models/purchase_reserved_instance_offering_response.py` |
| `PurchaseReservedInstanceOfferingErrorBody` | `amazon_opensearch/errors/purchase_reserved_instance_offering_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.put_default_application_setting

- **Route**: `PUT /2021-01-01/opensearch/defaultApplicationSetting`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def put_default_application_setting(*, body: OpensearchDefaultApplicationSetting202111Request | OpensearchDefaultApplicationSetting202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutDefaultApplicationSettingResponse`
- **Returns (raw)**: `ApiResult[PutDefaultApplicationSettingResponse, PutDefaultApplicationSettingErrorBody]`
- **Error**: `PutDefaultApplicationSettingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDefaultApplicationSetting202111Request` | `amazon_opensearch/models/opensearch_default_application_setting202111_request.py` |
| `OpensearchDefaultApplicationSetting202111RequestDict` | `amazon_opensearch/models/opensearch_default_application_setting202111_request.py` |
| `PutDefaultApplicationSettingResponse` | `amazon_opensearch/models/put_default_application_setting_response.py` |
| `PutDefaultApplicationSettingErrorBody` | `amazon_opensearch/errors/put_default_application_setting_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.rollback_service_software_update

- **Route**: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/rollback`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def rollback_service_software_update(*, body: OpensearchServiceSoftwareUpdateRollback202111Request | OpensearchServiceSoftwareUpdateRollback202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RollbackServiceSoftwareUpdateResponse`
- **Returns (raw)**: `ApiResult[RollbackServiceSoftwareUpdateResponse, RollbackServiceSoftwareUpdateErrorBody]`
- **Error**: `RollbackServiceSoftwareUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchServiceSoftwareUpdateRollback202111Request` | `amazon_opensearch/models/opensearch_service_software_update_rollback202111_request.py` |
| `OpensearchServiceSoftwareUpdateRollback202111RequestDict` | `amazon_opensearch/models/opensearch_service_software_update_rollback202111_request.py` |
| `RollbackServiceSoftwareUpdateResponse` | `amazon_opensearch/models/rollback_service_software_update_response.py` |
| `RollbackServiceSoftwareUpdateErrorBody` | `amazon_opensearch/errors/rollback_service_software_update_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.start_migration

- **Route**: `POST /2021-01-01/opensearch/app-migrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def start_migration(*, body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartMigrationResponse`
- **Returns (raw)**: `ApiResult[StartMigrationResponse, StartMigrationErrorBody]`
- **Error**: `StartMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchAppMigrations202111Request` | `amazon_opensearch/models/opensearch_app_migrations202111_request.py` |
| `OpensearchAppMigrations202111RequestDict` | `amazon_opensearch/models/opensearch_app_migrations202111_request.py` |
| `StartMigrationResponse` | `amazon_opensearch/models/start_migration_response.py` |
| `StartMigrationErrorBody` | `amazon_opensearch/errors/start_migration_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.start_service_software_update

- **Route**: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/start`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def start_service_software_update(*, body: OpensearchServiceSoftwareUpdateStart202111Request | OpensearchServiceSoftwareUpdateStart202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartServiceSoftwareUpdateResponse`
- **Returns (raw)**: `ApiResult[StartServiceSoftwareUpdateResponse, StartServiceSoftwareUpdateErrorBody]`
- **Error**: `StartServiceSoftwareUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchServiceSoftwareUpdateStart202111Request` | `amazon_opensearch/models/opensearch_service_software_update_start202111_request.py` |
| `OpensearchServiceSoftwareUpdateStart202111RequestDict` | `amazon_opensearch/models/opensearch_service_software_update_start202111_request.py` |
| `StartServiceSoftwareUpdateResponse` | `amazon_opensearch/models/start_service_software_update_response.py` |
| `StartServiceSoftwareUpdateErrorBody` | `amazon_opensearch/errors/start_service_software_update_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.update_application

- **Route**: `PUT /2021-01-01/opensearch/application/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_application(id_: str, *, body: OpensearchApplication202111RequestUpdateApplication | OpensearchApplication202111RequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateApplicationResponse`
- **Returns (raw)**: `ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplication202111RequestUpdateApplication` | `amazon_opensearch/models/opensearch_application202111_request_update_application.py` |
| `OpensearchApplication202111RequestUpdateApplicationDict` | `amazon_opensearch/models/opensearch_application202111_request_update_application.py` |
| `UpdateApplicationResponse` | `amazon_opensearch/models/update_application_response.py` |
| `UpdateApplicationErrorBody` | `amazon_opensearch/errors/update_application_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.update_direct_query_data_source

- **Route**: `PUT /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_direct_query_data_source(data_source_name: str, *, body: OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_source_name`
- **Params**: `data_source_name` — path `DataSourceName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDirectQueryDataSourceResponse`
- **Returns (raw)**: `ApiResult[UpdateDirectQueryDataSourceResponse, UpdateDirectQueryDataSourceErrorBody]`
- **Error**: `UpdateDirectQueryDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource` | `amazon_opensearch/models/opensearch_direct_query_data_source202111_request_update_direct_query_data_source.py` |
| `OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict` | `amazon_opensearch/models/opensearch_direct_query_data_source202111_request_update_direct_query_data_source.py` |
| `UpdateDirectQueryDataSourceResponse` | `amazon_opensearch/models/update_direct_query_data_source_response.py` |
| `UpdateDirectQueryDataSourceErrorBody` | `amazon_opensearch/errors/update_direct_query_data_source_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.update_vpc_endpoint2

- **Route**: `POST /2021-01-01/opensearch/vpcEndpoints/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_vpc_endpoint2(*, body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpoint2ErrorBody]`
- **Error**: `UpdateVpcEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchVpcEndpointsUpdate202111Request` | `amazon_opensearch/models/opensearch_vpc_endpoints_update202111_request.py` |
| `OpensearchVpcEndpointsUpdate202111RequestDict` | `amazon_opensearch/models/opensearch_vpc_endpoints_update202111_request.py` |
| `UpdateVpcEndpointResponse` | `amazon_opensearch/models/update_vpc_endpoint_response.py` |
| `UpdateVpcEndpoint2ErrorBody` | `amazon_opensearch/errors/update_vpc_endpoint2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.open_search.upgrade_domain

- **Route**: `POST /2021-01-01/opensearch/upgradeDomain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def upgrade_domain(*, body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpgradeDomainResponse`
- **Returns (raw)**: `ApiResult[UpgradeDomainResponse, UpgradeDomainErrorBody]`
- **Error**: `UpgradeDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchUpgradeDomain202111Request` | `amazon_opensearch/models/opensearch_upgrade_domain202111_request.py` |
| `OpensearchUpgradeDomain202111RequestDict` | `amazon_opensearch/models/opensearch_upgrade_domain202111_request.py` |
| `UpgradeDomainResponse` | `amazon_opensearch/models/upgrade_domain_response.py` |
| `UpgradeDomainErrorBody` | `amazon_opensearch/errors/upgrade_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

