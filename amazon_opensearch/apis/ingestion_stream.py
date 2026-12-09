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
from ..errors.create_ingestion_stream_error import CreateIngestionStreamErrorBody, create_ingestion_stream_error_mapper
from ..errors.delete_ingestion_stream_error import DeleteIngestionStreamErrorBody, delete_ingestion_stream_error_mapper
from ..errors.get_ingestion_stream_error import GetIngestionStreamErrorBody, get_ingestion_stream_error_mapper
from ..errors.list_ingestion_streams_error import ListIngestionStreamsErrorBody, list_ingestion_streams_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_ingestion_stream_api import (
    XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr,
)
from ..models.enums.x_amz_target_delete_ingestion_stream import XAmzTargetDeleteIngestionStreamOrStr
from ..models.enums.x_amz_target_get_ingestion_stream import XAmzTargetGetIngestionStreamOrStr
from ..models.enums.x_amz_target_list_ingestion_streams import XAmzTargetListIngestionStreamsOrStr
from ..server.server import Server


class IngestionStream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IngestionStreamWithRawResponse(client, server, auth)

    def create_ingestion_stream(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an
        OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an
        Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete
        it. To perform a one-time bulk ingestion instead, use CreateIngestionJob.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ingestion_stream(x_amz_target, request_options=request_options))

    def delete_ingestion_stream(
        self, x_amz_target: XAmzTargetDeleteIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ingestion_stream(x_amz_target, request_options=request_options))

    def get_ingestion_stream(
        self, x_amz_target: XAmzTargetGetIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an ingestion stream, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_ingestion_stream(x_amz_target, request_options=request_options))

    def list_ingestion_streams(
        self, x_amz_target: XAmzTargetListIngestionStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of ingestion streams in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_ingestion_streams(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IngestionStreamWithRawResponse:
        return self._with_raw_response


class AsyncIngestionStream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIngestionStreamWithRawResponse(client, server, auth)

    async def create_ingestion_stream(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an
        OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an
        Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete
        it. To perform a one-time bulk ingestion instead, use CreateIngestionJob.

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
            await self._with_raw_response.create_ingestion_stream(x_amz_target, request_options=request_options)
        )

    async def delete_ingestion_stream(
        self,
        x_amz_target: XAmzTargetDeleteIngestionStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.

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
            await self._with_raw_response.delete_ingestion_stream(x_amz_target, request_options=request_options)
        )

    async def get_ingestion_stream(
        self,
        x_amz_target: XAmzTargetGetIngestionStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about an ingestion stream, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_ingestion_stream(x_amz_target, request_options=request_options))

    async def list_ingestion_streams(
        self,
        x_amz_target: XAmzTargetListIngestionStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of ingestion streams in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_ingestion_streams(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIngestionStreamWithRawResponse:
        return self._with_raw_response


class IngestionStreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ingestion_stream(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIngestionStreamErrorBody]:
        """Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an
        OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an
        Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete
        it. To perform a one-time bulk ingestion instead, use CreateIngestionJob.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIngestionStream"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    def delete_ingestion_stream(
        self, x_amz_target: XAmzTargetDeleteIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIngestionStreamErrorBody]:
        """Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIngestionStream"),
            headers=[
                param[XAmzTargetDeleteIngestionStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    def get_ingestion_stream(
        self, x_amz_target: XAmzTargetGetIngestionStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIngestionStreamErrorBody]:
        """Returns information about an ingestion stream, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIngestionStream"),
            headers=[
                param[XAmzTargetGetIngestionStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    def list_ingestion_streams(
        self, x_amz_target: XAmzTargetListIngestionStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIngestionStreamsErrorBody]:
        """Returns a list of ingestion streams in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIngestionStreams"),
            headers=[
                param[XAmzTargetListIngestionStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_ingestion_streams_error_mapper,
            request_options=request_options,
        )


class AsyncIngestionStreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ingestion_stream(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIngestionStreamErrorBody]:
        """Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an
        OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an
        Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete
        it. To perform a one-time bulk ingestion instead, use CreateIngestionJob.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIngestionStream"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_ingestion_stream(
        self,
        x_amz_target: XAmzTargetDeleteIngestionStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIngestionStreamErrorBody]:
        """Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIngestionStream"),
            headers=[
                param[XAmzTargetDeleteIngestionStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    async def get_ingestion_stream(
        self,
        x_amz_target: XAmzTargetGetIngestionStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIngestionStreamErrorBody]:
        """Returns information about an ingestion stream, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIngestionStream"),
            headers=[
                param[XAmzTargetGetIngestionStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ingestion_stream_error_mapper,
            request_options=request_options,
        )

    async def list_ingestion_streams(
        self,
        x_amz_target: XAmzTargetListIngestionStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListIngestionStreamsErrorBody]:
        """Returns a list of ingestion streams in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIngestionStreams"),
            headers=[
                param[XAmzTargetListIngestionStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_ingestion_streams_error_mapper,
            request_options=request_options,
        )
