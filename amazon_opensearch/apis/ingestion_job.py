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
from ..errors.cancel_ingestion_job_error import CancelIngestionJobErrorBody, cancel_ingestion_job_error_mapper
from ..errors.create_ingestion_job_error import CreateIngestionJobErrorBody, create_ingestion_job_error_mapper
from ..errors.get_ingestion_job_error import GetIngestionJobErrorBody, get_ingestion_job_error_mapper
from ..errors.list_ingestion_jobs_error import ListIngestionJobsErrorBody, list_ingestion_jobs_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_ingestion_job_api import (
    XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr,
)
from ..models.enums.x_amz_target_create_ingestion_job import XAmzTargetCreateIngestionJobOrStr
from ..models.enums.x_amz_target_get_ingestion_job import XAmzTargetGetIngestionJobOrStr
from ..models.enums.x_amz_target_list_ingestion_jobs import XAmzTargetListIngestionJobsOrStr
from ..server.server import Server


class IngestionJob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IngestionJobWithRawResponse(client, server, auth)

    def cancel_ingestion_job(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in
        the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_ingestion_job(x_amz_target, request_options=request_options))

    def create_ingestion_job(
        self, x_amz_target: XAmzTargetCreateIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an
        index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it
        finds, and then completes. To continuously ingest new data as it arrives, use CreateIngestionStream instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ingestion_job(x_amz_target, request_options=request_options))

    def get_ingestion_job(
        self, x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an ingestion job, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_ingestion_job(x_amz_target, request_options=request_options))

    def list_ingestion_jobs(
        self, x_amz_target: XAmzTargetListIngestionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of ingestion jobs in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_ingestion_jobs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IngestionJobWithRawResponse:
        return self._with_raw_response


class AsyncIngestionJob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIngestionJobWithRawResponse(client, server, auth)

    async def cancel_ingestion_job(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in
        the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_ingestion_job(x_amz_target, request_options=request_options))

    async def create_ingestion_job(
        self,
        x_amz_target: XAmzTargetCreateIngestionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an
        index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it
        finds, and then completes. To continuously ingest new data as it arrives, use CreateIngestionStream instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_ingestion_job(x_amz_target, request_options=request_options))

    async def get_ingestion_job(
        self, x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an ingestion job, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_ingestion_job(x_amz_target, request_options=request_options))

    async def list_ingestion_jobs(
        self,
        x_amz_target: XAmzTargetListIngestionJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of ingestion jobs in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_ingestion_jobs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIngestionJobWithRawResponse:
        return self._with_raw_response


class IngestionJobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_ingestion_job(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelIngestionJobErrorBody]:
        """Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in
        the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelIngestionJob"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def create_ingestion_job(
        self, x_amz_target: XAmzTargetCreateIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateIngestionJobErrorBody]:
        """Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an
        index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it
        finds, and then completes. To continuously ingest new data as it arrives, use CreateIngestionStream instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIngestionJob"),
            headers=[
                param[XAmzTargetCreateIngestionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def get_ingestion_job(
        self, x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIngestionJobErrorBody]:
        """Returns information about an ingestion job, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIngestionJob"),
            headers=[
                param[XAmzTargetGetIngestionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ingestion_job_error_mapper,
            request_options=request_options,
        )

    def list_ingestion_jobs(
        self, x_amz_target: XAmzTargetListIngestionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIngestionJobsErrorBody]:
        """Returns a list of ingestion jobs in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIngestionJobs"),
            headers=[
                param[XAmzTargetListIngestionJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_ingestion_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncIngestionJobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_ingestion_job(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelIngestionJobErrorBody]:
        """Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in
        the index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelIngestionJob"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def create_ingestion_job(
        self,
        x_amz_target: XAmzTargetCreateIngestionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIngestionJobErrorBody]:
        """Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an
        index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it
        finds, and then completes. To continuously ingest new data as it arrives, use CreateIngestionStream instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIngestionJob"),
            headers=[
                param[XAmzTargetCreateIngestionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def get_ingestion_job(
        self, x_amz_target: XAmzTargetGetIngestionJobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIngestionJobErrorBody]:
        """Returns information about an ingestion job, including its configuration, status, and processing state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIngestionJob"),
            headers=[
                param[XAmzTargetGetIngestionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ingestion_job_error_mapper,
            request_options=request_options,
        )

    async def list_ingestion_jobs(
        self,
        x_amz_target: XAmzTargetListIngestionJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListIngestionJobsErrorBody]:
        """Returns a list of ingestion jobs in a collection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIngestionJobs"),
            headers=[
                param[XAmzTargetListIngestionJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_ingestion_jobs_error_mapper,
            request_options=request_options,
        )
