<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_opensearch/apis/operations.py` · 29 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.accept_inbound_connection

- **Route**: `PUT /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/accept`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def accept_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `AcceptInboundConnectionResponse`
- **Returns (raw)**: `ApiResult[AcceptInboundConnectionResponse, AcceptInboundConnectionErrorBody]`
- **Error**: `AcceptInboundConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptInboundConnectionResponse` | `amazon_opensearch/models/accept_inbound_connection_response.py` |
| `AcceptInboundConnectionErrorBody` | `amazon_opensearch/errors/accept_inbound_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.operations.accept_inbound_cross_cluster_search_connection2

- **Route**: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def accept_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `AcceptInboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnection2ErrorBody]`
- **Error**: `AcceptInboundCrossClusterSearchConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptInboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/accept_inbound_cross_cluster_search_connection_response.py` |
| `AcceptInboundCrossClusterSearchConnection2ErrorBody` | `amazon_opensearch/errors/accept_inbound_cross_cluster_search_connection2_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.operations.attach_data_source

- **Route**: `POST /2021-01-01/opensearch/application/{id}/attachDataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def attach_data_source(id_: str, *, body: OpensearchApplicationAttachDataSource202111Request | OpensearchApplicationAttachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AttachDataSourceResponse`
- **Returns (raw)**: `ApiResult[AttachDataSourceResponse, AttachDataSourceErrorBody]`
- **Error**: `AttachDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplicationAttachDataSource202111Request` | `amazon_opensearch/models/opensearch_application_attach_data_source202111_request.py` |
| `OpensearchApplicationAttachDataSource202111RequestDict` | `amazon_opensearch/models/opensearch_application_attach_data_source202111_request.py` |
| `AttachDataSourceResponse` | `amazon_opensearch/models/attach_data_source_response.py` |
| `AttachDataSourceErrorBody` | `amazon_opensearch/errors/attach_data_source_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.batch_get_effective_lifecycle_policy

- **Route**: `POST /#BatchGetEffectiveLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_effective_lifecycle_policy(x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetEffectiveLifecyclePolicyErrorBody]`
- **Error**: `BatchGetEffectiveLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr` | `amazon_opensearch/models/enums/x_amz_target_amazon_open_search_service_operations_api.py` |
| `BatchGetEffectiveLifecyclePolicyErrorBody` | `amazon_opensearch/errors/batch_get_effective_lifecycle_policy_error.py` |

### client.operations.batch_get_vpc_endpoint

- **Route**: `POST /#BatchGetVpcEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_vpc_endpoint(x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetVpcEndpointErrorBody]`
- **Error**: `BatchGetVpcEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetVpcEndpointOrStr` | `amazon_opensearch/models/enums/x_amz_target_batch_get_vpc_endpoint.py` |
| `BatchGetVpcEndpointErrorBody` | `amazon_opensearch/errors/batch_get_vpc_endpoint_error.py` |

### client.operations.describe_data_source_attachment

- **Route**: `POST /2021-01-01/opensearch/application/{id}/describeDataSourceAttachment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_data_source_attachment(id_: str, *, body: OpensearchApplicationDescribeDataSourceAttachment202111Request | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DescribeDataSourceAttachmentResponse`
- **Returns (raw)**: `ApiResult[DescribeDataSourceAttachmentResponse, DescribeDataSourceAttachmentErrorBody]`
- **Error**: `DescribeDataSourceAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplicationDescribeDataSourceAttachment202111Request` | `amazon_opensearch/models/opensearch_application_describe_data_source_attachment202111_request.py` |
| `OpensearchApplicationDescribeDataSourceAttachment202111RequestDict` | `amazon_opensearch/models/opensearch_application_describe_data_source_attachment202111_request.py` |
| `DescribeDataSourceAttachmentResponse` | `amazon_opensearch/models/describe_data_source_attachment_response.py` |
| `DescribeDataSourceAttachmentErrorBody` | `amazon_opensearch/errors/describe_data_source_attachment_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.describe_domain_health

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/health`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_health(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeDomainHealthResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainHealthResponse, DescribeDomainHealthErrorBody]`
- **Error**: `DescribeDomainHealthErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainHealthResponse` | `amazon_opensearch/models/describe_domain_health_response.py` |
| `DescribeDomainHealthErrorBody` | `amazon_opensearch/errors/describe_domain_health_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.describe_domain_nodes

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/nodes`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_domain_nodes(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DescribeDomainNodesResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainNodesResponse, DescribeDomainNodesErrorBody]`
- **Error**: `DescribeDomainNodesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `DependencyFailureException` [424] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainNodesResponse` | `amazon_opensearch/models/describe_domain_nodes_response.py` |
| `DescribeDomainNodesErrorBody` | `amazon_opensearch/errors/describe_domain_nodes_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `DependencyFailureException` | `amazon_opensearch/models/dependency_failure_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.describe_dry_run_progress

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/dryRun`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def describe_dry_run_progress(domain_name: str, *, dry_run_id: str | None = None, load_dry_run_config: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `dry_run_id` — query `dryRunId` · `load_dry_run_config` — query `loadDryRunConfig`
- **Returns (parsed)**: `DescribeDryRunProgressResponse`
- **Returns (raw)**: `ApiResult[DescribeDryRunProgressResponse, DescribeDryRunProgressErrorBody]`
- **Error**: `DescribeDryRunProgressErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDryRunProgressResponse` | `amazon_opensearch/models/describe_dry_run_progress_response.py` |
| `DescribeDryRunProgressErrorBody` | `amazon_opensearch/errors/describe_dry_run_progress_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.detach_data_source

- **Route**: `POST /2021-01-01/opensearch/application/{id}/detachDataSource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def detach_data_source(id_: str, *, body: OpensearchApplicationDetachDataSource202111Request | OpensearchApplicationDetachDataSource202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DetachDataSourceResponse`
- **Returns (raw)**: `ApiResult[DetachDataSourceResponse, DetachDataSourceErrorBody]`
- **Error**: `DetachDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplicationDetachDataSource202111Request` | `amazon_opensearch/models/opensearch_application_detach_data_source202111_request.py` |
| `OpensearchApplicationDetachDataSource202111RequestDict` | `amazon_opensearch/models/opensearch_application_detach_data_source202111_request.py` |
| `DetachDataSourceResponse` | `amazon_opensearch/models/detach_data_source_response.py` |
| `DetachDataSourceErrorBody` | `amazon_opensearch/errors/detach_data_source_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.get_account_settings

- **Route**: `POST /#GetAccountSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountSettingsErrorBody]`
- **Error**: `GetAccountSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccountSettingsOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_account_settings.py` |
| `GetAccountSettingsErrorBody` | `amazon_opensearch/errors/get_account_settings_error.py` |

### client.operations.get_domain_maintenance_status

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/domainMaintenance`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_domain_maintenance_status(domain_name: str, maintenance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `maintenance_id`
- **Params**: `domain_name` — path `DomainName` · `maintenance_id` — query `maintenanceId`
- **Returns (parsed)**: `GetDomainMaintenanceStatusResponse`
- **Returns (raw)**: `ApiResult[GetDomainMaintenanceStatusResponse, GetDomainMaintenanceStatusErrorBody]`
- **Error**: `GetDomainMaintenanceStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainMaintenanceStatusResponse` | `amazon_opensearch/models/get_domain_maintenance_status_response.py` |
| `GetDomainMaintenanceStatusErrorBody` | `amazon_opensearch/errors/get_domain_maintenance_status_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.get_package_version_history

- **Route**: `GET /2021-01-01/packages/{PackageID}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_package_version_history(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetPackageVersionHistoryResponse`
- **Returns (raw)**: `ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistoryErrorBody]`
- **Error**: `GetPackageVersionHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageVersionHistoryResponse` | `amazon_opensearch/models/get_package_version_history_response.py` |
| `GetPackageVersionHistoryErrorBody` | `amazon_opensearch/errors/get_package_version_history_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.get_package_version_history1

- **Route**: `GET /2015-01-01/packages/{PackageID}/history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def get_package_version_history1(package_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_id`
- **Params**: `package_id` — path `PackageID` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `EsGetPackageVersionHistoryResponse`
- **Returns (raw)**: `ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory1ErrorBody]`
- **Error**: `GetPackageVersionHistory1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsGetPackageVersionHistoryResponse` | `amazon_opensearch/models/es_get_package_version_history_response.py` |
| `GetPackageVersionHistory1ErrorBody` | `amazon_opensearch/errors/get_package_version_history1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.get_policies_stats

- **Route**: `POST /#GetPoliciesStats`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policies_stats(x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPoliciesStatsErrorBody]`
- **Error**: `GetPoliciesStatsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPoliciesStatsOrStr` | `amazon_opensearch/models/enums/x_amz_target_get_policies_stats.py` |
| `GetPoliciesStatsErrorBody` | `amazon_opensearch/errors/get_policies_stats_error.py` |

### client.operations.list_data_source_attachments

- **Route**: `POST /2021-01-01/opensearch/application/{id}/listDataSourceAttachments`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_data_source_attachments(id_: str, *, body: OpensearchApplicationListDataSourceAttachments202111Request | OpensearchApplicationListDataSourceAttachments202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ListDataSourceAttachmentsResponse`
- **Returns (raw)**: `ApiResult[ListDataSourceAttachmentsResponse, ListDataSourceAttachmentsErrorBody]`
- **Error**: `ListDataSourceAttachmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchApplicationListDataSourceAttachments202111Request` | `amazon_opensearch/models/opensearch_application_list_data_source_attachments202111_request.py` |
| `OpensearchApplicationListDataSourceAttachments202111RequestDict` | `amazon_opensearch/models/opensearch_application_list_data_source_attachments202111_request.py` |
| `ListDataSourceAttachmentsResponse` | `amazon_opensearch/models/list_data_source_attachments_response.py` |
| `ListDataSourceAttachmentsErrorBody` | `amazon_opensearch/errors/list_data_source_attachments_error.py` |
| `ValidationException` | `amazon_opensearch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_opensearch/models/access_denied_exception.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.list_domain_maintenances

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/domainMaintenances`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_domain_maintenances(domain_name: str, *, action: ActionListDomainMaintenancesOrStr | None = None, status: StatusListDomainMaintenancesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `action` — query · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDomainMaintenancesResponse`
- **Returns (raw)**: `ApiResult[ListDomainMaintenancesResponse, ListDomainMaintenancesErrorBody]`
- **Error**: `ListDomainMaintenancesErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListDomainMaintenancesOrStr` | `amazon_opensearch/models/enums/action_list_domain_maintenances.py` |
| `StatusListDomainMaintenancesOrStr` | `amazon_opensearch/models/enums/status_list_domain_maintenances.py` |
| `ListDomainMaintenancesResponse` | `amazon_opensearch/models/list_domain_maintenances_response.py` |
| `ListDomainMaintenancesErrorBody` | `amazon_opensearch/errors/list_domain_maintenances_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.list_scheduled_actions

- **Route**: `GET /2021-01-01/opensearch/domain/{DomainName}/scheduledActions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def list_scheduled_actions(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListScheduledActionsResponse`
- **Returns (raw)**: `ApiResult[ListScheduledActionsResponse, ListScheduledActionsErrorBody]`
- **Error**: `ListScheduledActionsErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ResourceNotFoundException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListScheduledActionsResponse` | `amazon_opensearch/models/list_scheduled_actions_response.py` |
| `ListScheduledActionsErrorBody` | `amazon_opensearch/errors/list_scheduled_actions_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ResourceNotFoundException` | `amazon_opensearch/models/resource_not_found_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.reject_inbound_connection

- **Route**: `PUT /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/reject`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def reject_inbound_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `RejectInboundConnectionResponse`
- **Returns (raw)**: `ApiResult[RejectInboundConnectionResponse, RejectInboundConnectionErrorBody]`
- **Error**: `RejectInboundConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectInboundConnectionResponse` | `amazon_opensearch/models/reject_inbound_connection_response.py` |
| `RejectInboundConnectionErrorBody` | `amazon_opensearch/errors/reject_inbound_connection_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.operations.reject_inbound_cross_cluster_search_connection2

- **Route**: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/reject`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def reject_inbound_cross_cluster_search_connection2(cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cross_cluster_search_connection_id`
- **Params**: `cross_cluster_search_connection_id` — path `CrossClusterSearchConnectionId`
- **Returns (parsed)**: `RejectInboundCrossClusterSearchConnectionResponse`
- **Returns (raw)**: `ApiResult[RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnection2ErrorBody]`
- **Error**: `RejectInboundCrossClusterSearchConnection2ErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledOperationException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectInboundCrossClusterSearchConnectionResponse` | `amazon_opensearch/models/reject_inbound_cross_cluster_search_connection_response.py` |
| `RejectInboundCrossClusterSearchConnection2ErrorBody` | `amazon_opensearch/errors/reject_inbound_cross_cluster_search_connection2_error.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |

### client.operations.start_domain_maintenance

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/domainMaintenance`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def start_domain_maintenance(domain_name: str, *, body: OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `StartDomainMaintenanceResponse`
- **Returns (raw)**: `ApiResult[StartDomainMaintenanceResponse, StartDomainMaintenanceErrorBody]`
- **Error**: `StartDomainMaintenanceErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainDomainMaintenance202111Request` | `amazon_opensearch/models/opensearch_domain_domain_maintenance202111_request.py` |
| `OpensearchDomainDomainMaintenance202111RequestDict` | `amazon_opensearch/models/opensearch_domain_domain_maintenance202111_request.py` |
| `StartDomainMaintenanceResponse` | `amazon_opensearch/models/start_domain_maintenance_response.py` |
| `StartDomainMaintenanceErrorBody` | `amazon_opensearch/errors/start_domain_maintenance_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_opensearch/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_opensearch/errors/tag_resource_error.py` |

### client.operations.tag_resource_amazon_open_search_service_operations_api

- **Route**: `POST /2022-01-01/osis/tagResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def tag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAmazonOpenSearchServiceOperationsApiErrorBody]`
- **Error**: `TagResourceAmazonOpenSearchServiceOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisTagResource202211Request` | `amazon_opensearch/models/osis_tag_resource202211_request.py` |
| `OsisTagResource202211RequestDict` | `amazon_opensearch/models/osis_tag_resource202211_request.py` |
| `TagResourceAmazonOpenSearchServiceOperationsApiErrorBody` | `amazon_opensearch/errors/tag_resource_amazon_open_search_service_operations_api_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_opensearch/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_opensearch/errors/untag_resource_error.py` |

### client.operations.untag_resource_amazon_open_search_service_operations_api

- **Route**: `POST /2022-01-01/osis/untagResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def untag_resource_amazon_open_search_service_operations_api(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody]`
- **Error**: `UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisUntagResource202211Request` | `amazon_opensearch/models/osis_untag_resource202211_request.py` |
| `OsisUntagResource202211RequestDict` | `amazon_opensearch/models/osis_untag_resource202211_request.py` |
| `UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody` | `amazon_opensearch/errors/untag_resource_amazon_open_search_service_operations_api_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.operations.update_account_settings

- **Route**: `POST /#UpdateAccountSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_account_settings(x_amz_target: XAmzTargetUpdateAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAccountSettingsErrorBody]`
- **Error**: `UpdateAccountSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAccountSettingsOrStr` | `amazon_opensearch/models/enums/x_amz_target_update_account_settings.py` |
| `UpdateAccountSettingsErrorBody` | `amazon_opensearch/errors/update_account_settings_error.py` |

### client.operations.update_clone

- **Route**: `POST /2021-01-01/opensearch/domain/{DomainName}/clone`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_clone(domain_name: str, *, body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateCloneResponse`
- **Returns (raw)**: `ApiResult[UpdateCloneResponse, UpdateCloneErrorBody]`
- **Error**: `UpdateCloneErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainClone202111Request` | `amazon_opensearch/models/opensearch_domain_clone202111_request.py` |
| `OpensearchDomainClone202111RequestDict` | `amazon_opensearch/models/opensearch_domain_clone202111_request.py` |
| `UpdateCloneResponse` | `amazon_opensearch/models/update_clone_response.py` |
| `UpdateCloneErrorBody` | `amazon_opensearch/errors/update_clone_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.update_clone1

- **Route**: `POST /2015-01-01/es/domain/{DomainName}/clone`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_clone1(domain_name: str, *, body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateCloneResponse`
- **Returns (raw)**: `ApiResult[UpdateCloneResponse, UpdateClone1ErrorBody]`
- **Error**: `UpdateClone1ErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `DisabledOperationException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EsDomainClone201511Request` | `amazon_opensearch/models/es_domain_clone201511_request.py` |
| `EsDomainClone201511RequestDict` | `amazon_opensearch/models/es_domain_clone201511_request.py` |
| `UpdateCloneResponse` | `amazon_opensearch/models/update_clone_response.py` |
| `UpdateClone1ErrorBody` | `amazon_opensearch/errors/update_clone1_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `DisabledOperationException` | `amazon_opensearch/models/disabled_operation_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

### client.operations.update_scheduled_action

- **Route**: `PUT /2021-01-01/opensearch/domain/{DomainName}/scheduledAction/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_open_search_service_capability_api`
- **Signature**: `def update_scheduled_action(domain_name: str, *, body: OpensearchDomainScheduledActionUpdate202111Request | OpensearchDomainScheduledActionUpdate202111RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateScheduledActionResponse`
- **Returns (raw)**: `ApiResult[UpdateScheduledActionResponse, UpdateScheduledActionErrorBody]`
- **Error**: `UpdateScheduledActionErrorBody` — **Case A (typed)**
- **Error arms**: `BaseExceptionModel` [400] · `ConflictException` [409] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpensearchDomainScheduledActionUpdate202111Request` | `amazon_opensearch/models/opensearch_domain_scheduled_action_update202111_request.py` |
| `OpensearchDomainScheduledActionUpdate202111RequestDict` | `amazon_opensearch/models/opensearch_domain_scheduled_action_update202111_request.py` |
| `UpdateScheduledActionResponse` | `amazon_opensearch/models/update_scheduled_action_response.py` |
| `UpdateScheduledActionErrorBody` | `amazon_opensearch/errors/update_scheduled_action_error.py` |
| `BaseExceptionModel` | `amazon_opensearch/models/base_exception_model.py` |
| `ConflictException` | `amazon_opensearch/models/conflict_exception.py` |
| `InternalException` | `amazon_opensearch/models/internal_exception.py` |

