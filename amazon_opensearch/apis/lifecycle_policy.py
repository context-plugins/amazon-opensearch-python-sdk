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
from ..errors.batch_get_lifecycle_policy_error import (
    BatchGetLifecyclePolicyErrorBody,
    batch_get_lifecycle_policy_error_mapper,
)
from ..errors.create_lifecycle_policy_error import CreateLifecyclePolicyErrorBody, create_lifecycle_policy_error_mapper
from ..errors.delete_lifecycle_policy_error import DeleteLifecyclePolicyErrorBody, delete_lifecycle_policy_error_mapper
from ..errors.list_lifecycle_policies_error import ListLifecyclePoliciesErrorBody, list_lifecycle_policies_error_mapper
from ..errors.update_lifecycle_policy_error import UpdateLifecyclePolicyErrorBody, update_lifecycle_policy_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_lifecycle_policy_api import (
    XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr,
)
from ..models.enums.x_amz_target_create_lifecycle_policy import XAmzTargetCreateLifecyclePolicyOrStr
from ..models.enums.x_amz_target_delete_lifecycle_policy import XAmzTargetDeleteLifecyclePolicyOrStr
from ..models.enums.x_amz_target_list_lifecycle_policies import XAmzTargetListLifecyclePoliciesOrStr
from ..models.enums.x_amz_target_update_lifecycle_policy import XAmzTargetUpdateLifecyclePolicyOrStr
from ..server.server import Server


class LifecyclePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LifecyclePolicyWithRawResponse(client, server, auth)

    def batch_get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see Viewing
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_lifecycle_policy(x_amz_target, request_options=request_options))

    def create_lifecycle_policy(
        self, x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the
        number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see Creating
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_lifecycle_policy(x_amz_target, request_options=request_options))

    def delete_lifecycle_policy(
        self, x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an OpenSearch Serverless lifecycle policy. For more information, see Deleting data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_lifecycle_policy(x_amz_target, request_options=request_options))

    def list_lifecycle_policies(
        self, x_amz_target: XAmzTargetListLifecyclePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_lifecycle_policies(x_amz_target, request_options=request_options))

    def update_lifecycle_policy(
        self, x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an OpenSearch Serverless access policy. For more information, see Updating data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_lifecycle_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LifecyclePolicyWithRawResponse:
        return self._with_raw_response


class AsyncLifecyclePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLifecyclePolicyWithRawResponse(client, server, auth)

    async def batch_get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see Viewing
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    async def create_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the
        number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see Creating
        data lifecycle policies.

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
            await self._with_raw_response.create_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    async def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an OpenSearch Serverless lifecycle policy. For more information, see Deleting data lifecycle
        policies.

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
            await self._with_raw_response.delete_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    async def list_lifecycle_policies(
        self,
        x_amz_target: XAmzTargetListLifecyclePoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_lifecycle_policies(x_amz_target, request_options=request_options)
        )

    async def update_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an OpenSearch Serverless access policy. For more information, see Updating data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLifecyclePolicyWithRawResponse:
        return self._with_raw_response


class LifecyclePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetLifecyclePolicyErrorBody]:
        """Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see Viewing
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def create_lifecycle_policy(
        self, x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateLifecyclePolicyErrorBody]:
        """Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the
        number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see Creating
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLifecyclePolicy"),
            headers=[
                param[XAmzTargetCreateLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def delete_lifecycle_policy(
        self, x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]:
        """Deletes an OpenSearch Serverless lifecycle policy. For more information, see Deleting data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLifecyclePolicy"),
            headers=[
                param[XAmzTargetDeleteLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def list_lifecycle_policies(
        self, x_amz_target: XAmzTargetListLifecyclePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLifecyclePoliciesErrorBody]:
        """Returns a list of OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLifecyclePolicies"),
            headers=[
                param[XAmzTargetListLifecyclePoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    def update_lifecycle_policy(
        self, x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLifecyclePolicyErrorBody]:
        """Updates an OpenSearch Serverless access policy. For more information, see Updating data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLifecyclePolicy"),
            headers=[
                param[XAmzTargetUpdateLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )


class AsyncLifecyclePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetLifecyclePolicyErrorBody]:
        """Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see Viewing
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceLifecyclePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def create_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetCreateLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLifecyclePolicyErrorBody]:
        """Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the
        number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see Creating
        data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLifecyclePolicy"),
            headers=[
                param[XAmzTargetCreateLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetDeleteLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]:
        """Deletes an OpenSearch Serverless lifecycle policy. For more information, see Deleting data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLifecyclePolicy"),
            headers=[
                param[XAmzTargetDeleteLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def list_lifecycle_policies(
        self,
        x_amz_target: XAmzTargetListLifecyclePoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLifecyclePoliciesErrorBody]:
        """Returns a list of OpenSearch Serverless lifecycle policies. For more information, see Viewing data lifecycle
        policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLifecyclePolicies"),
            headers=[
                param[XAmzTargetListLifecyclePoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    async def update_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetUpdateLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLifecyclePolicyErrorBody]:
        """Updates an OpenSearch Serverless access policy. For more information, see Updating data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLifecyclePolicy"),
            headers=[
                param[XAmzTargetUpdateLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )
