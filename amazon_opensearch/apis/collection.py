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
from ..errors.batch_get_collection_error import BatchGetCollectionErrorBody, batch_get_collection_error_mapper
from ..errors.create_collection_error import CreateCollectionErrorBody, create_collection_error_mapper
from ..errors.delete_collection_error import DeleteCollectionErrorBody, delete_collection_error_mapper
from ..errors.list_collections_error import ListCollectionsErrorBody, list_collections_error_mapper
from ..errors.update_collection_error import UpdateCollectionErrorBody, update_collection_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_collection_api import (
    XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr,
)
from ..models.enums.x_amz_target_create_collection import XAmzTargetCreateCollectionOrStr
from ..models.enums.x_amz_target_delete_collection import XAmzTargetDeleteCollectionOrStr
from ..models.enums.x_amz_target_list_collections import XAmzTargetListCollectionsOrStr
from ..models.enums.x_amz_target_update_collection import XAmzTargetUpdateCollectionOrStr
from ..server.server import Server


class Collection:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CollectionWithRawResponse(client, server, auth)

    def batch_get_collection(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards
        endpoint, and FIPS-compliant endpoints. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_collection(x_amz_target, request_options=request_options))

    def create_collection(
        self, x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException OcuLimitExceededException; ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_collection(x_amz_target, request_options=request_options))

    def delete_collection(
        self, x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_collection(x_amz_target, request_options=request_options))

    def list_collections(
        self, x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all OpenSearch Serverless collections. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections. Make sure to include an empty request body {} if you don't include any
        collection filters in the request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_collections(x_amz_target, request_options=request_options))

    def update_collection(
        self, x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an OpenSearch Serverless collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_collection(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CollectionWithRawResponse:
        return self._with_raw_response


class AsyncCollection:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCollectionWithRawResponse(client, server, auth)

    async def batch_get_collection(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards
        endpoint, and FIPS-compliant endpoints. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_get_collection(x_amz_target, request_options=request_options))

    async def create_collection(
        self, x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException OcuLimitExceededException; ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_collection(x_amz_target, request_options=request_options))

    async def delete_collection(
        self, x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_collection(x_amz_target, request_options=request_options))

    async def list_collections(
        self, x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all OpenSearch Serverless collections. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections. Make sure to include an empty request body {} if you don't include any
        collection filters in the request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_collections(x_amz_target, request_options=request_options))

    async def update_collection(
        self, x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an OpenSearch Serverless collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_collection(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCollectionWithRawResponse:
        return self._with_raw_response


class CollectionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_collection(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCollectionErrorBody]:
        """Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards
        endpoint, and FIPS-compliant endpoints. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCollection"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_collection_error_mapper,
            request_options=request_options,
        )

    def create_collection(
        self, x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCollectionErrorBody]:
        """Creates a new OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCollection"),
            headers=[
                param[XAmzTargetCreateCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_collection_error_mapper,
            request_options=request_options,
        )

    def delete_collection(
        self, x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCollectionErrorBody]:
        """Deletes an OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCollection"),
            headers=[
                param[XAmzTargetDeleteCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_collection_error_mapper,
            request_options=request_options,
        )

    def list_collections(
        self, x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCollectionsErrorBody]:
        """Lists all OpenSearch Serverless collections. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections. Make sure to include an empty request body {} if you don't include any
        collection filters in the request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCollections"),
            headers=[
                param[XAmzTargetListCollectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_collections_error_mapper,
            request_options=request_options,
        )

    def update_collection(
        self, x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCollectionErrorBody]:
        """Updates an OpenSearch Serverless collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCollection"),
            headers=[
                param[XAmzTargetUpdateCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_collection_error_mapper,
            request_options=request_options,
        )


class AsyncCollectionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_collection(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCollectionErrorBody]:
        """Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards
        endpoint, and FIPS-compliant endpoints. For more information, see Creating and managing Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCollection"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceCollectionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_collection_error_mapper,
            request_options=request_options,
        )

    async def create_collection(
        self, x_amz_target: XAmzTargetCreateCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCollectionErrorBody]:
        """Creates a new OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCollection"),
            headers=[
                param[XAmzTargetCreateCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_collection_error_mapper,
            request_options=request_options,
        )

    async def delete_collection(
        self, x_amz_target: XAmzTargetDeleteCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCollectionErrorBody]:
        """Deletes an OpenSearch Serverless collection. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCollection"),
            headers=[
                param[XAmzTargetDeleteCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_collection_error_mapper,
            request_options=request_options,
        )

    async def list_collections(
        self, x_amz_target: XAmzTargetListCollectionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCollectionsErrorBody]:
        """Lists all OpenSearch Serverless collections. For more information, see Creating and managing Amazon
        OpenSearch Serverless collections. Make sure to include an empty request body {} if you don't include any
        collection filters in the request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCollections"),
            headers=[
                param[XAmzTargetListCollectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_collections_error_mapper,
            request_options=request_options,
        )

    async def update_collection(
        self, x_amz_target: XAmzTargetUpdateCollectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCollectionErrorBody]:
        """Updates an OpenSearch Serverless collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCollection"),
            headers=[
                param[XAmzTargetUpdateCollectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_collection_error_mapper,
            request_options=request_options,
        )
