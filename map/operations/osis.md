<!-- Generated file — do not edit; regenerated with the SDK. -->

# Osis — operations

Accessor: `client.osis` · Source: `amazon_opensearch/apis/osis.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.osis.create_pipeline

- **Route**: `POST /2022-01-01/osis/createPipeline`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_pipeline(*, body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePipelineResponse`
- **Returns (raw)**: `ApiResult[CreatePipelineResponse, CreatePipelineErrorBody]`
- **Error**: `CreatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisCreatePipeline202211Request` | `amazon_opensearch/models/osis_create_pipeline202211_request.py` |
| `OsisCreatePipeline202211RequestDict` | `amazon_opensearch/models/osis_create_pipeline202211_request.py` |
| `CreatePipelineResponse` | `amazon_opensearch/models/create_pipeline_response.py` |
| `CreatePipelineErrorBody` | `amazon_opensearch/errors/create_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.create_pipeline_endpoint

- **Route**: `POST /2022-01-01/osis/createPipelineEndpoint`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_pipeline_endpoint(*, body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePipelineEndpointResponse`
- **Returns (raw)**: `ApiResult[CreatePipelineEndpointResponse, CreatePipelineEndpointErrorBody]`
- **Error**: `CreatePipelineEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisCreatePipelineEndpoint202211Request` | `amazon_opensearch/models/osis_create_pipeline_endpoint202211_request.py` |
| `OsisCreatePipelineEndpoint202211RequestDict` | `amazon_opensearch/models/osis_create_pipeline_endpoint202211_request.py` |
| `CreatePipelineEndpointResponse` | `amazon_opensearch/models/create_pipeline_endpoint_response.py` |
| `CreatePipelineEndpointErrorBody` | `amazon_opensearch/errors/create_pipeline_endpoint_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.delete_pipeline

- **Route**: `DELETE /2022-01-01/osis/deletePipeline/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePipelineErrorBody]`
- **Error**: `DeletePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisConflictException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePipelineErrorBody` | `amazon_opensearch/errors/delete_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisConflictException` | `amazon_opensearch/models/osis_conflict_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.delete_pipeline_endpoint

- **Route**: `DELETE /2022-01-01/osis/deletePipelineEndpoint/{EndpointId}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_pipeline_endpoint(endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_id`
- **Params**: `endpoint_id` — path `EndpointId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePipelineEndpointErrorBody]`
- **Error**: `DeletePipelineEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePipelineEndpointErrorBody` | `amazon_opensearch/errors/delete_pipeline_endpoint_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.delete_resource_policy

- **Route**: `DELETE /2022-01-01/osis/resourcePolicy/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourcePolicyErrorBody` | `amazon_opensearch/errors/delete_resource_policy_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.get_pipeline

- **Route**: `GET /2022-01-01/osis/getPipeline/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName`
- **Returns (parsed)**: `GetPipelineResponse`
- **Returns (raw)**: `ApiResult[GetPipelineResponse, GetPipelineErrorBody]`
- **Error**: `GetPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPipelineResponse` | `amazon_opensearch/models/get_pipeline_response.py` |
| `GetPipelineErrorBody` | `amazon_opensearch/errors/get_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.get_pipeline_blueprint

- **Route**: `GET /2022-01-01/osis/getPipelineBlueprint/{BlueprintName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_pipeline_blueprint(blueprint_name: str, *, format_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_name`
- **Params**: `blueprint_name` — path `BlueprintName` · `format_` — query `format`
- **Returns (parsed)**: `GetPipelineBlueprintResponse`
- **Returns (raw)**: `ApiResult[GetPipelineBlueprintResponse, GetPipelineBlueprintErrorBody]`
- **Error**: `GetPipelineBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPipelineBlueprintResponse` | `amazon_opensearch/models/get_pipeline_blueprint_response.py` |
| `GetPipelineBlueprintErrorBody` | `amazon_opensearch/errors/get_pipeline_blueprint_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.get_pipeline_change_progress

- **Route**: `GET /2022-01-01/osis/getPipelineChangeProgress/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_pipeline_change_progress(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName`
- **Returns (parsed)**: `GetPipelineChangeProgressResponse`
- **Returns (raw)**: `ApiResult[GetPipelineChangeProgressResponse, GetPipelineChangeProgressErrorBody]`
- **Error**: `GetPipelineChangeProgressErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPipelineChangeProgressResponse` | `amazon_opensearch/models/get_pipeline_change_progress_response.py` |
| `GetPipelineChangeProgressErrorBody` | `amazon_opensearch/errors/get_pipeline_change_progress_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.get_resource_policy

- **Route**: `GET /2022-01-01/osis/resourcePolicy/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_resource_policy(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `GetResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourcePolicyResponse` | `amazon_opensearch/models/get_resource_policy_response.py` |
| `GetResourcePolicyErrorBody` | `amazon_opensearch/errors/get_resource_policy_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.list_pipeline_blueprints

- **Route**: `POST /2022-01-01/osis/listPipelineBlueprints`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_pipeline_blueprints(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ListPipelineBlueprintsResponse`
- **Returns (raw)**: `ApiResult[ListPipelineBlueprintsResponse, ListPipelineBlueprintsErrorBody]`
- **Error**: `ListPipelineBlueprintsErrorBody` — **Case A (typed)**
- **Error arms**: `OsisInvalidPaginationTokenException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPipelineBlueprintsResponse` | `amazon_opensearch/models/list_pipeline_blueprints_response.py` |
| `ListPipelineBlueprintsErrorBody` | `amazon_opensearch/errors/list_pipeline_blueprints_error.py` |
| `OsisInvalidPaginationTokenException` | `amazon_opensearch/models/osis_invalid_pagination_token_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.list_pipeline_endpoint_connections

- **Route**: `GET /2022-01-01/osis/listPipelineEndpointConnections`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_pipeline_endpoint_connections(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPipelineEndpointConnectionsResponse`
- **Returns (raw)**: `ApiResult[ListPipelineEndpointConnectionsResponse, ListPipelineEndpointConnectionsErrorBody]`
- **Error**: `ListPipelineEndpointConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPipelineEndpointConnectionsResponse` | `amazon_opensearch/models/list_pipeline_endpoint_connections_response.py` |
| `ListPipelineEndpointConnectionsErrorBody` | `amazon_opensearch/errors/list_pipeline_endpoint_connections_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.list_pipeline_endpoints

- **Route**: `GET /2022-01-01/osis/listPipelineEndpoints`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_pipeline_endpoints(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPipelineEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListPipelineEndpointsResponse, ListPipelineEndpointsErrorBody]`
- **Error**: `ListPipelineEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPipelineEndpointsResponse` | `amazon_opensearch/models/list_pipeline_endpoints_response.py` |
| `ListPipelineEndpointsErrorBody` | `amazon_opensearch/errors/list_pipeline_endpoints_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.list_pipelines

- **Route**: `GET /2022-01-01/osis/listPipelines`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_pipelines(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPipelinesResponse`
- **Returns (raw)**: `ApiResult[ListPipelinesResponse, ListPipelinesErrorBody]`
- **Error**: `ListPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `OsisInvalidPaginationTokenException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPipelinesResponse` | `amazon_opensearch/models/list_pipelines_response.py` |
| `ListPipelinesErrorBody` | `amazon_opensearch/errors/list_pipelines_error.py` |
| `OsisInvalidPaginationTokenException` | `amazon_opensearch/models/osis_invalid_pagination_token_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.list_tags_for_resource

- **Route**: `GET /2022-01-01/osis/listTagsForResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_tags_for_resource(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query
- **Returns (parsed)**: `OsisListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[OsisListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisListTagsForResourceResponse` | `amazon_opensearch/models/osis_list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_opensearch/errors/list_tags_for_resource_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.put_resource_policy

- **Route**: `PUT /2022-01-01/osis/resourcePolicy/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def put_resource_policy(resource_arn: str, *, body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `PutResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisResourcePolicy202211Request` | `amazon_opensearch/models/osis_resource_policy202211_request.py` |
| `OsisResourcePolicy202211RequestDict` | `amazon_opensearch/models/osis_resource_policy202211_request.py` |
| `PutResourcePolicyResponse` | `amazon_opensearch/models/put_resource_policy_response.py` |
| `PutResourcePolicyErrorBody` | `amazon_opensearch/errors/put_resource_policy_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.revoke_pipeline_endpoint_connections

- **Route**: `POST /2022-01-01/osis/revokePipelineEndpointConnections`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def revoke_pipeline_endpoint_connections(*, body: OsisRevokePipelineEndpointConnections202211Request | OsisRevokePipelineEndpointConnections202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RevokePipelineEndpointConnectionsResponse`
- **Returns (raw)**: `ApiResult[RevokePipelineEndpointConnectionsResponse, RevokePipelineEndpointConnectionsErrorBody]`
- **Error**: `RevokePipelineEndpointConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisRevokePipelineEndpointConnections202211Request` | `amazon_opensearch/models/osis_revoke_pipeline_endpoint_connections202211_request.py` |
| `OsisRevokePipelineEndpointConnections202211RequestDict` | `amazon_opensearch/models/osis_revoke_pipeline_endpoint_connections202211_request.py` |
| `RevokePipelineEndpointConnectionsResponse` | `amazon_opensearch/models/revoke_pipeline_endpoint_connections_response.py` |
| `RevokePipelineEndpointConnectionsErrorBody` | `amazon_opensearch/errors/revoke_pipeline_endpoint_connections_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.start_pipeline

- **Route**: `PUT /2022-01-01/osis/startPipeline/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def start_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName`
- **Returns (parsed)**: `StartPipelineResponse`
- **Returns (raw)**: `ApiResult[StartPipelineResponse, StartPipelineErrorBody]`
- **Error**: `StartPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisConflictException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartPipelineResponse` | `amazon_opensearch/models/start_pipeline_response.py` |
| `StartPipelineErrorBody` | `amazon_opensearch/errors/start_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisConflictException` | `amazon_opensearch/models/osis_conflict_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.stop_pipeline

- **Route**: `PUT /2022-01-01/osis/stopPipeline/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def stop_pipeline(pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName`
- **Returns (parsed)**: `StopPipelineResponse`
- **Returns (raw)**: `ApiResult[StopPipelineResponse, StopPipelineErrorBody]`
- **Error**: `StopPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisConflictException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopPipelineResponse` | `amazon_opensearch/models/stop_pipeline_response.py` |
| `StopPipelineErrorBody` | `amazon_opensearch/errors/stop_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisConflictException` | `amazon_opensearch/models/osis_conflict_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.tag_resource2

- **Route**: `POST /2022-01-01/osis/tagResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def tag_resource2(arn: str, *, body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResource2ErrorBody]`
- **Error**: `TagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisTagResource202211Request` | `amazon_opensearch/models/osis_tag_resource202211_request.py` |
| `OsisTagResource202211RequestDict` | `amazon_opensearch/models/osis_tag_resource202211_request.py` |
| `TagResource2ErrorBody` | `amazon_opensearch/errors/tag_resource2_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.untag_resource2

- **Route**: `POST /2022-01-01/osis/untagResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def untag_resource2(arn: str, *, body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — query · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisUntagResource202211Request` | `amazon_opensearch/models/osis_untag_resource202211_request.py` |
| `OsisUntagResource202211RequestDict` | `amazon_opensearch/models/osis_untag_resource202211_request.py` |
| `UntagResource2ErrorBody` | `amazon_opensearch/errors/untag_resource2_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.update_pipeline

- **Route**: `PUT /2022-01-01/osis/updatePipeline/{PipelineName}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_pipeline(pipeline_name: str, *, body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_name`
- **Params**: `pipeline_name` — path `PipelineName` · `body` — JSON body
- **Returns (parsed)**: `UpdatePipelineResponse`
- **Returns (raw)**: `ApiResult[UpdatePipelineResponse, UpdatePipelineErrorBody]`
- **Error**: `UpdatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisResourceNotFoundException` [404] · `OsisConflictException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisUpdatePipeline202211Request` | `amazon_opensearch/models/osis_update_pipeline202211_request.py` |
| `OsisUpdatePipeline202211RequestDict` | `amazon_opensearch/models/osis_update_pipeline202211_request.py` |
| `UpdatePipelineResponse` | `amazon_opensearch/models/update_pipeline_response.py` |
| `UpdatePipelineErrorBody` | `amazon_opensearch/errors/update_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisResourceNotFoundException` | `amazon_opensearch/models/osis_resource_not_found_exception.py` |
| `OsisConflictException` | `amazon_opensearch/models/osis_conflict_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

### client.osis.validate_pipeline

- **Route**: `POST /2022-01-01/osis/validatePipeline`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def validate_pipeline(*, body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ValidatePipelineResponse`
- **Returns (raw)**: `ApiResult[ValidatePipelineResponse, ValidatePipelineErrorBody]`
- **Error**: `ValidatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `OsisValidationException` [400] · `OsisAccessDeniedException` [403] · `OsisDisabledOperationException` [409] · `OsisInternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OsisValidatePipeline202211Request` | `amazon_opensearch/models/osis_validate_pipeline202211_request.py` |
| `OsisValidatePipeline202211RequestDict` | `amazon_opensearch/models/osis_validate_pipeline202211_request.py` |
| `ValidatePipelineResponse` | `amazon_opensearch/models/validate_pipeline_response.py` |
| `ValidatePipelineErrorBody` | `amazon_opensearch/errors/validate_pipeline_error.py` |
| `OsisValidationException` | `amazon_opensearch/models/osis_validation_exception.py` |
| `OsisAccessDeniedException` | `amazon_opensearch/models/osis_access_denied_exception.py` |
| `OsisDisabledOperationException` | `amazon_opensearch/models/osis_disabled_operation_exception.py` |
| `OsisInternalException` | `amazon_opensearch/models/osis_internal_exception.py` |

