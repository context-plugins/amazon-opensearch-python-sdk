from __future__ import annotations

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
from ..errors.deregister_capability_error import DeregisterCapabilityErrorBody, deregister_capability_error_mapper
from ..errors.get_capability_error import GetCapabilityErrorBody, get_capability_error_mapper
from ..errors.register_capability_error import RegisterCapabilityErrorBody, register_capability_error_mapper
from ..models.deregister_capability_response import DeregisterCapabilityResponse
from ..models.get_capability_response import GetCapabilityResponse
from ..models.opensearch_application_capability_register202111_request import (
    OpensearchApplicationCapabilityRegister202111Request,
    OpensearchApplicationCapabilityRegister202111RequestDict,
)
from ..models.register_capability_response import RegisterCapabilityResponse
from ..server.server import Server


class Capability:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapabilityWithRawResponse(client, server, auth)

    def deregister_capability(
        self, application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeregisterCapabilityResponse:
        """Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its
        associated configuration.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to deregister the capability from.
            capability_name: The name of the capability to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.deregister_capability(
                application_id, capability_name, request_options=request_options
            ),
        )

    def get_capability(
        self, application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCapabilityResponse:
        """Retrieves information about a registered capability for an OpenSearch UI application, including its
        configuration and current status.

        Args:
            application_id: The unique identifier of the OpenSearch UI application.
            capability_name: The name of the capability to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.get_capability(application_id, capability_name, request_options=request_options)
        )

    def register_capability(
        self,
        application_id: str,
        *,
        body: (
            OpensearchApplicationCapabilityRegister202111Request
            | OpensearchApplicationCapabilityRegister202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCapabilityResponse:
        """Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities,
        such as AI features, for a given application. The capability configuration defines the type and settings of the
        capability to register. For more information about the AI features, see Agentic AI for OpenSearch UI.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to register the capability for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.register_capability(application_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CapabilityWithRawResponse:
        return self._with_raw_response


class AsyncCapability:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapabilityWithRawResponse(client, server, auth)

    async def deregister_capability(
        self, application_id: str, capability_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeregisterCapabilityResponse:
        """Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its
        associated configuration.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to deregister the capability from.
            capability_name: The name of the capability to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_capability(
                application_id, capability_name, request_options=request_options
            ),
        )

    async def get_capability(
        self, application_id: str, capability_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCapabilityResponse:
        """Retrieves information about a registered capability for an OpenSearch UI application, including its
        configuration and current status.

        Args:
            application_id: The unique identifier of the OpenSearch UI application.
            capability_name: The name of the capability to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_capability(
                application_id, capability_name, request_options=request_options
            ),
        )

    async def register_capability(
        self,
        application_id: str,
        *,
        body: (
            OpensearchApplicationCapabilityRegister202111Request
            | OpensearchApplicationCapabilityRegister202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCapabilityResponse:
        """Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities,
        such as AI features, for a given application. The capability configuration defines the type and settings of the
        capability to register. For more information about the AI features, see Agentic AI for OpenSearch UI.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to register the capability for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.register_capability(
                application_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCapabilityWithRawResponse:
        return self._with_raw_response


class CapabilityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_capability(
        self, application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeregisterCapabilityResponse, DeregisterCapabilityErrorBody]:
        """Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its
        associated configuration.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to deregister the capability from.
            capability_name: The name of the capability to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/deregister/{capabilityName}"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("capabilityName", capability_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeregisterCapabilityResponse],
            error_mapper=deregister_capability_error_mapper,
            request_options=request_options,
        )

    def get_capability(
        self, application_id: str, capability_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCapabilityResponse, GetCapabilityErrorBody]:
        """Retrieves information about a registered capability for an OpenSearch UI application, including its
        configuration and current status.

        Args:
            application_id: The unique identifier of the OpenSearch UI application.
            capability_name: The name of the capability to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/{capabilityName}"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("capabilityName", capability_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCapabilityResponse],
            error_mapper=get_capability_error_mapper,
            request_options=request_options,
        )

    def register_capability(
        self,
        application_id: str,
        *,
        body: (
            OpensearchApplicationCapabilityRegister202111Request
            | OpensearchApplicationCapabilityRegister202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCapabilityResponse, RegisterCapabilityErrorBody]:
        """Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities,
        such as AI features, for a given application. The capability configuration defines the type and settings of the
        capability to register. For more information about the AI features, see Agentic AI for OpenSearch UI.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to register the capability for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/register"
            ),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationCapabilityRegister202111Request
                    | OpensearchApplicationCapabilityRegister202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterCapabilityResponse],
            error_mapper=register_capability_error_mapper,
            request_options=request_options,
        )


class AsyncCapabilityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_capability(
        self, application_id: str, capability_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeregisterCapabilityResponse, DeregisterCapabilityErrorBody]:
        """Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its
        associated configuration.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to deregister the capability from.
            capability_name: The name of the capability to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/deregister/{capabilityName}"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("capabilityName", capability_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeregisterCapabilityResponse],
            error_mapper=deregister_capability_error_mapper,
            request_options=request_options,
        )

    async def get_capability(
        self, application_id: str, capability_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCapabilityResponse, GetCapabilityErrorBody]:
        """Retrieves information about a registered capability for an OpenSearch UI application, including its
        configuration and current status.

        Args:
            application_id: The unique identifier of the OpenSearch UI application.
            capability_name: The name of the capability to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/{capabilityName}"
            ),
            path_params=[param[str]("applicationId", application_id), param[str]("capabilityName", capability_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCapabilityResponse],
            error_mapper=get_capability_error_mapper,
            request_options=request_options,
        )

    async def register_capability(
        self,
        application_id: str,
        *,
        body: (
            OpensearchApplicationCapabilityRegister202111Request
            | OpensearchApplicationCapabilityRegister202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCapabilityResponse, RegisterCapabilityErrorBody]:
        """Registers a capability for an OpenSearch UI application. Use this operation to enable specific capabilities,
        such as AI features, for a given application. The capability configuration defines the type and settings of the
        capability to register. For more information about the AI features, see Agentic AI for OpenSearch UI.

        Args:
            application_id: The unique identifier of the OpenSearch UI application to register the capability for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{applicationId}/capability/register"
            ),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationCapabilityRegister202111Request
                    | OpensearchApplicationCapabilityRegister202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterCapabilityResponse],
            error_mapper=register_capability_error_mapper,
            request_options=request_options,
        )
