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
from ..errors.batch_get_collection_group_error import (
    BatchGetCollectionGroupErrorBody,
    batch_get_collection_group_error_mapper,
)
from ..errors.create_collection_group_error import CreateCollectionGroupErrorBody, create_collection_group_error_mapper
from ..errors.delete_collection_group_error import DeleteCollectionGroupErrorBody, delete_collection_group_error_mapper
from ..errors.list_collection_groups_error import ListCollectionGroupsErrorBody, list_collection_groups_error_mapper
from ..errors.update_collection_group_error import UpdateCollectionGroupErrorBody, update_collection_group_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_collection_group_api import (
    XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr,
)
from ..models.enums.x_amz_target_create_collection_group import XAmzTargetCreateCollectionGroupOrStr
from ..models.enums.x_amz_target_delete_collection_group import XAmzTargetDeleteCollectionGroupOrStr
from ..models.enums.x_amz_target_list_collection_groups import XAmzTargetListCollectionGroupsOrStr
from ..models.enums.x_amz_target_update_collection_group import XAmzTargetUpdateCollectionGroupOrStr
from ..server.server import Server


class CollectionGroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CollectionGroupWithRawResponse(client, server, auth)

    def batch_get_collection_group(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns attributes for one or more collection groups, including capacity limits and the number of collections
        in each group. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_collection_group(x_amz_target, request_options=request_options))

    def create_collection_group(
        self, x_amz_target: XAmzTargetCreateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute
        Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits. For more
        information, see Managing collection groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_collection_group(x_amz_target, request_options=request_options))

    def delete_collection_group(
        self, x_amz_target: XAmzTargetDeleteCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a collection group. You can only delete empty collection groups that contain no collections. For more
        information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_collection_group(x_amz_target, request_options=request_options))

    def list_collection_groups(
        self, x_amz_target: XAmzTargetListCollectionGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of collection groups. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_collection_groups(x_amz_target, request_options=request_options))

    def update_collection_group(
        self, x_amz_target: XAmzTargetUpdateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the description and capacity limits of a collection group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_collection_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CollectionGroupWithRawResponse:
        return self._with_raw_response


class AsyncCollectionGroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCollectionGroupWithRawResponse(client, server, auth)

    async def batch_get_collection_group(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns attributes for one or more collection groups, including capacity limits and the number of collections
        in each group. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_collection_group(x_amz_target, request_options=request_options)
        )

    async def create_collection_group(
        self,
        x_amz_target: XAmzTargetCreateCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute
        Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits. For more
        information, see Managing collection groups.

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
            await self._with_raw_response.create_collection_group(x_amz_target, request_options=request_options)
        )

    async def delete_collection_group(
        self,
        x_amz_target: XAmzTargetDeleteCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a collection group. You can only delete empty collection groups that contain no collections. For more
        information, see Creating and managing Amazon OpenSearch Serverless collections.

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
            await self._with_raw_response.delete_collection_group(x_amz_target, request_options=request_options)
        )

    async def list_collection_groups(
        self,
        x_amz_target: XAmzTargetListCollectionGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of collection groups. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_collection_groups(x_amz_target, request_options=request_options)
        )

    async def update_collection_group(
        self,
        x_amz_target: XAmzTargetUpdateCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description and capacity limits of a collection group.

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
            await self._with_raw_response.update_collection_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCollectionGroupWithRawResponse:
        return self._with_raw_response


class CollectionGroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_collection_group(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCollectionGroupErrorBody]:
        """Returns attributes for one or more collection groups, including capacity limits and the number of collections
        in each group. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCollectionGroup"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_collection_group_error_mapper,
            request_options=request_options,
        )

    def create_collection_group(
        self, x_amz_target: XAmzTargetCreateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCollectionGroupErrorBody]:
        """Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute
        Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits. For more
        information, see Managing collection groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCollectionGroup"),
            headers=[
                param[XAmzTargetCreateCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_collection_group_error_mapper,
            request_options=request_options,
        )

    def delete_collection_group(
        self, x_amz_target: XAmzTargetDeleteCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCollectionGroupErrorBody]:
        """Deletes a collection group. You can only delete empty collection groups that contain no collections. For more
        information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCollectionGroup"),
            headers=[
                param[XAmzTargetDeleteCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_collection_group_error_mapper,
            request_options=request_options,
        )

    def list_collection_groups(
        self, x_amz_target: XAmzTargetListCollectionGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCollectionGroupsErrorBody]:
        """Returns a list of collection groups. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCollectionGroups"),
            headers=[
                param[XAmzTargetListCollectionGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_collection_groups_error_mapper,
            request_options=request_options,
        )

    def update_collection_group(
        self, x_amz_target: XAmzTargetUpdateCollectionGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCollectionGroupErrorBody]:
        """Updates the description and capacity limits of a collection group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCollectionGroup"),
            headers=[
                param[XAmzTargetUpdateCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_collection_group_error_mapper,
            request_options=request_options,
        )


class AsyncCollectionGroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_collection_group(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCollectionGroupErrorBody]:
        """Returns attributes for one or more collection groups, including capacity limits and the number of collections
        in each group. For more information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCollectionGroup"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceCollectionGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_collection_group_error_mapper,
            request_options=request_options,
        )

    async def create_collection_group(
        self,
        x_amz_target: XAmzTargetCreateCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCollectionGroupErrorBody]:
        """Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute
        Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits. For more
        information, see Managing collection groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCollectionGroup"),
            headers=[
                param[XAmzTargetCreateCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_collection_group_error_mapper,
            request_options=request_options,
        )

    async def delete_collection_group(
        self,
        x_amz_target: XAmzTargetDeleteCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCollectionGroupErrorBody]:
        """Deletes a collection group. You can only delete empty collection groups that contain no collections. For more
        information, see Creating and managing Amazon OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCollectionGroup"),
            headers=[
                param[XAmzTargetDeleteCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_collection_group_error_mapper,
            request_options=request_options,
        )

    async def list_collection_groups(
        self,
        x_amz_target: XAmzTargetListCollectionGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCollectionGroupsErrorBody]:
        """Returns a list of collection groups. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCollectionGroups"),
            headers=[
                param[XAmzTargetListCollectionGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_collection_groups_error_mapper,
            request_options=request_options,
        )

    async def update_collection_group(
        self,
        x_amz_target: XAmzTargetUpdateCollectionGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCollectionGroupErrorBody]:
        """Updates the description and capacity limits of a collection group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCollectionGroup"),
            headers=[
                param[XAmzTargetUpdateCollectionGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_collection_group_error_mapper,
            request_options=request_options,
        )
