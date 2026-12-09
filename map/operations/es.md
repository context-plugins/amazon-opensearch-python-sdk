<!-- Generated file — do not edit; regenerated with the SDK. -->

# Es — operations

Accessor: `client.es` · Source: `amazon_opensearch/apis/es.py` · 45 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.es.accept_inbound_cross_cluster_search_connection

- **Route**: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def accept_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `AcceptInboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnectionErrorBody]`
- **Error**: `AcceptInboundCrossClusterSearchConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptInboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py` |
| `AcceptInboundCrossClusterSearchConnectionErrorBody` | `amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.authorize_vpc_endpoint_access

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/authorizeVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def authorize_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainAuthorizeVpcEndpointAccess202111Request | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AuthorizeVpcEndpointAccessResponse`
- **Returns (raw)**: `ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccessErrorBody]`
- **Error**: `AuthorizeVpcEndpointAccessErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainAuthorizeVpcEndpointAccess202111Request` | `amazon_opensearch/models/opensearch_domain_authorize_vpc_endpoint_access202111_request.py` |
| `OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict` | `amazon_opensearch/models/opensearch_domain_authorize_vpc_endpoint_access202111_request.py` |
| `AuthorizeVpcEndpointAccessResponse` | `amazon_opensearch/models/authorize_vpc_endpoint_access_response.py` |
| `AuthorizeVpcEndpointAccessErrorBody` | `amazon_opensearch/errors/authorize_vpc_endpoint_access_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.authorize_vpc_endpoint_access1

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/authorizeVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def authorize_vpc_endpoint_access1(domain_name: str, *, body: EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AuthorizeVpcEndpointAccessResponse`
- **Returns (raw)**: `ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccess1ErrorBody]`
- **Error**: `AuthorizeVpcEndpointAccess1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainAuthorizeVpcEndpointAccess201511Request` | `amazon_opensearch/models/es_domain_authorize_vpc_endpoint_access201511_request.py` |
| `EsDomainAuthorizeVpcEndpointAccess201511RequestDict` | `amazon_opensearch/models/es_domain_authorize_vpc_endpoint_access201511_request.py` |
| `AuthorizeVpcEndpointAccessResponse` | `amazon_opensearch/models/authorize_vpc_endpoint_access_response.py` |
| `AuthorizeVpcEndpointAccess1ErrorBody` | `amazon_opensearch/errors/authorize_vpc_endpoint_access1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.cancel_elasticsearch_service_software_update

- **Route**: `POST /2015-01-01/es/serviceSoftwareUpdate/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def cancel_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelElasticsearchServiceSoftwareUpdateResponse`
- **Returns (raw)**: `ApiResult[CancelElasticsearchServiceSoftwareUpdateResponse, CancelElasticsearchServiceSoftwareUpdateErrorBody]`
- **Error**: `CancelElasticsearchServiceSoftwareUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsServiceSoftwareUpdateCancel201511Request` | `amazon_opensearch/models/es_service_software_update_cancel201511_request.py` |
| `EsServiceSoftwareUpdateCancel201511RequestDict` | `amazon_opensearch/models/es_service_software_update_cancel201511_request.py` |
| `CancelElasticsearchServiceSoftwareUpdateResponse` | `amazon_opensearch/models/cancel_elasticsearch_service_software_update_response.py` |
| `CancelElasticsearchServiceSoftwareUpdateErrorBody` | `amazon_opensearch/errors/cancel_elasticsearch_service_software_update_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.create_elasticsearch_domain

- **Route**: `POST /2015-01-01/es/domain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_elasticsearch_domain(*, body: EsDomain201511Request | EsDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateElasticsearchDomainResponse`
- **Returns (raw)**: `ApiResult[CreateElasticsearchDomainResponse, CreateElasticsearchDomainErrorBody]`
- **Error**: `CreateElasticsearchDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomain201511Request` | `amazon_opensearch/models/es_domain201511_request.py` |
| `EsDomain201511RequestDict` | `amazon_opensearch/models/es_domain201511_request.py` |
| `CreateElasticsearchDomainResponse` | `amazon_opensearch/models/create_elasticsearch_domain_response.py` |
| `CreateElasticsearchDomainErrorBody` | `amazon_opensearch/errors/create_elasticsearch_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.create_outbound_cross_cluster_search_connection

- **Route**: `POST /2015-01-01/es/ccs/outboundConnection`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_outbound_cross_cluster_search_connection(*, body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateOutboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[CreateOutboundCrossClusterSearchConnectionResponse, CreateOutboundCrossClusterSearchConnectionErrorBody]`
- **Error**: `CreateOutboundCrossClusterSearchConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsCcsOutboundConnection201511Request` | `amazon_opensearch/models/es_ccs_outbound_connection201511_request.py` |
| `EsCcsOutboundConnection201511RequestDict` | `amazon_opensearch/models/es_ccs_outbound_connection201511_request.py` |
| `CreateOutboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/create_outbound_cross_cluster_search_connection_response.py` |
| `CreateOutboundCrossClusterSearchConnectionErrorBody` | `amazon_opensearch/errors/create_outbound_cross_cluster_search_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.create_vpc_endpoint

- **Route**: `POST /2015-01-01/es/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def create_vpc_endpoint(*, body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateVpcEndpointResponse, CreateVpcEndpointErrorBody]`
- **Error**: `CreateVpcEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsVpcEndpoints201511Request` | `amazon_opensearch/models/es_vpc_endpoints201511_request.py` |
| `EsVpcEndpoints201511RequestDict` | `amazon_opensearch/models/es_vpc_endpoints201511_request.py` |
| `CreateVpcEndpointResponse` | `amazon_opensearch/models/create_vpc_endpoint_response.py` |
| `CreateVpcEndpointErrorBody` | `amazon_opensearch/errors/create_vpc_endpoint_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.delete_elasticsearch_domain

- **Route**: `DELETE /2015-01-01/es/domain/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DeleteElasticsearchDomainResponse`
- **Returns (raw)**: `ApiResult[DeleteElasticsearchDomainResponse, DeleteElasticsearchDomainErrorBody]`
- **Error**: `DeleteElasticsearchDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteElasticsearchDomainResponse` | `amazon_opensearch/models/delete_elasticsearch_domain_response.py` |
| `DeleteElasticsearchDomainErrorBody` | `amazon_opensearch/errors/delete_elasticsearch_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.delete_elasticsearch_service_role

- **Route**: `DELETE /2015-01-01/es/role`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_elasticsearch_service_role(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteElasticsearchServiceRoleErrorBody]`
- **Error**: `DeleteElasticsearchServiceRoleErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteElasticsearchServiceRoleErrorBody` | `amazon_opensearch/errors/delete_elasticsearch_service_role_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.delete_inbound_cross_cluster_search_connection

- **Route**: `DELETE /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `DeleteInboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[DeleteInboundCrossClusterSearchConnectionResponse, DeleteInboundCrossClusterSearchConnectionErrorBody]`
- **Error**: `DeleteInboundCrossClusterSearchConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/delete_inbound_cross_cluster_search_connection_response.py` |
| `DeleteInboundCrossClusterSearchConnectionErrorBody` | `amazon_opensearch/errors/delete_inbound_cross_cluster_search_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.delete_outbound_cross_cluster_search_connection

- **Route**: `DELETE /2015-01-01/es/ccs/outboundConnection/{CrossClusterSearchConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_outbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `DeleteOutboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[DeleteOutboundCrossClusterSearchConnectionResponse, DeleteOutboundCrossClusterSearchConnectionErrorBody]`
- **Error**: `DeleteOutboundCrossClusterSearchConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteOutboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/delete_outbound_cross_cluster_search_connection_response.py` |
| `DeleteOutboundCrossClusterSearchConnectionErrorBody` | `amazon_opensearch/errors/delete_outbound_cross_cluster_search_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.delete_vpc_endpoint

- **Route**: `DELETE /2015-01-01/es/vpcEndpoints/{VpcEndpointId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def delete_vpc_endpoint(vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_endpoint_id`
- **Params**: `vpc_endpoint_id` — path `VpcEndpointId`
- **Returns (parsed)**: `DeleteVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpointErrorBody]`
- **Error**: `DeleteVpcEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVpcEndpointResponse` | `amazon_opensearch/models/delete_vpc_endpoint_response.py` |
| `DeleteVpcEndpointErrorBody` | `amazon_opensearch/errors/delete_vpc_endpoint_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_domain_auto_tunes

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/autoTunes`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_auto_tunes(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeDomainAutoTunesResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainAutoTunesResponse, DescribeDomainAutoTunesErrorBody]`
- **Error**: `DescribeDomainAutoTunesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainAutoTunesResponse` | `amazon_opensearch/models/describe_domain_auto_tunes_response.py` |
| `DescribeDomainAutoTunesErrorBody` | `amazon_opensearch/errors/describe_domain_auto_tunes_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_domain_auto_tunes1

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/autoTunes`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_auto_tunes1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsDescribeDomainAutoTunesResponse`
- **Returns (raw)**: `ApiResult[EsDescribeDomainAutoTunesResponse, DescribeDomainAutoTunes1ErrorBody]`
- **Error**: `DescribeDomainAutoTunes1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDescribeDomainAutoTunesResponse` | `amazon_opensearch/models/es_describe_domain_auto_tunes_response.py` |
| `DescribeDomainAutoTunes1ErrorBody` | `amazon_opensearch/errors/describe_domain_auto_tunes1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_domain_change_progress

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/progress`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_change_progress(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `changeid` — query
- **Returns (parsed)**: `DescribeDomainChangeProgressResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgressErrorBody]`
- **Error**: `DescribeDomainChangeProgressErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainChangeProgressResponse` | `amazon_opensearch/models/describe_domain_change_progress_response.py` |
| `DescribeDomainChangeProgressErrorBody` | `amazon_opensearch/errors/describe_domain_change_progress_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_domain_change_progress1

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/progress`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_change_progress1(domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `changeid` — query
- **Returns (parsed)**: `DescribeDomainChangeProgressResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgress1ErrorBody]`
- **Error**: `DescribeDomainChangeProgress1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainChangeProgressResponse` | `amazon_opensearch/models/describe_domain_change_progress_response.py` |
| `DescribeDomainChangeProgress1ErrorBody` | `amazon_opensearch/errors/describe_domain_change_progress1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_elasticsearch_domain

- **Route**: `GET /2015-01-01/es/domain/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_elasticsearch_domain(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeElasticsearchDomainResponse`
- **Returns (raw)**: `ApiResult[DescribeElasticsearchDomainResponse, DescribeElasticsearchDomainErrorBody]`
- **Error**: `DescribeElasticsearchDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeElasticsearchDomainResponse` | `amazon_opensearch/models/describe_elasticsearch_domain_response.py` |
| `DescribeElasticsearchDomainErrorBody` | `amazon_opensearch/errors/describe_elasticsearch_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_elasticsearch_domain_config2

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_elasticsearch_domain_config2(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeElasticsearchDomainConfigResponse`
- **Returns (raw)**: `ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfig2ErrorBody]`
- **Error**: `DescribeElasticsearchDomainConfig2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeElasticsearchDomainConfigResponse` | `amazon_opensearch/models/describe_elasticsearch_domain_config_response.py` |
| `DescribeElasticsearchDomainConfig2ErrorBody` | `amazon_opensearch/errors/describe_elasticsearch_domain_config2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_elasticsearch_domains

- **Route**: `POST /2015-01-01/es/domain-info`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_elasticsearch_domains(*, body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeElasticsearchDomainsResponse`
- **Returns (raw)**: `ApiResult[DescribeElasticsearchDomainsResponse, DescribeElasticsearchDomainsErrorBody]`
- **Error**: `DescribeElasticsearchDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainInfo201511Request` | `amazon_opensearch/models/es_domain_info201511_request.py` |
| `EsDomainInfo201511RequestDict` | `amazon_opensearch/models/es_domain_info201511_request.py` |
| `DescribeElasticsearchDomainsResponse` | `amazon_opensearch/models/describe_elasticsearch_domains_response.py` |
| `DescribeElasticsearchDomainsErrorBody` | `amazon_opensearch/errors/describe_elasticsearch_domains_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_elasticsearch_instance_type_limits

- **Route**: `GET /2015-01-01/es/instanceTypeLimits/{ElasticsearchVersion}/{InstanceType}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_elasticsearch_instance_type_limits(instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr, elasticsearch_version: str, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_type`, `elasticsearch_version`
- **Params**: `instance_type` — path `InstanceType` · `elasticsearch_version` — path `ElasticsearchVersion` · `domain_name` — query `domainName`
- **Returns (parsed)**: `DescribeElasticsearchInstanceTypeLimitsResponse`
- **Returns (raw)**: `ApiResult[DescribeElasticsearchInstanceTypeLimitsResponse, DescribeElasticsearchInstanceTypeLimitsErrorBody]`
- **Error**: `DescribeElasticsearchInstanceTypeLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr` | `amazon_opensearch/models/enums/instance_type_describe_elasticsearch_instance_type_limits.py` |
| `DescribeElasticsearchInstanceTypeLimitsResponse` | `amazon_opensearch/models/describe_elasticsearch_instance_type_limits_response.py` |
| `DescribeElasticsearchInstanceTypeLimitsErrorBody` | `amazon_opensearch/errors/describe_elasticsearch_instance_type_limits_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_inbound_cross_cluster_search_connections

- **Route**: `POST /2015-01-01/es/ccs/inboundConnection/search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_inbound_cross_cluster_search_connections(*, body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeInboundCrossClusterSearchConnectionsResponse`
- **Returns (raw)**: `ApiResult[DescribeInboundCrossClusterSearchConnectionsResponse, DescribeInboundCrossClusterSearchConnectionsErrorBody]`
- **Error**: `DescribeInboundCrossClusterSearchConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPaginationTokenException` [400] · `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsCcsInboundConnectionSearch201511Request` | `amazon_opensearch/models/es_ccs_inbound_connection_search201511_request.py` |
| `EsCcsInboundConnectionSearch201511RequestDict` | `amazon_opensearch/models/es_ccs_inbound_connection_search201511_request.py` |
| `DescribeInboundCrossClusterSearchConnectionsResponse` | `amazon_opensearch/models/describe_inbound_cross_cluster_search_connections_response.py` |
| `DescribeInboundCrossClusterSearchConnectionsErrorBody` | `amazon_opensearch/errors/describe_inbound_cross_cluster_search_connections_error.py` |
| `InvalidPaginationTokenException` | `amazon_opensearch/models/invalid_pagination_token_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.describe_outbound_cross_cluster_search_connections

- **Route**: `POST /2015-01-01/es/ccs/outboundConnection/search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_outbound_cross_cluster_search_connections(*, body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeOutboundCrossClusterSearchConnectionsResponse`
- **Returns (raw)**: `ApiResult[DescribeOutboundCrossClusterSearchConnectionsResponse, DescribeOutboundCrossClusterSearchConnectionsErrorBody]`
- **Error**: `DescribeOutboundCrossClusterSearchConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPaginationTokenException` [400] · `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsCcsOutboundConnectionSearch201511Request` | `amazon_opensearch/models/es_ccs_outbound_connection_search201511_request.py` |
| `EsCcsOutboundConnectionSearch201511RequestDict` | `amazon_opensearch/models/es_ccs_outbound_connection_search201511_request.py` |
| `DescribeOutboundCrossClusterSearchConnectionsResponse` | `amazon_opensearch/models/describe_outbound_cross_cluster_search_connections_response.py` |
| `DescribeOutboundCrossClusterSearchConnectionsErrorBody` | `amazon_opensearch/errors/describe_outbound_cross_cluster_search_connections_error.py` |
| `InvalidPaginationTokenException` | `amazon_opensearch/models/invalid_pagination_token_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.describe_reserved_elasticsearch_instance_offerings

- **Route**: `GET /2015-01-01/es/reservedInstanceOfferings`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_reserved_elasticsearch_instance_offerings(*, offering_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `offering_id` — query `offeringId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeReservedElasticsearchInstanceOfferingsResponse`
- **Returns (raw)**: `ApiResult[DescribeReservedElasticsearchInstanceOfferingsResponse, DescribeReservedElasticsearchInstanceOfferingsErrorBody]`
- **Error**: `DescribeReservedElasticsearchInstanceOfferingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReservedElasticsearchInstanceOfferingsResponse` | `amazon_opensearch/models/describe_reserved_elasticsearch_instance_offerings_response.py` |
| `DescribeReservedElasticsearchInstanceOfferingsErrorBody` | `amazon_opensearch/errors/describe_reserved_elasticsearch_instance_offerings_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_reserved_elasticsearch_instances

- **Route**: `GET /2015-01-01/es/reservedInstances`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_reserved_elasticsearch_instances(*, reservation_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `reservation_id` — query `reservationId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeReservedElasticsearchInstancesResponse`
- **Returns (raw)**: `ApiResult[DescribeReservedElasticsearchInstancesResponse, DescribeReservedElasticsearchInstancesErrorBody]`
- **Error**: `DescribeReservedElasticsearchInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReservedElasticsearchInstancesResponse` | `amazon_opensearch/models/describe_reserved_elasticsearch_instances_response.py` |
| `DescribeReservedElasticsearchInstancesErrorBody` | `amazon_opensearch/errors/describe_reserved_elasticsearch_instances_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.describe_vpc_endpoints

- **Route**: `POST /2015-01-01/es/vpcEndpoints/describe`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_vpc_endpoints(*, body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeVpcEndpointsResponse`
- **Returns (raw)**: `ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpointsErrorBody]`
- **Error**: `DescribeVpcEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsVpcEndpointsDescribe201511Request` | `amazon_opensearch/models/es_vpc_endpoints_describe201511_request.py` |
| `EsVpcEndpointsDescribe201511RequestDict` | `amazon_opensearch/models/es_vpc_endpoints_describe201511_request.py` |
| `DescribeVpcEndpointsResponse` | `amazon_opensearch/models/describe_vpc_endpoints_response.py` |
| `DescribeVpcEndpointsErrorBody` | `amazon_opensearch/errors/describe_vpc_endpoints_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.get_compatible_elasticsearch_versions

- **Route**: `GET /2015-01-01/es/compatibleVersions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_compatible_elasticsearch_versions(*, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `domain_name` — query `domainName`
- **Returns (parsed)**: `GetCompatibleElasticsearchVersionsResponse`
- **Returns (raw)**: `ApiResult[GetCompatibleElasticsearchVersionsResponse, GetCompatibleElasticsearchVersionsErrorBody]`
- **Error**: `GetCompatibleElasticsearchVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompatibleElasticsearchVersionsResponse` | `amazon_opensearch/models/get_compatible_elasticsearch_versions_response.py` |
| `GetCompatibleElasticsearchVersionsErrorBody` | `amazon_opensearch/errors/get_compatible_elasticsearch_versions_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.get_upgrade_history

- **Route**: `GET /2021-01-01/opensearch/upgradeDomain/{DomainName}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_upgrade_history(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetUpgradeHistoryResponse`
- **Returns (raw)**: `ApiResult[GetUpgradeHistoryResponse, GetUpgradeHistoryErrorBody]`
- **Error**: `GetUpgradeHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUpgradeHistoryResponse` | `amazon_opensearch/models/get_upgrade_history_response.py` |
| `GetUpgradeHistoryErrorBody` | `amazon_opensearch/errors/get_upgrade_history_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.get_upgrade_history1

- **Route**: `GET /2015-01-01/es/upgradeDomain/{DomainName}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_upgrade_history1(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsGetUpgradeHistoryResponse`
- **Returns (raw)**: `ApiResult[EsGetUpgradeHistoryResponse, GetUpgradeHistory1ErrorBody]`
- **Error**: `GetUpgradeHistory1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsGetUpgradeHistoryResponse` | `amazon_opensearch/models/es_get_upgrade_history_response.py` |
| `GetUpgradeHistory1ErrorBody` | `amazon_opensearch/errors/get_upgrade_history1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.get_upgrade_status

- **Route**: `GET /2021-01-01/opensearch/upgradeDomain/{DomainName}/status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_upgrade_status(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `GetUpgradeStatusResponse`
- **Returns (raw)**: `ApiResult[GetUpgradeStatusResponse, GetUpgradeStatusErrorBody]`
- **Error**: `GetUpgradeStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUpgradeStatusResponse` | `amazon_opensearch/models/get_upgrade_status_response.py` |
| `GetUpgradeStatusErrorBody` | `amazon_opensearch/errors/get_upgrade_status_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.get_upgrade_status1

- **Route**: `GET /2015-01-01/es/upgradeDomain/{DomainName}/status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_upgrade_status1(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `EsGetUpgradeStatusResponse`
- **Returns (raw)**: `ApiResult[EsGetUpgradeStatusResponse, GetUpgradeStatus1ErrorBody]`
- **Error**: `GetUpgradeStatus1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsGetUpgradeStatusResponse` | `amazon_opensearch/models/es_get_upgrade_status_response.py` |
| `GetUpgradeStatus1ErrorBody` | `amazon_opensearch/errors/get_upgrade_status1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_elasticsearch_instance_types

- **Route**: `GET /2015-01-01/es/instanceTypes/{ElasticsearchVersion}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_elasticsearch_instance_types(elasticsearch_version: str, *, domain_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `elasticsearch_version`
- **Params**: `elasticsearch_version` — path `ElasticsearchVersion` · `domain_name` — query `domainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListElasticsearchInstanceTypesResponse`
- **Returns (raw)**: `ApiResult[ListElasticsearchInstanceTypesResponse, ListElasticsearchInstanceTypesErrorBody]`
- **Error**: `ListElasticsearchInstanceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListElasticsearchInstanceTypesResponse` | `amazon_opensearch/models/list_elasticsearch_instance_types_response.py` |
| `ListElasticsearchInstanceTypesErrorBody` | `amazon_opensearch/errors/list_elasticsearch_instance_types_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_elasticsearch_versions

- **Route**: `GET /2015-01-01/es/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_elasticsearch_versions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListElasticsearchVersionsResponse`
- **Returns (raw)**: `ApiResult[ListElasticsearchVersionsResponse, ListElasticsearchVersionsErrorBody]`
- **Error**: `ListElasticsearchVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListElasticsearchVersionsResponse` | `amazon_opensearch/models/list_elasticsearch_versions_response.py` |
| `ListElasticsearchVersionsErrorBody` | `amazon_opensearch/errors/list_elasticsearch_versions_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_vpc_endpoint_access

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/listVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoint_access(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListVpcEndpointAccessResponse`
- **Returns (raw)**: `ApiResult[ListVpcEndpointAccessResponse, ListVpcEndpointAccessErrorBody]`
- **Error**: `ListVpcEndpointAccessErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListVpcEndpointAccessResponse` | `amazon_opensearch/models/list_vpc_endpoint_access_response.py` |
| `ListVpcEndpointAccessErrorBody` | `amazon_opensearch/errors/list_vpc_endpoint_access_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_vpc_endpoint_access1

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/listVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoint_access1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListVpcEndpointAccessResponse`
- **Returns (raw)**: `ApiResult[EsListVpcEndpointAccessResponse, ListVpcEndpointAccess1ErrorBody]`
- **Error**: `ListVpcEndpointAccess1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListVpcEndpointAccessResponse` | `amazon_opensearch/models/es_list_vpc_endpoint_access_response.py` |
| `ListVpcEndpointAccess1ErrorBody` | `amazon_opensearch/errors/list_vpc_endpoint_access1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_vpc_endpoints

- **Route**: `GET /2015-01-01/es/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoints(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListVpcEndpointsResponse`
- **Returns (raw)**: `ApiResult[EsListVpcEndpointsResponse, ListVpcEndpointsErrorBody]`
- **Error**: `ListVpcEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListVpcEndpointsResponse` | `amazon_opensearch/models/es_list_vpc_endpoints_response.py` |
| `ListVpcEndpointsErrorBody` | `amazon_opensearch/errors/list_vpc_endpoints_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_vpc_endpoints_for_domain

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoints_for_domain(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListVpcEndpointsForDomainResponse`
- **Returns (raw)**: `ApiResult[ListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomainErrorBody]`
- **Error**: `ListVpcEndpointsForDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListVpcEndpointsForDomainResponse` | `amazon_opensearch/models/list_vpc_endpoints_for_domain_response.py` |
| `ListVpcEndpointsForDomainErrorBody` | `amazon_opensearch/errors/list_vpc_endpoints_for_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.list_vpc_endpoints_for_domain1

- **Route**: `GET /2015-01-01/es/domain/{DomainName}/vpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_vpc_endpoints_for_domain1(domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsListVpcEndpointsForDomainResponse`
- **Returns (raw)**: `ApiResult[EsListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomain1ErrorBody]`
- **Error**: `ListVpcEndpointsForDomain1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsListVpcEndpointsForDomainResponse` | `amazon_opensearch/models/es_list_vpc_endpoints_for_domain_response.py` |
| `ListVpcEndpointsForDomain1ErrorBody` | `amazon_opensearch/errors/list_vpc_endpoints_for_domain1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.purchase_reserved_elasticsearch_instance_offering

- **Route**: `POST /2015-01-01/es/purchaseReservedInstanceOffering`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def purchase_reserved_elasticsearch_instance_offering(*, body: EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PurchaseReservedElasticsearchInstanceOfferingResponse`
- **Returns (raw)**: `ApiResult[PurchaseReservedElasticsearchInstanceOfferingResponse, PurchaseReservedElasticsearchInstanceOfferingErrorBody]`
- **Error**: `PurchaseReservedElasticsearchInstanceOfferingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsPurchaseReservedInstanceOffering201511Request` | `amazon_opensearch/models/es_purchase_reserved_instance_offering201511_request.py` |
| `EsPurchaseReservedInstanceOffering201511RequestDict` | `amazon_opensearch/models/es_purchase_reserved_instance_offering201511_request.py` |
| `PurchaseReservedElasticsearchInstanceOfferingResponse` | `amazon_opensearch/models/purchase_reserved_elasticsearch_instance_offering_response.py` |
| `PurchaseReservedElasticsearchInstanceOfferingErrorBody` | `amazon_opensearch/errors/purchase_reserved_elasticsearch_instance_offering_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.reject_inbound_cross_cluster_search_connection

- **Route**: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/reject`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def reject_inbound_cross_cluster_search_connection(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `RejectInboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnectionErrorBody]`
- **Error**: `RejectInboundCrossClusterSearchConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectInboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py` |
| `RejectInboundCrossClusterSearchConnectionErrorBody` | `amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.es.revoke_vpc_endpoint_access

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/revokeVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def revoke_vpc_endpoint_access(domain_name: str, *, body: OpensearchDomainRevokeVpcEndpointAccess202111Request | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RevokeVpcEndpointAccessErrorBody]`
- **Error**: `RevokeVpcEndpointAccessErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainRevokeVpcEndpointAccess202111Request` | `amazon_opensearch/models/opensearch_domain_revoke_vpc_endpoint_access202111_request.py` |
| `OpensearchDomainRevokeVpcEndpointAccess202111RequestDict` | `amazon_opensearch/models/opensearch_domain_revoke_vpc_endpoint_access202111_request.py` |
| `RevokeVpcEndpointAccessErrorBody` | `amazon_opensearch/errors/revoke_vpc_endpoint_access_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.revoke_vpc_endpoint_access1

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/revokeVpcEndpointAccess`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def revoke_vpc_endpoint_access1(domain_name: str, *, body: EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RevokeVpcEndpointAccess1ErrorBody]`
- **Error**: `RevokeVpcEndpointAccess1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainRevokeVpcEndpointAccess201511Request` | `amazon_opensearch/models/es_domain_revoke_vpc_endpoint_access201511_request.py` |
| `EsDomainRevokeVpcEndpointAccess201511RequestDict` | `amazon_opensearch/models/es_domain_revoke_vpc_endpoint_access201511_request.py` |
| `RevokeVpcEndpointAccess1ErrorBody` | `amazon_opensearch/errors/revoke_vpc_endpoint_access1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.start_elasticsearch_service_software_update

- **Route**: `POST /2015-01-01/es/serviceSoftwareUpdate/start`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def start_elasticsearch_service_software_update(*, body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartElasticsearchServiceSoftwareUpdateResponse`
- **Returns (raw)**: `ApiResult[StartElasticsearchServiceSoftwareUpdateResponse, StartElasticsearchServiceSoftwareUpdateErrorBody]`
- **Error**: `StartElasticsearchServiceSoftwareUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsServiceSoftwareUpdateStart201511Request` | `amazon_opensearch/models/es_service_software_update_start201511_request.py` |
| `EsServiceSoftwareUpdateStart201511RequestDict` | `amazon_opensearch/models/es_service_software_update_start201511_request.py` |
| `StartElasticsearchServiceSoftwareUpdateResponse` | `amazon_opensearch/models/start_elasticsearch_service_software_update_response.py` |
| `StartElasticsearchServiceSoftwareUpdateErrorBody` | `amazon_opensearch/errors/start_elasticsearch_service_software_update_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.update_elasticsearch_domain_config2

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_elasticsearch_domain_config2(domain_name: str, *, body: EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateElasticsearchDomainConfigResponse`
- **Returns (raw)**: `ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfig2ErrorBody]`
- **Error**: `UpdateElasticsearchDomainConfig2ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `InvalidTypeException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi` | `amazon_opensearch/models/es_domain_config201511_request_amazon_open_search_service_es_api.py` |
| `EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict` | `amazon_opensearch/models/es_domain_config201511_request_amazon_open_search_service_es_api.py` |
| `UpdateElasticsearchDomainConfigResponse` | `amazon_opensearch/models/update_elasticsearch_domain_config_response.py` |
| `UpdateElasticsearchDomainConfig2ErrorBody` | `amazon_opensearch/errors/update_elasticsearch_domain_config2_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `InvalidTypeException` | `amazon_opensearch/models/invalid_type_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.update_vpc_endpoint

- **Route**: `POST /2015-01-01/es/vpcEndpoints/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_vpc_endpoint(*, body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateVpcEndpointResponse`
- **Returns (raw)**: `ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpointErrorBody]`
- **Error**: `UpdateVpcEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsVpcEndpointsUpdate201511Request` | `amazon_opensearch/models/es_vpc_endpoints_update201511_request.py` |
| `EsVpcEndpointsUpdate201511RequestDict` | `amazon_opensearch/models/es_vpc_endpoints_update201511_request.py` |
| `UpdateVpcEndpointResponse` | `amazon_opensearch/models/update_vpc_endpoint_response.py` |
| `UpdateVpcEndpointErrorBody` | `amazon_opensearch/errors/update_vpc_endpoint_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.es.upgrade_elasticsearch_domain

- **Route**: `POST /2015-01-01/es/upgradeDomain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def upgrade_elasticsearch_domain(*, body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpgradeElasticsearchDomainResponse`
- **Returns (raw)**: `ApiResult[UpgradeElasticsearchDomainResponse, UpgradeElasticsearchDomainErrorBody]`
- **Error**: `UpgradeElasticsearchDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsUpgradeDomain201511Request` | `amazon_opensearch/models/es_upgrade_domain201511_request.py` |
| `EsUpgradeDomain201511RequestDict` | `amazon_opensearch/models/es_upgrade_domain201511_request.py` |
| `UpgradeElasticsearchDomainResponse` | `amazon_opensearch/models/upgrade_elasticsearch_domain_response.py` |
| `UpgradeElasticsearchDomainErrorBody` | `amazon_opensearch/errors/upgrade_elasticsearch_domain_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

