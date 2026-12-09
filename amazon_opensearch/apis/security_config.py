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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_security_config_error import CreateSecurityConfigErrorBody, create_security_config_error_mapper
from ..errors.delete_security_config_error import DeleteSecurityConfigErrorBody, delete_security_config_error_mapper
from ..errors.get_security_config_error import GetSecurityConfigErrorBody, get_security_config_error_mapper
from ..errors.list_security_configs_error import ListSecurityConfigsErrorBody, list_security_configs_error_mapper
from ..errors.update_security_config_error import UpdateSecurityConfigErrorBody, update_security_config_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_security_config_api import (
    XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr,
)
from ..models.enums.x_amz_target_delete_security_config import XAmzTargetDeleteSecurityConfigOrStr
from ..models.enums.x_amz_target_get_security_config import XAmzTargetGetSecurityConfigOrStr
from ..models.enums.x_amz_target_list_security_configs import XAmzTargetListSecurityConfigsOrStr
from ..models.enums.x_amz_target_update_security_config import XAmzTargetUpdateSecurityConfigOrStr
from ..server.server import Server


class SecurityConfig:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityConfigWithRawResponse(client, server, auth)

    def create_security_config(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies a security configuration for OpenSearch Serverless. For more information, see SAML authentication
        for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_security_config(x_amz_target, request_options=request_options))

    def delete_security_config(
        self, x_amz_target: XAmzTargetDeleteSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_security_config(x_amz_target, request_options=request_options))

    def get_security_config(
        self, x_amz_target: XAmzTargetGetSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an OpenSearch Serverless security configuration. For more information, see SAML
        authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_security_config(x_amz_target, request_options=request_options))

    def list_security_configs(
        self, x_amz_target: XAmzTargetListSecurityConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about configured OpenSearch Serverless security configurations. For more information, see
        SAML authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_security_configs(x_amz_target, request_options=request_options))

    def update_security_config(
        self, x_amz_target: XAmzTargetUpdateSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.update_security_config(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SecurityConfigWithRawResponse:
        return self._with_raw_response


class AsyncSecurityConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityConfigWithRawResponse(client, server, auth)

    async def create_security_config(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies a security configuration for OpenSearch Serverless. For more information, see SAML authentication
        for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_security_config(x_amz_target, request_options=request_options)
        )

    async def delete_security_config(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_config(x_amz_target, request_options=request_options)
        )

    async def get_security_config(
        self,
        x_amz_target: XAmzTargetGetSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about an OpenSearch Serverless security configuration. For more information, see SAML
        authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_security_config(x_amz_target, request_options=request_options))

    async def list_security_configs(
        self,
        x_amz_target: XAmzTargetListSecurityConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about configured OpenSearch Serverless security configurations. For more information, see
        SAML authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_configs(x_amz_target, request_options=request_options)
        )

    async def update_security_config(
        self,
        x_amz_target: XAmzTargetUpdateSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_security_config(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSecurityConfigWithRawResponse:
        return self._with_raw_response


class SecurityConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_security_config(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityConfigErrorBody]:
        """Specifies a security configuration for OpenSearch Serverless. For more information, see SAML authentication
        for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSecurityConfig"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_security_config_error_mapper,
            request_options=request_options,
        )

    def delete_security_config(
        self, x_amz_target: XAmzTargetDeleteSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSecurityConfigErrorBody]:
        """Deletes a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSecurityConfig"),
            headers=[
                param[XAmzTargetDeleteSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_security_config_error_mapper,
            request_options=request_options,
        )

    def get_security_config(
        self, x_amz_target: XAmzTargetGetSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSecurityConfigErrorBody]:
        """Returns information about an OpenSearch Serverless security configuration. For more information, see SAML
        authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSecurityConfig"),
            headers=[
                param[XAmzTargetGetSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_security_config_error_mapper,
            request_options=request_options,
        )

    def list_security_configs(
        self, x_amz_target: XAmzTargetListSecurityConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSecurityConfigsErrorBody]:
        """Returns information about configured OpenSearch Serverless security configurations. For more information, see
        SAML authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSecurityConfigs"),
            headers=[
                param[XAmzTargetListSecurityConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_security_configs_error_mapper,
            request_options=request_options,
        )

    def update_security_config(
        self, x_amz_target: XAmzTargetUpdateSecurityConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSecurityConfigErrorBody]:
        """Updates a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSecurityConfig"),
            headers=[
                param[XAmzTargetUpdateSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_security_config_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_security_config(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityConfigErrorBody]:
        """Specifies a security configuration for OpenSearch Serverless. For more information, see SAML authentication
        for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSecurityConfig"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceSecurityConfigApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_security_config_error_mapper,
            request_options=request_options,
        )

    async def delete_security_config(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSecurityConfigErrorBody]:
        """Deletes a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSecurityConfig"),
            headers=[
                param[XAmzTargetDeleteSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_security_config_error_mapper,
            request_options=request_options,
        )

    async def get_security_config(
        self,
        x_amz_target: XAmzTargetGetSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSecurityConfigErrorBody]:
        """Returns information about an OpenSearch Serverless security configuration. For more information, see SAML
        authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSecurityConfig"),
            headers=[
                param[XAmzTargetGetSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_security_config_error_mapper,
            request_options=request_options,
        )

    async def list_security_configs(
        self,
        x_amz_target: XAmzTargetListSecurityConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSecurityConfigsErrorBody]:
        """Returns information about configured OpenSearch Serverless security configurations. For more information, see
        SAML authentication for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSecurityConfigs"),
            headers=[
                param[XAmzTargetListSecurityConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_security_configs_error_mapper,
            request_options=request_options,
        )

    async def update_security_config(
        self,
        x_amz_target: XAmzTargetUpdateSecurityConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSecurityConfigErrorBody]:
        """Updates a security configuration for OpenSearch Serverless. For more information, see SAML authentication for
        Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSecurityConfig"),
            headers=[
                param[XAmzTargetUpdateSecurityConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_security_config_error_mapper,
            request_options=request_options,
        )
