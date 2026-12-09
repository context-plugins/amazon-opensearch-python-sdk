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
from ..errors.create_access_policy_error import CreateAccessPolicyErrorBody, create_access_policy_error_mapper
from ..errors.delete_access_policy_error import DeleteAccessPolicyErrorBody, delete_access_policy_error_mapper
from ..errors.get_access_policy_error import GetAccessPolicyErrorBody, get_access_policy_error_mapper
from ..errors.list_access_policies_error import ListAccessPoliciesErrorBody, list_access_policies_error_mapper
from ..errors.update_access_policy_error import UpdateAccessPolicyErrorBody, update_access_policy_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_access_policy import XAmzTargetDeleteAccessPolicyOrStr
from ..models.enums.x_amz_target_get_access_policy import XAmzTargetGetAccessPolicyOrStr
from ..models.enums.x_amz_target_list_access_policies import XAmzTargetListAccessPoliciesOrStr
from ..models.enums.x_amz_target_update_access_policy import XAmzTargetUpdateAccessPolicyOrStr
from ..server.server import Server


class AccessPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccessPolicyWithRawResponse(client, server, auth)

    def create_access_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the
        resources within them, and allow a user to access that data irrespective of the access mechanism or network
        source. For more information, see Data access control for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_access_policy(x_amz_target, request_options=request_options))

    def delete_access_policy(
        self, x_amz_target: XAmzTargetDeleteAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_access_policy(x_amz_target, request_options=request_options))

    def get_access_policy(
        self, x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_access_policy(x_amz_target, request_options=request_options))

    def list_access_policies(
        self, x_amz_target: XAmzTargetListAccessPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a list of OpenSearch Serverless access policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_access_policies(x_amz_target, request_options=request_options))

    def update_access_policy(
        self, x_amz_target: XAmzTargetUpdateAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.update_access_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AccessPolicyWithRawResponse:
        return self._with_raw_response


class AsyncAccessPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccessPolicyWithRawResponse(client, server, auth)

    async def create_access_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the
        resources within them, and allow a user to access that data irrespective of the access mechanism or network
        source. For more information, see Data access control for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_access_policy(x_amz_target, request_options=request_options))

    async def delete_access_policy(
        self,
        x_amz_target: XAmzTargetDeleteAccessPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_access_policy(x_amz_target, request_options=request_options))

    async def get_access_policy(
        self, x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_access_policy(x_amz_target, request_options=request_options))

    async def list_access_policies(
        self,
        x_amz_target: XAmzTargetListAccessPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a list of OpenSearch Serverless access policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_access_policies(x_amz_target, request_options=request_options))

    async def update_access_policy(
        self,
        x_amz_target: XAmzTargetUpdateAccessPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.update_access_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccessPolicyWithRawResponse:
        return self._with_raw_response


class AccessPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_access_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAccessPolicyErrorBody]:
        """Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the
        resources within them, and allow a user to access that data irrespective of the access mechanism or network
        source. For more information, see Data access control for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccessPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_access_policy_error_mapper,
            request_options=request_options,
        )

    def delete_access_policy(
        self, x_amz_target: XAmzTargetDeleteAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccessPolicyErrorBody]:
        """Deletes an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccessPolicy"),
            headers=[
                param[XAmzTargetDeleteAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_access_policy_error_mapper,
            request_options=request_options,
        )

    def get_access_policy(
        self, x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccessPolicyErrorBody]:
        """Returns an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccessPolicy"),
            headers=[
                param[XAmzTargetGetAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_access_policy_error_mapper,
            request_options=request_options,
        )

    def list_access_policies(
        self, x_amz_target: XAmzTargetListAccessPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAccessPoliciesErrorBody]:
        """Returns information about a list of OpenSearch Serverless access policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccessPolicies"),
            headers=[
                param[XAmzTargetListAccessPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_access_policies_error_mapper,
            request_options=request_options,
        )

    def update_access_policy(
        self, x_amz_target: XAmzTargetUpdateAccessPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAccessPolicyErrorBody]:
        """Updates an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccessPolicy"),
            headers=[
                param[XAmzTargetUpdateAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_access_policy_error_mapper,
            request_options=request_options,
        )


class AsyncAccessPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_access_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAccessPolicyErrorBody]:
        """Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the
        resources within them, and allow a user to access that data irrespective of the access mechanism or network
        source. For more information, see Data access control for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccessPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_access_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_access_policy(
        self,
        x_amz_target: XAmzTargetDeleteAccessPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessPolicyErrorBody]:
        """Deletes an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccessPolicy"),
            headers=[
                param[XAmzTargetDeleteAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_access_policy_error_mapper,
            request_options=request_options,
        )

    async def get_access_policy(
        self, x_amz_target: XAmzTargetGetAccessPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccessPolicyErrorBody]:
        """Returns an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccessPolicy"),
            headers=[
                param[XAmzTargetGetAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_access_policy_error_mapper,
            request_options=request_options,
        )

    async def list_access_policies(
        self,
        x_amz_target: XAmzTargetListAccessPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccessPoliciesErrorBody]:
        """Returns information about a list of OpenSearch Serverless access policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccessPolicies"),
            headers=[
                param[XAmzTargetListAccessPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_access_policies_error_mapper,
            request_options=request_options,
        )

    async def update_access_policy(
        self,
        x_amz_target: XAmzTargetUpdateAccessPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccessPolicyErrorBody]:
        """Updates an OpenSearch Serverless access policy. For more information, see Data access control for Amazon
        OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccessPolicy"),
            headers=[
                param[XAmzTargetUpdateAccessPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_access_policy_error_mapper,
            request_options=request_options,
        )
