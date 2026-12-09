from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_pipeline_endpoint_error import (
    CreatePipelineEndpointErrorBody,
    create_pipeline_endpoint_error_mapper,
)
from ..errors.create_pipeline_error import CreatePipelineErrorBody, create_pipeline_error_mapper
from ..errors.delete_pipeline_endpoint_error import (
    DeletePipelineEndpointErrorBody,
    delete_pipeline_endpoint_error_mapper,
)
from ..errors.delete_pipeline_error import DeletePipelineErrorBody, delete_pipeline_error_mapper
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_pipeline_blueprint_error import GetPipelineBlueprintErrorBody, get_pipeline_blueprint_error_mapper
from ..errors.get_pipeline_change_progress_error import (
    GetPipelineChangeProgressErrorBody,
    get_pipeline_change_progress_error_mapper,
)
from ..errors.get_pipeline_error import GetPipelineErrorBody, get_pipeline_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.list_pipeline_blueprints_error import (
    ListPipelineBlueprintsErrorBody,
    list_pipeline_blueprints_error_mapper,
)
from ..errors.list_pipeline_endpoint_connections_error import (
    ListPipelineEndpointConnectionsErrorBody,
    list_pipeline_endpoint_connections_error_mapper,
)
from ..errors.list_pipeline_endpoints_error import ListPipelineEndpointsErrorBody, list_pipeline_endpoints_error_mapper
from ..errors.list_pipelines_error import ListPipelinesErrorBody, list_pipelines_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..errors.revoke_pipeline_endpoint_connections_error import (
    RevokePipelineEndpointConnectionsErrorBody,
    revoke_pipeline_endpoint_connections_error_mapper,
)
from ..errors.start_pipeline_error import StartPipelineErrorBody, start_pipeline_error_mapper
from ..errors.stop_pipeline_error import StopPipelineErrorBody, stop_pipeline_error_mapper
from ..errors.tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from ..errors.untag_resource2_error import UntagResource2ErrorBody, untag_resource2_error_mapper
from ..errors.update_pipeline_error import UpdatePipelineErrorBody, update_pipeline_error_mapper
from ..errors.validate_pipeline_error import ValidatePipelineErrorBody, validate_pipeline_error_mapper
from ..models.create_pipeline_endpoint_response import CreatePipelineEndpointResponse
from ..models.create_pipeline_response import CreatePipelineResponse
from ..models.get_pipeline_blueprint_response import GetPipelineBlueprintResponse
from ..models.get_pipeline_change_progress_response import GetPipelineChangeProgressResponse
from ..models.get_pipeline_response import GetPipelineResponse
from ..models.get_resource_policy_response import GetResourcePolicyResponse
from ..models.list_pipeline_blueprints_response import ListPipelineBlueprintsResponse
from ..models.list_pipeline_endpoint_connections_response import ListPipelineEndpointConnectionsResponse
from ..models.list_pipeline_endpoints_response import ListPipelineEndpointsResponse
from ..models.list_pipelines_response import ListPipelinesResponse
from ..models.osis_create_pipeline202211_request import (
    OsisCreatePipeline202211Request,
    OsisCreatePipeline202211RequestDict,
)
from ..models.osis_create_pipeline_endpoint202211_request import (
    OsisCreatePipelineEndpoint202211Request,
    OsisCreatePipelineEndpoint202211RequestDict,
)
from ..models.osis_list_tags_for_resource_response import OsisListTagsForResourceResponse
from ..models.osis_resource_policy202211_request import (
    OsisResourcePolicy202211Request,
    OsisResourcePolicy202211RequestDict,
)
from ..models.osis_revoke_pipeline_endpoint_connections202211_request import (
    OsisRevokePipelineEndpointConnections202211Request,
    OsisRevokePipelineEndpointConnections202211RequestDict,
)
from ..models.osis_tag_resource202211_request import OsisTagResource202211Request, OsisTagResource202211RequestDict
from ..models.osis_untag_resource202211_request import (
    OsisUntagResource202211Request,
    OsisUntagResource202211RequestDict,
)
from ..models.osis_update_pipeline202211_request import (
    OsisUpdatePipeline202211Request,
    OsisUpdatePipeline202211RequestDict,
)
from ..models.osis_validate_pipeline202211_request import (
    OsisValidatePipeline202211Request,
    OsisValidatePipeline202211RequestDict,
)
from ..models.put_resource_policy_response import PutResourcePolicyResponse
from ..models.revoke_pipeline_endpoint_connections_response import RevokePipelineEndpointConnectionsResponse
from ..models.start_pipeline_response import StartPipelineResponse
from ..models.stop_pipeline_response import StopPipelineResponse
from ..models.update_pipeline_response import UpdatePipelineResponse
from ..models.validate_pipeline_response import ValidatePipelineResponse
from ..server.server import Server


class Osis:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OsisWithRawResponse(client, server, auth)

    def create_pipeline(
        self,
        *,
        body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePipelineResponse:
        """Creates an OpenSearch Ingestion pipeline. For more information, see Creating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException;
                ResourceAlreadyExistsException InternalException ResourceNotFoundException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisResourceNotFoundException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.create_pipeline(body=body, request_options=request_options))

    def create_pipeline_endpoint(
        self,
        *,
        body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePipelineEndpointResponse:
        """Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from
        your VPC into pipelines that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.create_pipeline_endpoint(body=body, request_options=request_options))

    def delete_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an OpenSearch Ingestion pipeline. For more information, see Deleting Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_pipeline(pipeline_name, request_options=request_options))

    def delete_pipeline_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.

        Args:
            endpoint_id: The unique identifier of the pipeline endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_pipeline_endpoint(endpoint_id, request_options=request_options))

    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource-based policy from an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to delete the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options))

    def get_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPipelineResponse:
        """Retrieves information about an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.get_pipeline(pipeline_name, request_options=request_options))

    def get_pipeline_blueprint(
        self, blueprint_name: str, *, format_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetPipelineBlueprintResponse:
        """Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the
        configuration needed for a CreatePipeline request. For more information, see Using blueprints to create a
        pipeline.

        Args:
            blueprint_name: The name of the blueprint to retrieve.
            format_: The format format of the blueprint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.get_pipeline_blueprint(
                blueprint_name, format_=format_, request_options=request_options
            ),
        )

    def get_pipeline_change_progress(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPipelineChangeProgressResponse:
        """Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently,
        this operation only returns information when a pipeline is being created. For more information, see Tracking the
        status of pipeline creation.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.get_pipeline_change_progress(pipeline_name, request_options=request_options)
        )

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to retrieve the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    def list_pipeline_blueprints(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListPipelineBlueprintsResponse:
        """Retrieves a list of all available blueprints for Data Prepper. For more information, see Using blueprints to
        create a pipeline.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException
                InvalidPaginationTokenException; ValidationException ``error`` is ``OsisInvalidPaginationTokenException
                | OsisAccessDeniedException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.list_pipeline_blueprints(request_options=request_options))

    def list_pipeline_endpoint_connections(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPipelineEndpointConnectionsResponse:
        """Lists the pipeline endpoints connected to pipelines in your account.

        Args:
            max_results: The maximum number of pipeline endpoint connections to return in the response.
            next_token: If your initial ListPipelineEndpointConnections operation returns a nextToken, you can include
                the returned nextToken in subsequent ListPipelineEndpointConnections operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pipeline_endpoint_connections(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_pipeline_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPipelineEndpointsResponse:
        """Lists all pipeline endpoints in your account.

        Args:
            max_results: The maximum number of pipeline endpoints to return in the response.
            next_token: If your initial ListPipelineEndpoints operation returns a NextToken, you can include the
                returned NextToken in subsequent ListPipelineEndpoints operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pipeline_endpoints(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_pipelines(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPipelinesResponse:
        """Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more
        information, see Viewing Amazon OpenSearch Ingestion pipelines.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPipelines operation returns a nextToken, you can include the returned
                nextToken in subsequent ListPipelines operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException
                InvalidPaginationTokenException; ValidationException ``error`` is ``OsisInvalidPaginationTokenException
                | OsisAccessDeniedException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pipelines(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_tags_for_resource(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> OsisListTagsForResourceResponse:
        """Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see Tagging
        Amazon OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to retrieve tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(arn, request_options=request_options))

    def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyResponse:
        """Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant
        permissions to principals to perform actions on the resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to attach the policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.put_resource_policy(resource_arn, body=body, request_options=request_options)
        )

    def revoke_pipeline_endpoint_connections(
        self,
        *,
        body: (
            OsisRevokePipelineEndpointConnections202211Request
            | OsisRevokePipelineEndpointConnections202211RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RevokePipelineEndpointConnectionsResponse:
        """Revokes pipeline endpoints from specified endpoint IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.revoke_pipeline_endpoint_connections(body=body, request_options=request_options)
        )

    def start_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StartPipelineResponse:
        """Starts an OpenSearch Ingestion pipeline. For more information, see Starting an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.start_pipeline(pipeline_name, request_options=request_options))

    def stop_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopPipelineResponse:
        """Stops an OpenSearch Ingestion pipeline. For more information, see Stopping an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.stop_pipeline(pipeline_name, request_options=request_options))

    def tag_resource2(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource2(arn, body=body, request_options=request_options))

    def untag_resource2(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource2(arn, body=body, request_options=request_options))

    def update_pipeline(
        self,
        pipeline_name: str,
        *,
        body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePipelineResponse:
        """Updates an OpenSearch Ingestion pipeline. For more information, see Updating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.update_pipeline(pipeline_name, body=body, request_options=request_options)
        )

    def validate_pipeline(
        self,
        *,
        body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ValidatePipelineResponse:
        """Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more
        information, see Creating Amazon OpenSearch Ingestion pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(self._with_raw_response.validate_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OsisWithRawResponse:
        return self._with_raw_response


class AsyncOsis:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOsisWithRawResponse(client, server, auth)

    async def create_pipeline(
        self,
        *,
        body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePipelineResponse:
        """Creates an OpenSearch Ingestion pipeline. For more information, see Creating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException;
                ResourceAlreadyExistsException InternalException ResourceNotFoundException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisResourceNotFoundException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_pipeline(body=body, request_options=request_options))

    async def create_pipeline_endpoint(
        self,
        *,
        body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePipelineEndpointResponse:
        """Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from
        your VPC into pipelines that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_pipeline_endpoint(body=body, request_options=request_options)
        )

    async def delete_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an OpenSearch Ingestion pipeline. For more information, see Deleting Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_pipeline(pipeline_name, request_options=request_options))

    async def delete_pipeline_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.

        Args:
            endpoint_id: The unique identifier of the pipeline endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_pipeline_endpoint(endpoint_id, request_options=request_options)
        )

    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource-based policy from an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to delete the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options)
        )

    async def get_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPipelineResponse:
        """Retrieves information about an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_pipeline(pipeline_name, request_options=request_options))

    async def get_pipeline_blueprint(
        self,
        blueprint_name: str,
        *,
        format_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPipelineBlueprintResponse:
        """Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the
        configuration needed for a CreatePipeline request. For more information, see Using blueprints to create a
        pipeline.

        Args:
            blueprint_name: The name of the blueprint to retrieve.
            format_: The format format of the blueprint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_pipeline_blueprint(
                blueprint_name, format_=format_, request_options=request_options
            ),
        )

    async def get_pipeline_change_progress(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPipelineChangeProgressResponse:
        """Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently,
        this operation only returns information when a pipeline is being created. For more information, see Tracking the
        status of pipeline creation.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_pipeline_change_progress(pipeline_name, request_options=request_options)
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to retrieve the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    async def list_pipeline_blueprints(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListPipelineBlueprintsResponse:
        """Retrieves a list of all available blueprints for Data Prepper. For more information, see Using blueprints to
        create a pipeline.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException
                InvalidPaginationTokenException; ValidationException ``error`` is ``OsisInvalidPaginationTokenException
                | OsisAccessDeniedException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_pipeline_blueprints(request_options=request_options))

    async def list_pipeline_endpoint_connections(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPipelineEndpointConnectionsResponse:
        """Lists the pipeline endpoints connected to pipelines in your account.

        Args:
            max_results: The maximum number of pipeline endpoint connections to return in the response.
            next_token: If your initial ListPipelineEndpointConnections operation returns a nextToken, you can include
                the returned nextToken in subsequent ListPipelineEndpointConnections operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pipeline_endpoint_connections(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_pipeline_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPipelineEndpointsResponse:
        """Lists all pipeline endpoints in your account.

        Args:
            max_results: The maximum number of pipeline endpoints to return in the response.
            next_token: If your initial ListPipelineEndpoints operation returns a NextToken, you can include the
                returned NextToken in subsequent ListPipelineEndpoints operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pipeline_endpoints(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_pipelines(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPipelinesResponse:
        """Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more
        information, see Viewing Amazon OpenSearch Ingestion pipelines.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPipelines operation returns a nextToken, you can include the returned
                nextToken in subsequent ListPipelines operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException
                InvalidPaginationTokenException; ValidationException ``error`` is ``OsisInvalidPaginationTokenException
                | OsisAccessDeniedException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pipelines(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_tags_for_resource(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OsisListTagsForResourceResponse:
        """Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see Tagging
        Amazon OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to retrieve tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource(arn, request_options=request_options))

    async def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyResponse:
        """Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant
        permissions to principals to perform actions on the resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to attach the policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_resource_policy(resource_arn, body=body, request_options=request_options)
        )

    async def revoke_pipeline_endpoint_connections(
        self,
        *,
        body: (
            OsisRevokePipelineEndpointConnections202211Request
            | OsisRevokePipelineEndpointConnections202211RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RevokePipelineEndpointConnectionsResponse:
        """Revokes pipeline endpoints from specified endpoint IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_pipeline_endpoint_connections(
                body=body, request_options=request_options
            ),
        )

    async def start_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartPipelineResponse:
        """Starts an OpenSearch Ingestion pipeline. For more information, see Starting an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.start_pipeline(pipeline_name, request_options=request_options))

    async def stop_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopPipelineResponse:
        """Stops an OpenSearch Ingestion pipeline. For more information, see Stopping an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.stop_pipeline(pipeline_name, request_options=request_options))

    async def tag_resource2(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource2(arn, body=body, request_options=request_options))

    async def untag_resource2(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.untag_resource2(arn, body=body, request_options=request_options))

    async def update_pipeline(
        self,
        pipeline_name: str,
        *,
        body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePipelineResponse:
        """Updates an OpenSearch Ingestion pipeline. For more information, see Updating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisConflictException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_pipeline(pipeline_name, body=body, request_options=request_options)
        )

    async def validate_pipeline(
        self,
        *,
        body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ValidatePipelineResponse:
        """Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more
        information, see Creating Amazon OpenSearch Ingestion pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``OsisValidationException | OsisAccessDeniedException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(await self._with_raw_response.validate_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOsisWithRawResponse:
        return self._with_raw_response


class OsisWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pipeline(
        self,
        *,
        body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipelineResponse, CreatePipelineErrorBody]:
        """Creates an OpenSearch Ingestion pipeline. For more information, see Creating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/createPipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePipelineResponse],
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    def create_pipeline_endpoint(
        self,
        *,
        body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipelineEndpointResponse, CreatePipelineEndpointErrorBody]:
        """Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from
        your VPC into pipelines that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/createPipelineEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePipelineEndpointResponse],
            error_mapper=create_pipeline_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePipelineErrorBody]:
        """Deletes an OpenSearch Ingestion pipeline. For more information, see Deleting Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/deletePipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    def delete_pipeline_endpoint(
        self, endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePipelineEndpointErrorBody]:
        """Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.

        Args:
            endpoint_id: The unique identifier of the pipeline endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/deletePipelineEndpoint/{EndpointId}"),
            path_params=[param[str]("EndpointId", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_pipeline_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a resource-based policy from an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to delete the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPipelineResponse, GetPipelineErrorBody]:
        """Retrieves information about an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPipelineResponse],
            error_mapper=get_pipeline_error_mapper,
            request_options=request_options,
        )

    def get_pipeline_blueprint(
        self, blueprint_name: str, *, format_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPipelineBlueprintResponse, GetPipelineBlueprintErrorBody]:
        """Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the
        configuration needed for a CreatePipeline request. For more information, see Using blueprints to create a
        pipeline.

        Args:
            blueprint_name: The name of the blueprint to retrieve.
            format_: The format format of the blueprint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipelineBlueprint/{BlueprintName}"),
            path_params=[param[str]("BlueprintName", blueprint_name)],
            query_params=[param[str | None]("format", format_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPipelineBlueprintResponse],
            error_mapper=get_pipeline_blueprint_error_mapper,
            request_options=request_options,
        )

    def get_pipeline_change_progress(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPipelineChangeProgressResponse, GetPipelineChangeProgressErrorBody]:
        """Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently,
        this operation only returns information when a pipeline is being created. For more information, see Tracking the
        status of pipeline creation.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipelineChangeProgress/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPipelineChangeProgressResponse],
            error_mapper=get_pipeline_change_progress_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to retrieve the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def list_pipeline_blueprints(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListPipelineBlueprintsResponse, ListPipelineBlueprintsErrorBody]:
        """Retrieves a list of all available blueprints for Data Prepper. For more information, see Using blueprints to
        create a pipeline.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineBlueprints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPipelineBlueprintsResponse],
            error_mapper=list_pipeline_blueprints_error_mapper,
            request_options=request_options,
        )

    def list_pipeline_endpoint_connections(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelineEndpointConnectionsResponse, ListPipelineEndpointConnectionsErrorBody]:
        """Lists the pipeline endpoints connected to pipelines in your account.

        Args:
            max_results: The maximum number of pipeline endpoint connections to return in the response.
            next_token: If your initial ListPipelineEndpointConnections operation returns a nextToken, you can include
                the returned nextToken in subsequent ListPipelineEndpointConnections operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineEndpointConnections"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPipelineEndpointConnectionsResponse],
            error_mapper=list_pipeline_endpoint_connections_error_mapper,
            request_options=request_options,
        )

    def list_pipeline_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelineEndpointsResponse, ListPipelineEndpointsErrorBody]:
        """Lists all pipeline endpoints in your account.

        Args:
            max_results: The maximum number of pipeline endpoints to return in the response.
            next_token: If your initial ListPipelineEndpoints operation returns a NextToken, you can include the
                returned NextToken in subsequent ListPipelineEndpoints operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineEndpoints"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPipelineEndpointsResponse],
            error_mapper=list_pipeline_endpoints_error_mapper,
            request_options=request_options,
        )

    def list_pipelines(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelinesResponse, ListPipelinesErrorBody]:
        """Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more
        information, see Viewing Amazon OpenSearch Ingestion pipelines.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPipelines operation returns a nextToken, you can include the returned
                nextToken in subsequent ListPipelines operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelines"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPipelinesResponse],
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OsisListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see Tagging
        Amazon OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to retrieve tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listTagsForResource"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[OsisListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant
        permissions to principals to perform actions on the resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to attach the policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    def revoke_pipeline_endpoint_connections(
        self,
        *,
        body: (
            OsisRevokePipelineEndpointConnections202211Request
            | OsisRevokePipelineEndpointConnections202211RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokePipelineEndpointConnectionsResponse, RevokePipelineEndpointConnectionsErrorBody]:
        """Revokes pipeline endpoints from specified endpoint IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/revokePipelineEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OsisRevokePipelineEndpointConnections202211Request
                    | OsisRevokePipelineEndpointConnections202211RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RevokePipelineEndpointConnectionsResponse],
            error_mapper=revoke_pipeline_endpoint_connections_error_mapper,
            request_options=request_options,
        )

    def start_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartPipelineResponse, StartPipelineErrorBody]:
        """Starts an OpenSearch Ingestion pipeline. For more information, see Starting an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/startPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartPipelineResponse],
            error_mapper=start_pipeline_error_mapper,
            request_options=request_options,
        )

    def stop_pipeline(
        self, pipeline_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopPipelineResponse, StopPipelineErrorBody]:
        """Stops an OpenSearch Ingestion pipeline. For more information, see Stopping an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/stopPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopPipelineResponse],
            error_mapper=stop_pipeline_error_mapper,
            request_options=request_options,
        )

    def tag_resource2(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/tagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisTagResource202211Request | OsisTagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    def untag_resource2(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/untagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    def update_pipeline(
        self,
        pipeline_name: str,
        *,
        body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePipelineResponse, UpdatePipelineErrorBody]:
        """Updates an OpenSearch Ingestion pipeline. For more information, see Updating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/updatePipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePipelineResponse],
            error_mapper=update_pipeline_error_mapper,
            request_options=request_options,
        )

    def validate_pipeline(
        self,
        *,
        body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidatePipelineResponse, ValidatePipelineErrorBody]:
        """Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more
        information, see Creating Amazon OpenSearch Ingestion pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/validatePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ValidatePipelineResponse],
            error_mapper=validate_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncOsisWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pipeline(
        self,
        *,
        body: OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipelineResponse, CreatePipelineErrorBody]:
        """Creates an OpenSearch Ingestion pipeline. For more information, see Creating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/createPipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisCreatePipeline202211Request | OsisCreatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePipelineResponse],
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    async def create_pipeline_endpoint(
        self,
        *,
        body: OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipelineEndpointResponse, CreatePipelineEndpointErrorBody]:
        """Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from
        your VPC into pipelines that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/createPipelineEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OsisCreatePipelineEndpoint202211Request | OsisCreatePipelineEndpoint202211RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePipelineEndpointResponse],
            error_mapper=create_pipeline_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePipelineErrorBody]:
        """Deletes an OpenSearch Ingestion pipeline. For more information, see Deleting Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/deletePipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    async def delete_pipeline_endpoint(
        self, endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePipelineEndpointErrorBody]:
        """Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.

        Args:
            endpoint_id: The unique identifier of the pipeline endpoint to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/deletePipelineEndpoint/{EndpointId}"),
            path_params=[param[str]("EndpointId", endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_pipeline_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a resource-based policy from an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to delete the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPipelineResponse, GetPipelineErrorBody]:
        """Retrieves information about an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPipelineResponse],
            error_mapper=get_pipeline_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline_blueprint(
        self,
        blueprint_name: str,
        *,
        format_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPipelineBlueprintResponse, GetPipelineBlueprintErrorBody]:
        """Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the
        configuration needed for a CreatePipeline request. For more information, see Using blueprints to create a
        pipeline.

        Args:
            blueprint_name: The name of the blueprint to retrieve.
            format_: The format format of the blueprint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipelineBlueprint/{BlueprintName}"),
            path_params=[param[str]("BlueprintName", blueprint_name)],
            query_params=[param[str | None]("format", format_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPipelineBlueprintResponse],
            error_mapper=get_pipeline_blueprint_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline_change_progress(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPipelineChangeProgressResponse, GetPipelineChangeProgressErrorBody]:
        """Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently,
        this operation only returns information when a pipeline is being created. For more information, see Tracking the
        status of pipeline creation.

        Args:
            pipeline_name: The name of the pipeline.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/getPipelineChangeProgress/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPipelineChangeProgressResponse],
            error_mapper=get_pipeline_change_progress_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to retrieve the policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def list_pipeline_blueprints(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListPipelineBlueprintsResponse, ListPipelineBlueprintsErrorBody]:
        """Retrieves a list of all available blueprints for Data Prepper. For more information, see Using blueprints to
        create a pipeline.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineBlueprints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPipelineBlueprintsResponse],
            error_mapper=list_pipeline_blueprints_error_mapper,
            request_options=request_options,
        )

    async def list_pipeline_endpoint_connections(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelineEndpointConnectionsResponse, ListPipelineEndpointConnectionsErrorBody]:
        """Lists the pipeline endpoints connected to pipelines in your account.

        Args:
            max_results: The maximum number of pipeline endpoint connections to return in the response.
            next_token: If your initial ListPipelineEndpointConnections operation returns a nextToken, you can include
                the returned nextToken in subsequent ListPipelineEndpointConnections operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineEndpointConnections"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPipelineEndpointConnectionsResponse],
            error_mapper=list_pipeline_endpoint_connections_error_mapper,
            request_options=request_options,
        )

    async def list_pipeline_endpoints(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelineEndpointsResponse, ListPipelineEndpointsErrorBody]:
        """Lists all pipeline endpoints in your account.

        Args:
            max_results: The maximum number of pipeline endpoints to return in the response.
            next_token: If your initial ListPipelineEndpoints operation returns a NextToken, you can include the
                returned NextToken in subsequent ListPipelineEndpoints operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelineEndpoints"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPipelineEndpointsResponse],
            error_mapper=list_pipeline_endpoints_error_mapper,
            request_options=request_options,
        )

    async def list_pipelines(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipelinesResponse, ListPipelinesErrorBody]:
        """Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more
        information, see Viewing Amazon OpenSearch Ingestion pipelines.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPipelines operation returns a nextToken, you can include the returned
                nextToken in subsequent ListPipelines operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listPipelines"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPipelinesResponse],
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OsisListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see Tagging
        Amazon OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to retrieve tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/2022-01-01/osis/listTagsForResource"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[OsisListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        resource_arn: str,
        *,
        body: OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant
        permissions to principals to perform actions on the resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to attach the policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/resourcePolicy/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisResourcePolicy202211Request | OsisResourcePolicy202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def revoke_pipeline_endpoint_connections(
        self,
        *,
        body: (
            OsisRevokePipelineEndpointConnections202211Request
            | OsisRevokePipelineEndpointConnections202211RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RevokePipelineEndpointConnectionsResponse, RevokePipelineEndpointConnectionsErrorBody]:
        """Revokes pipeline endpoints from specified endpoint IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/revokePipelineEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OsisRevokePipelineEndpointConnections202211Request
                    | OsisRevokePipelineEndpointConnections202211RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RevokePipelineEndpointConnectionsResponse],
            error_mapper=revoke_pipeline_endpoint_connections_error_mapper,
            request_options=request_options,
        )

    async def start_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartPipelineResponse, StartPipelineErrorBody]:
        """Starts an OpenSearch Ingestion pipeline. For more information, see Starting an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/startPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartPipelineResponse],
            error_mapper=start_pipeline_error_mapper,
            request_options=request_options,
        )

    async def stop_pipeline(
        self, pipeline_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopPipelineResponse, StopPipelineErrorBody]:
        """Stops an OpenSearch Ingestion pipeline. For more information, see Stopping an OpenSearch Ingestion pipeline.

        Args:
            pipeline_name: The name of the pipeline to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/stopPipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopPipelineResponse],
            error_mapper=stop_pipeline_error_mapper,
            request_options=request_options,
        )

    async def tag_resource2(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/tagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisTagResource202211Request | OsisTagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    async def untag_resource2(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/untagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    async def update_pipeline(
        self,
        pipeline_name: str,
        *,
        body: OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePipelineResponse, UpdatePipelineErrorBody]:
        """Updates an OpenSearch Ingestion pipeline. For more information, see Updating Amazon OpenSearch Ingestion
        pipelines.

        Args:
            pipeline_name: The name of the pipeline to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/2022-01-01/osis/updatePipeline/{PipelineName}"),
            path_params=[param[str]("PipelineName", pipeline_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUpdatePipeline202211Request | OsisUpdatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePipelineResponse],
            error_mapper=update_pipeline_error_mapper,
            request_options=request_options,
        )

    async def validate_pipeline(
        self,
        *,
        body: OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidatePipelineResponse, ValidatePipelineErrorBody]:
        """Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more
        information, see Creating Amazon OpenSearch Ingestion pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/validatePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisValidatePipeline202211Request | OsisValidatePipeline202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ValidatePipelineResponse],
            error_mapper=validate_pipeline_error_mapper,
            request_options=request_options,
        )
